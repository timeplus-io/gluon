VERSION = $(shell git describe --tags --abbrev=0 | sed -e "s/v//g")

.PHONY: gen venv init build install lint format doc test test-unit test-functional test-docker test-all upload upload_test

# swagger-codegen v2 command line. The client was generated with 2.4.54; to use
# the jar directly: make gen SWAGGER_CODEGEN="java -jar swagger-codegen-cli-2.4.54.jar"
SWAGGER_CODEGEN ?= swagger-codegen

# Regenerate the REST client from spec/swagger.yaml, then re-apply the
# hand patches the SDK depends on (see scripts/patch_generated.py).
gen:
	$(SWAGGER_CODEGEN) generate -l python -i ./spec/swagger.yaml -o ./gen --api-package timeplus
	rm -rf ./docs/ && cp -R ./gen/docs/ ./docs/
	rm -rf ./src/swagger_client/ && cp -R ./gen/swagger_client/ ./src/swagger_client/
	rm -rf ./tests/generated/ && cp -R ./gen/test/ ./tests/generated/
	rm -rf ./gen
	python3 scripts/patch_generated.py

venv:
	python3 -m venv .venv

init:
	pip install -e ".[dev]"

build:
	python3 -m pip install --upgrade build
	echo __version__ = \"$(VERSION)\"  \ \ \# noqa: F401 > ./src/timeplus/version.py
	python3 -m build

install: build
	pip install ./dist/timeplus-$(VERSION).tar.gz

lint:
	flake8 ./src/timeplus --count --select=E9,F63,F7,F82 --show-source --statistics
	flake8 ./src/timeplus --count --exit-zero --statistics

format:
	black ./src/timeplus

doc:
	VERSION=$(VERSION) pdoc --template-dir ./template  -o ./docs ./src/timeplus/ --logo "https://s3.us-west-1.amazonaws.com/timeplus.io/Option3_W.png"

# Unit tests: no server, no network. This is what CI gates on.
test: test-unit

test-unit:
	pytest tests/unit

# Functional tests against an existing Timeplus (needs TIMEPLUS_HOST etc.,
# see CONTRIBUTING.md). They are skipped if TIMEPLUS_HOST is not set.
test-functional:
	pytest tests/functional

# Functional tests against Timeplus Enterprise in a throwaway Docker container.
# Needs only Docker; this is what CI runs. TIMEPLUS_VERSION picks the image tag.
test-docker:
	./scripts/functional_test_docker.sh

test-all:
	pytest tests/unit tests/functional

upload:
	twine upload  --config-file ./.pypirc  dist/*

upload_test:
	twine upload  --config-file ./.pypirc   --repository testpypi dist/*
