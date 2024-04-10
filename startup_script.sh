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

# When Startup the VM then git pull the latest code
# using sudo su as root
sudo su

# change to directory where .git is located
cd /opt/git-for-pull/modgut_corporate_partner

# checkout the develop branch
git checkout develop

# pull the latest changes from the remote repository
output=$(git pull)

# Check the exit status of git pull
if [[ $output == *"Already up to date."* ]]; then
    echo "[info] Repository is up to date. No changes pulled."
else
    echo "[info] Changes pulled from remote repository."
    cp -rn /opt/git-for-pull/modgut_corporate_partner/template/* /opt/partner-template-web/template/ && chmod -R ugo=rwX /opt/partner-template-web/template/
    cd /opt/partner-template-web/template && docker-compose down && docker-compose up -d
fi

# Mounting Filestore step 1: Install related packages
sudo apt-get -y update && sudo apt-get install -y nfs-common

# partner name
host_name=$(hostname)
partner_name=$(echo $host_name | grep -oP 'modgut-s2-partner-\K\S+')

# Check if the GID 9999 is already used
if getent group 9999 &>/dev/null; then
    echo "[error] A group with GID 9999 already exists. Exiting to avoid conflicts."
    exit 1
else
    # Check if the partner_name group already exists
    if getent group "$partner_name" &>/dev/null; then
        echo "[error] Group $partner_name already exists."
        exit 1
    else
        # Create group with GID 9999
        sudo groupadd -g 9999 "$partner_name"
        echo "[info] Group $partner_name with GID 9999 created."

        # Make 2 directories named partner-share, $partner_name
        sudo mkdir -p /mnt/partner-filestore/partner-share /mnt/partner-filestore/$partner_name

        # Declare 2 variables containing remote path to mount 
        file_store_share="10.185.59.178:/mg_partner_fs/partner-share"
        file_store_partner="10.185.59.178:/mg_partner_fs/$partner_name"
        
        # write /etc/fstab to mount Filestore by mapping remote paths with local paths
        sudo sh -c 'echo "\n# Mounting Filestore" >> /etc/fstab'
        sudo sh -c "echo '$file_store_share /mnt/partner-filestore/partner-share nfs defaults,_netdev 0 0' >> /etc/fstab"
        sudo sh -c "echo '$file_store_partner /mnt/partner-filestore/$partner_name nfs defaults,_netdev 0 0' >> /etc/fstab"
        sudo mount -a

        echo "[info] Mounting Filestore for $partner_name has been successful."

        # Consider NFS server-side permissions; this command may not be effective for NFS mounts
        sudo chgrp -R 9999 "/mnt/partner-filestore/"
        sudo chmod -R 775 "/mnt/partner-filestore/"
    fi # end partner-name checking
fi # end group id checking