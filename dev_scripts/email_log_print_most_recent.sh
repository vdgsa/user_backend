compose_dev=$(dirname $(realpath "$0"))/compose_dev

most_recent=$($compose_dev exec django ls -1 email_logs | tail -n 1)

$compose_dev exec django cat email_logs/$most_recent
