set -e

script_dir=$(dirname $(realpath "$0"))

$script_dir/../dev_scripts/compose_e2e exec django python3 manage.py collectstatic --noinput
$script_dir/../dev_scripts/compose_e2e exec -it django python3 manage.py migrate

# POSTGRES_LOCAL_PORT must be set to the same value here and in
# dev_scripts/compose_e2e
DEPLOYMENT_MODE=none POSTGRES_LOCAL_PORT=5434 pipenv run pytest --screenshot only-on-failure --full-page-screenshot -vv -rA --capture=tee-sys $*
