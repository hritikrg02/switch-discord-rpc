#!/usr/bin/env bash

. ./.venv/switch-discord-rpc/bin/activate
echo $$ > rpc.pid
exec python main.py $1
exit 0
