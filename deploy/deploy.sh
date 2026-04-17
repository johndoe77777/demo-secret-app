#!/bin/bash

SERVER="prod.hackandfix.com"
USER="deploy"
KEY_PATH="./id_rsa"          
REMOTE_DIR="/var/www/secretapp"

echo "[*] Deploying to $SERVER..."

rsync -avz -e "ssh -i $KEY_PATH -o StrictHostKeyChecking=no" \
    ./ "$USER@$SERVER:$REMOTE_DIR"

ssh -i "$KEY_PATH" "$USER@$SERVER" "
    cd $REMOTE_DIR
    source venv/bin/activate
    pip install -r requirements.txt
    systemctl restart secretapp
"

echo "[+] Deploy complete."
