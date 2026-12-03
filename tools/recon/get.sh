#!/bin/bash
# Public recon fetcher: plain GET, no cookies sent, redirects followed by hand so every hop is recorded.
# usage: get.sh <url> <name> [raw-dir]
#   <raw-dir>/<name>.hops.txt  status line + response headers of every hop (set-cookie VALUES redacted)
#   <raw-dir>/<name>.body      body of the last hop
# ponytail: sequential + fixed sleep is the whole rate limiter (<= 2 req/s per host).
set -u
url="$1"; name="$2"
raw="${3:-./recon/app-surface/raw}"
UA='Mozilla/5.0 (compatible; api-research)'
hops="$raw/$name.hops.txt"; body="$raw/$name.body"; tmp="$(mktemp)"
: > "$hops"
for i in 1 2 3 4 5 6 7 8 9 10; do
  code=$(curl -sS --max-time 40 --compressed -A "$UA" -H 'Accept: text/html,application/xhtml+xml,*/*;q=0.8' \
    -H 'Accept-Language: en' -D "$tmp" -o "$body" -w '%{http_code}' "$url" 2>>"$hops") || code="ERR"
  {
    echo "### HOP $i GET $url -> $code"
    # keep cookie NAME + attributes, drop the value
    tr -d '\r' < "$tmp" | sed -E 's/^([Ss]et-[Cc]ookie: *[^=;]+)=[^;]*/\1=<redacted>/'
  } >> "$hops"
  sleep 0.6
  loc=$(tr -d '\r' < "$tmp" | awk 'tolower($1)=="location:"{sub(/^[^:]*: */,"");print;exit}')
  case "$code" in
    301|302|303|307|308)
      [ -z "$loc" ] && break
      case "$loc" in
        http://*|https://*) url="$loc" ;;
        //*) url="https:$loc" ;;
        /*) url="$(printf '%s' "$url" | sed -E 's#^(https?://[^/]+).*#\1#')$loc" ;;
        *) url="$(printf '%s' "$url" | sed -E 's#[^/]*$##')$loc" ;;
      esac ;;
    *) break ;;
  esac
  # robots.txt on these two hosts is "Disallow: /": record the Location, do not fetch it (NOFOLLOW_OFF=1 for the seed URLs the task names).
  if [ -z "${NOFOLLOW_OFF:-}" ]; then case "$url" in
    https://app.brevo.com/*|https://account-app.brevo.com/*) echo "### STOP (robots Disallow: /) next hop not fetched: $url" >> "$hops"; break ;;
  esac; fi
done
rm -f "$tmp"
echo "$name: final=$url code=$code bytes=$(wc -c < "$body" 2>/dev/null | tr -d ' ')"
