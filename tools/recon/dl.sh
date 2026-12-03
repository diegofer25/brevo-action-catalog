#!/bin/bash
# Download one public static file (plain GET, no cookies) into raw/ and log it in raw/_manifest.tsv.
# usage: dl.sh <url> <local-name>
# Refuses to go past the task cap: 40 bundle files or 60 MB total in the manifest.
set -u
url="$1"; name="$2"
raw="./recon/app-surface/raw"
man="$raw/_manifest.tsv"
UA='Mozilla/5.0 (compatible; api-research)'
[ -f "$man" ] || printf 'file\turl\thttp_status\tbytes\tcontent_type\n' > "$man"
count=$(($(wc -l < "$man") - 1))
total=$(awk -F'\t' 'NR>1{s+=$4}END{print s+0}' "$man")
if [ "$count" -ge 40 ] || [ "$total" -ge 62914560 ]; then echo "CAP REACHED ($count files, $total bytes): skip $url"; exit 3; fi
if grep -qF "	$url	" "$man"; then echo "already have $url"; exit 0; fi
out=$(curl -sS --max-time 90 --compressed -A "$UA" -o "$raw/$name" -w '%{http_code}\t%{size_download}\t%{content_type}' "$url") || { echo "ERR $url"; exit 1; }
sleep 0.6
code=$(printf '%s' "$out" | cut -f1); ctype=$(printf '%s' "$out" | cut -f3)
bytes=$(wc -c < "$raw/$name" | tr -d ' ')
if [ "$code" != "200" ]; then echo "HTTP $code for $url (not kept)"; rm -f "$raw/$name"; exit 2; fi
printf '%s\t%s\t%s\t%s\t%s\n' "$name" "$url" "$code" "$bytes" "$ctype" >> "$man"
echo "ok $name $bytes bytes ($ctype)"
