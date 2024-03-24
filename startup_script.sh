#!/bin/bash              
# Curl the public key from the metadata server
DECODED_PUBLIC_KEY=$(curl -H "Metadata-Flavor: Google" http://metadata.google.internal/computeMetadata/v1/instance/attributes/ansible-public-key)
# Append the public key content to authorized_keys file if it doesn't exist
if [ -z "$(grep -F "$DECODED_PUBLIC_KEY" /home/ansible_user/.ssh/authorized_keys)" ]; then
    echo "$DECODED_PUBLIC_KEY" >> /home/ansible_user/.ssh/authorized_keys
    echo "Public key added to authorized_keys file."
else
    echo "Public key already exists in authorized_keys file."
fi

# Mounting Filestore step 1: Install related packages
sudo apt-get -y update && sudo apt-get install -y nfs-common

# Mounting Filestore step 2: Add mounting in fstab
sudo mkdir -p /mnt/modgut-corperate-test-report-filestore
sudo sh -c 'echo "\n# Mounting Filestore" >> /etc/fstab'
sudo sh -c 'echo "10.169.202.194:/mg_corp_report /mnt/modgut-corperate-test-report-filestore nfs defaults,_netdev 0 0" >> /etc/fstab'
sudo mount -a

# # Mounting Filestore step 3: Get the hostname and store it in a variable
# host_name=$(hostname)

# # Mounting Filestore step 4: Extract the {partner_name} part from the hostname (Assuming the hostname pattern is partner-{template_version}-{partner_name})
# partner_name=$(echo "$host_name" | awk -F '-' '{print $NF}')

# # Mounting Filestore step 5: Check if the hostname contains partner
# if [[ "$host_name" == *"partner"* ]] && [[ -n "$partner_name" ]]; then
#     echo "Hostname contains 'partner'. Partner name extracted: $partner_name"

#     # Check if the group exists, if not, create it
#     if ! getent group "$partner_name" > /dev/null; then
#         echo "Group '$partner_name' does not exist. Creating it..."
#         sudo groupadd "$partner_name"
#     else
#         echo "Group '$partner_name' already exists."
#     fi

#     # Preparing the directory path
#     target_directory="/mnt/modgut-corperate-test-report-filestore/$partner_name"

#     # Check if the target directory exists
#     if [ -d "$target_directory" ]; then
#         # Change the group owner of the directory and its contents to the new group
#         echo "Changing group ownership of $target_directory and its contents to group '$partner_name'."
#         sudo chgrp -R "$partner_name" "$target_directory"/*
#     else
#         echo "Target directory $target_directory does not exist."
#     fi
# else
#     echo "The hostname does not contain 'partner' or partner name could not be extracted."
# fi