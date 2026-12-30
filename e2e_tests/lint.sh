#! /bin/bash

set -ex

script_dir=$(dirname $(realpath "$0"))

pipenv run isort --check --diff $script_dir
pipenv run black --check --diff $script_dir
