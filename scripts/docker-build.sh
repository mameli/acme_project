#!/usr/bin/env bash

set -ex

docker build -t acme_project:latest -f scripts/docker/Dockerfile .