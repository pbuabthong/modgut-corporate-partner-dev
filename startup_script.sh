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
sudo mkdir -p /mnt/test-mount-filestore
sudo sh -c 'echo "\n# Mounting Filestore" >> /etc/fstab'
sudo sh -c 'echo "10.169.202.194:/mg_corp_report /mnt/test-mount-filestore nfs defaults,_netdev 0 0" >> /etc/fstab'
sudo mount -a
sudo chmod 771 "/mnt/test-mount-filestore"

# # Enhanced startup script with user creation and access management
# # Get the hostname and store it in a variable
# host_name=$(hostname)
# type="partner"

# # Extract the {partner_name} and potentially {affiliate_name} from the hostname
# IFS='-' read -r -a hostname_parts <<< "$host_name"

# # Function to create a user if it doesn't exist
# create_user_if_not_exists() {
#     local username=$1
#     # Check if the user exists
#     if id "$username" &>/dev/null; then
#         echo "User $username already exists, no need to create."
#     else
#         # Create the user with a home directory and no login shell
#         sudo useradd -m "$username"
#         echo "User $username created."
#     fi
# }

# # Common function to setup directory and permissions
# setup_directory_permissions() {
#     local dir_path=$1
#     local group_name=$2
    
#     sudo chown :"$group_name" "$dir_path"
#     sudp chmod 771 "$dir_path"
# }

# if [[ "$type" == "partner" ]] ; then
#     partner_name=${hostname_parts[-1]}
#     partner_user="user_partner_$partner_name"
    
#     # Ensure the partner's group and user exist
#     sudo groupadd -f $partner_name
#     create_user_if_not_exists $partner_user
    
#     # Setup directory and permissions for partner
#     setup_directory_permissions "/mnt/modgut-corperate-test-report-filestore/$partner_name" "$partner_name"
    
#     # Add the partner user to the partner group
#     sudo usermod -a -G $partner_name $partner_user

# else
#     partner_name=${hostname_parts[-2]}
#     affiliate_name=${hostname_parts[-1]}

#     partner_user="user_partner_$partner_name"
#     affiliate_user="user_affiliate_$affiliate_name"
    
#     # Ensure both the partner's and affiliate's groups exist
#     sudo groupadd -f $partner_name
#     sudo groupadd -f $affiliate_name
    
#     # Create or ensure users exist
#     create_user_if_not_exists $partner_user
#     create_user_if_not_exists $affiliate_user
    
#     # Setup directory and permissions for affiliate
#     setup_directory_permissions "/mnt/modgut-corperate-test-report-filestore/$partner_name/$affiliate_name" "$affiliate_name"
    
#     # Ensure the partner user has access to the affiliate directory
#     sudo usermod -a -G $affiliate_name $partner_user
#     # Ensure the affiliate user has access to their directory
#     sudo usermod -a -G $affiliate_name $affiliate_user
# fi