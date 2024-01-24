#!/bin/bash
set -x
# Receive the IP list as the first argument
IP_LIST="$1"

# Check if any IPs were actually provided
if [[ -z "$IP_LIST" ]]; then
  echo "Error: No IP list provided!"
  exit 1
fi

# Generate the YAML snippet for parallel steps
YAML_SNIPPET="parallel:\n"

# Loop through each IP address and create a step
for IP in ${IP_LIST}; do
  YAML_SNIPPET="${YAML_SNIPPET}- step:\n"
  YAML_SNIPPET="${YAML_SNIPPET}  name: Update VM ${IP}\n"
  YAML_SNIPPET="${YAML_SNIPPET}  script: |\n"
  YAML_SNIPPET="${YAML_SNIPPET}    rsync -avz /project/code ${IP}:/path/to/destination\n"
done

# Print the generated YAML snippet for inclusion in bitbucket-pipelines.yml
echo "$YAML_SNIPPET"