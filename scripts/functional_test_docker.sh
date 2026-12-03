#!/usr/bin/env bash
# Run the functional tests against Timeplus Enterprise in Docker.
#
# Starts a throwaway single-node container, creates its first user through the
# trial API (which also activates the 30-day trial license, as the onboarding
# page would), runs tests/functional as that user, and removes the container.
#
#   TIMEPLUS_VERSION   image tag to test against (default: latest)
#   TIMEPLUS_PORT      host port for the API (default 8000)
#   KEEP_CONTAINER=1   leave the container running afterwards, for debugging
#
# Extra arguments are passed to pytest, for example:
#   scripts/functional_test_docker.sh -k test_view
set -euo pipefail

VERSION="${TIMEPLUS_VERSION:-latest}"
PORT="${TIMEPLUS_PORT:-8000}"
IMAGE="timeplus/timeplus-enterprise:${VERSION}"
NAME="gluon-functional-test"

# The first user of the throwaway container, created below. The password is
# random per run; set TIMEPLUS_TEST_PASSWORD to choose it (with KEEP_CONTAINER).
TEST_USER="ci"
TEST_PASSWORD="${TIMEPLUS_TEST_PASSWORD:-Tp-$(openssl rand -hex 12)}"

cleanup() {
    status=$?
    if [ "$status" -ne 0 ]; then
        echo "--- last container log lines ---"
        docker logs --tail 40 "$NAME" 2>&1 || true
    fi
    if [ "${KEEP_CONTAINER:-0}" != "1" ]; then
        docker rm -f "$NAME" >/dev/null 2>&1 || true
    fi
    exit "$status"
}
trap cleanup EXIT

docker rm -f "$NAME" >/dev/null 2>&1 || true
echo "Starting ${IMAGE} on port ${PORT}"
docker pull -q "$IMAGE" >/dev/null
docker run -d --name "$NAME" -p "${PORT}:8000" "$IMAGE" >/dev/null

# The trial API fails for the first few seconds, until the server has created
# its roles, so retry until it answers 201.
out=$(mktemp)
body='{"userEmail":"ci@example.com","userName":"'"$TEST_USER"'","password":"'"$TEST_PASSWORD"'"}'
for attempt in $(seq 1 90); do
    code=$(curl -s -m 10 -o "$out" -w '%{http_code}' -X POST \
        "http://localhost:${PORT}/local/api/v1beta2/licenses/trial" \
        -H 'Content-Type: application/json' -d "$body" || true)
    if [ "$code" = "201" ] || grep -q 'already provisioned' "$out" 2>/dev/null; then
        break
    fi
    if [ "$attempt" = "90" ]; then
        echo "Could not create the test user (HTTP ${code}): $(cat "$out")" >&2
        exit 1
    fi
    sleep 2
done
rm -f "$out"
echo "Timeplus is ready; created user '${TEST_USER}'"

export TIMEPLUS_HOST="http://localhost:${PORT}"
export TIMEPLUS_WORKSPACE="default"
export TIMEPLUS_USERNAME="$TEST_USER"
export TIMEPLUS_PASSWORD="$TEST_PASSWORD"
export TIMEPLUS_REPLICATION_NUMBER=1
unset TIMEPLUS_API_KEY

python -m pytest tests/functional "$@"
