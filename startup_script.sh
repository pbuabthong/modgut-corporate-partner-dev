#!/bin/bash              
WEBHOOK_URL="http://34.142.241.45:8080/api/webhook/webhook_callback"
VM_NAME=$(curl -H "Metadata-Flavor: Google" http://metadata.google.internal/computeMetadata/v1/instance/name)
ls -la
echo "$VM_NAME"
JSON_DATA='"vm_name": "'"$VM_NAME"'"'
echo "$JSON_DATA"
# TODO: replace antza-555 with formal one
if curl -X POST -H "Content-Type: application/json" -H "X-Webhook-Api-Key: antza-555" --data "{$JSON_DATA}" "$WEBHOOK_URL"; then
    echo "Webhook message sent successfully."
else
    echo "Failed to send webhook message."
fi

# Read the content of xxx.pub file
PUBLIC_KEY_CONTENT=$1

# Append the public key content to authorized_keys file if it doesn't exist
if grep -qF "$DECODED_PUBLIC_KEY" /home/ansible_user/.ssh/authorized_keys; then
    echo "Public key already exists in authorized_keys file."
else
    echo "$DECODED_PUBLIC_KEY" | sed 's/^\s*//;s/\s*$//' >> /home/ansible_user/.ssh/authorized_keys
    echo "Public key added to authorized_keys file."
fi