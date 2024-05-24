#!/bin/bash
# Sleep before mounting
echo "The script starts now."
sleep 15
echo "15 seconds have passed."

# Curl the public key from the metadata server
DECODED_PUBLIC_KEY=$(curl -H "Metadata-Flavor: Google" http://metadata.google.internal/computeMetadata/v1/instance/attributes/ansible-public-key)
# Append the public key content to authorized_keys file if it doesn't exist
if [ -z "$(grep -F "$DECODED_PUBLIC_KEY" /home/ansible_user/.ssh/authorized_keys)" ]; then
    echo "$DECODED_PUBLIC_KEY" >> /home/ansible_user/.ssh/authorized_keys
    echo "Public key added to authorized_keys file."
else
    echo "Public key already exists in authorized_keys file."
fi

# --------------------------------------------- Mounting ---------------------------------------------
# Install related packages
sudo apt-get -y update && sudo apt-get install -y nfs-common

# Declare partner name
host_name=$(hostname)
partner_name=$(echo $host_name | grep -oP 'modgut-s2-partner-\K\S+')

# Check if the GID 9999 is already used
if getent group 9999 &>/dev/null; then
    echo "[warning] A group with GID '9999' already exists."

    # remove GID 9999
    sudo groupdel $(getent group "9999" | awk -F: '{print $1}')
    echo "[info] Group with GID '9999' has been deleted."

fi

# Check if the partner_name group already exists (maybe different group ID)
if getent group "$partner_name" &>/dev/null; then
    echo "[warning] Group name '$partner_name' already exists."

    # remove the exists partner_name group
    sudo groupdel $partner_name
    echo "[info] Group name '$partner_name' has been deleted."
fi

# Create group with GID 9999
sudo groupadd -g 9999 "$partner_name"
echo "[info] Group name '$partner_name' with GID '9999' created."

# Declare 2 variables containing remote path to mount
file_store_share="10.185.59.178:/mg_partner_fs/partner-share"
file_store_partner="10.185.59.178:/mg_partner_fs/$partner_name"

# Loop through the directories and create them if they don't exist
directories=("/mnt/partner-filestore/partner-share" "/mnt/partner-filestore/$partner_name")
for dir in "${directories[@]}"; do
    if [ ! -d "$dir" ]; then
        sudo mkdir -p "$dir"
        echo "[info] Directory '$dir' created."
    else
        echo "[info] Directory '$dir' already exists."
    fi
done

# Check if any directory is not mounted
subdirectories=$(find "/mnt/partner-filestore" -mindepth 1 -maxdepth 1 -type d)
is_not_mounted=false
for dir in $subdirectories; do
    if ! mountpoint -q "$dir"; then
        is_not_mounted=true
        echo "[info] Directory '$dir' is not mounted."
    else
        echo "[warning] Directory '$dir' has been mounted."
    fi
done

# If any directory is not mounted, remove corresponding rows in /etc/fstab
if "$is_not_mounted"; then
    # remove all mounting command in /etc/fstab
    sudo sed -i "/^10.185.59.178:\/mg_partner_fs\//d" /etc/fstab
    sudo umount -q /mnt/partner-filestore/*
    echo "[info] Mounting rows has been removed from '/etc/fstab'"

    # write mounting rows command into /etc/fstab
    sudo sh -c "echo '$file_store_share /mnt/partner-filestore/partner-share nfs defaults,_netdev 0 0' >> /etc/fstab"
    sudo sh -c "echo '$file_store_partner /mnt/partner-filestore/$partner_name nfs defaults,_netdev 0 0' >> /etc/fstab"
    echo "[info] Writed mounting rows into '/etc/fstab'"

    # mount
    sudo mount -a
    echo "[info] Mounting Filestore for $partner_name has been successful."

else
    echo "[info] Filestore for $partner_name are mounted"
fi

# Consider NFS server-side permissions; this command may not be effective for NFS mounts
sudo chgrp -R 9999 "/mnt/partner-filestore/"
sudo chmod -R 775 "/mnt/partner-filestore/"
# --------------------------------------------- Mounting done ---------------------------------------------

# When Startup the VM then git pull the latest code
# using sudo su as root
sudo su

# change to directory where .git is located
cd /opt/git-for-pull/modgut_corporate_partner

# checkout the develop branch
git checkout develop

# pull the latest changes from the remote repository
output=$(git pull)

# Check output of git pull command
if [[ $output == *"Already up to date."* ]]; then
    echo "[info] Repository is up to date. No changes pulled."
else
    echo "[info] Changes pulled from remote repository."
    cp -r /opt/git-for-pull/modgut_corporate_partner/template/* /opt/partner-template-web/template/ && chmod -R ugo=rwX /opt/partner-template-web/template/
fi

cd /opt/partner-template-web/template && docker-compose down && docker-compose up -d

# Update the app version
cd /opt/partner-template-web/template/backend/src
pip install python-dotenv psycopg2-binary
python3 update_app_ver_startup.py $host_name