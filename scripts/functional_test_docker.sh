#!/usr/bin/env bash
# Run the functional tests against Timeplus Enterprise in Docker.
#
# Starts a throwaway single-node container, waits until its API accepts the
# built-in admin account, runs tests/functional, and removes the container.
#
#   TIMEPLUS_VERSION   image tag to test against (default below)
#   TIMEPLUS_PORT      host port for the API (default 8000)
#   KEEP_CONTAINER=1   leave the container running afterwards, for debugging
#
# Extra arguments are passed to pytest, for example:
#   scripts/functional_test_docker.sh -k test_view
set -euo pipefail

VERSION="${TIMEPLUS_VERSION:-3.5.1-rc.2}"
PORT="${TIMEPLUS_PORT:-8000}"
IMAGE="timeplus/timeplus-enterprise:${VERSION}"
NAME="gluon-functional-test"

# The image's built-in admin account. This is a public default of a throwaway
# local container, not a credential for any real deployment.
ADMIN_USER="proton"
ADMIN_PASSWORD="timeplus@t+"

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
docker run -d --name "$NAME" -p "${PORT}:8000" "$IMAGE" >/dev/null

url="http://localhost:${PORT}/default/api/v1beta2/streams"
for attempt in $(seq 1 90); do
    code=$(curl -s -o /dev/null -m 3 -w '%{http_code}' -u "${ADMIN_USER}:${ADMIN_PASSWORD}" "$url" || true)
    if [ "$code" = "200" ]; then
        break
    fi
    if [ "$attempt" = "90" ]; then
        echo "Timeplus did not become ready (last HTTP status: ${code})" >&2
        exit 1
    fi
    sleep 2
done
echo "Timeplus is ready"

export TIMEPLUS_HOST="http://localhost:${PORT}"
export TIMEPLUS_WORKSPACE="default"
export TIMEPLUS_USERNAME="$ADMIN_USER"
export TIMEPLUS_PASSWORD="$ADMIN_PASSWORD"
export TIMEPLUS_REPLICATION_NUMBER=1
unset TIMEPLUS_API_KEY

python -m pytest tests/functional "$@"
