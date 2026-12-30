#!/bin/bash
# usage: hfput.sh MEDIA_ID FILE  -> PUT file to the presigned URL found in the session transcript
id=$1; f=$2
T=$(ls -t "$HOME"/.claude/projects/*/*.jsonl | head -1)
url=$(tail -c 4000000 "$T" | grep -oE "https://upload.higgsfield.ai/[^\"'\\ ]*${id}\.[a-z0-9]+\?[^\"'\\ ]*" | tail -1)
[ -z "$url" ] && { echo "no url for $id"; exit 1; }
ext="${f##*.}"; case $ext in mp4) ct=video/mp4;; png) ct=image/png;; jpg|jpeg) ct=image/jpeg;; mp3) ct=audio/mpeg;; wav) ct=audio/wav;; *) ct=application/octet-stream;; esac
curl -s -o /dev/null -w "%{http_code}\n" -X PUT -H "Content-Type: $ct" -H "If-None-Match: *" --data-binary @"$f" "$url"
