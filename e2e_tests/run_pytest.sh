set -e

$(dirname $(realpath "$0"))/../dev_scripts/compose_e2e \
    exec -it django python3 manage.py migrate

DEPLOYMENT_MODE=containerless pipenv run pytest -vv -rA $*
