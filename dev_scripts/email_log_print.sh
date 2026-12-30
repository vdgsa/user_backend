if test "$#" -ne 1; then
    echo "usage: $0 log_filename"
    exit 1
fi

$(dirname $(realpath "$0"))/compose_dev exec -it django cat email_logs/$1
