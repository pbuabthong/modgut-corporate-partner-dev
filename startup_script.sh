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

# partner name
host_name=$(hostname)
IFS='-' read -r -a hostname_parts <<< "$host_name"
partner_name=${hostname_parts[-1]}

# Check if the GID 9999 is already used
if getent group 9999 &>/dev/null; then
    echo "A group with GID 9999 already exists. Exiting to avoid conflicts."
    exit 1
fi

# Check if the partner_name group already exists
if getent group "$partner_name" &>/dev/null; then
    echo "Group $partner_name already exists."
else
    # Create group with GID 9999
    sudo groupadd -g 9999 "$partner_name"
    echo "Group $partner_name with GID 9999 created."
fi

# Mounting Filestore step 2: Add mounting in fstab
sudo mkdir -p /mnt/test-mount-filestore/share /mnt/test-mount-filestore/$partner_name
sudo sh -c 'echo "\n# Mounting Filestore" >> /etc/fstab'

# Use double quotes for variable expansion and handle the inner quotes carefully
sudo sh -c "echo '10.169.202.194:/mg_corp_report/share /mnt/test-mount-filestore/share nfs defaults,_netdev 0 0' >> /etc/fstab"
sudo sh -c "echo '10.169.202.194:/mg_corp_report/$partner_name /mnt/test-mount-filestore/$partner_name nfs defaults,_netdev 0 0' >> /etc/fstab"
sudo mount -a

echo "Mounting Filestore for $partner_name has been successful."

# Consider NFS server-side permissions; this command may not be effective for NFS mounts
sudo chgrp -R 9999 "/mnt/test-mount-filestore/"
sudo chmod -R 775 "/mnt/test-mount-filestore/"