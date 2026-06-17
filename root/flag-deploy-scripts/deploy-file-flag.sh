#!/command/with-contenv bash

echo "put your commands to deploy the file based flag here"
echo "the /goldnugget/*.gn contains the flag"

if [ -z "${GN_FILE:-}" ]; then
  echo "GN_FILE is not set; addflag.sh should export it before this script runs." >&2
  exit 1
fi

echo "extend this script and move the file based flag to the destination you want"
