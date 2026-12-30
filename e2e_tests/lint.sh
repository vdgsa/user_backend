#! /bin/bash

set -ex

script_dir=$(dirname $(realpath "$0"))

cd $script_dir

pipenv run isort --profile black --check --diff $script_dir
pipenv run black --check --diff $script_dir
# Black wraps lines, so we can disable the line length check (E501)
pipenv run pycodestyle --ignore=E501 $script_dir
