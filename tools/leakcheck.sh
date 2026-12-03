#!/bin/sh
# Fails if anything git would publish looks like a credential, a session value, a real mailbox,
# a phone number, an IPv6 address or a personal field with a value.
#   npm run check:leaks            LEAK_EXTRA='<regex>' adds local patterns (the account owner's name, say)
cd "$(dirname "$0")/.." || exit 2
git ls-files -co --exclude-standard -z | grep -zv -e '^tools/redact.test.ts$' -e '^tools/leakcheck.sh$' -e '^package-lock.json$' |
  xargs -0 grep -nIE \
    -e 'xkeysib-|xsmtpsib-' \
    -e 'eyJ[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]{20,}' \
    -e '(cf_clearance|__cf_bm|ACCOUNTSESSID|auth)=[A-Za-z0-9._%-]{16,}' \
    -e '[A-Za-z0-9._%+-]+@(gmail|googlemail|hotmail|outlook|live|yahoo|icloud|proton|protonmail)\.[a-z.]+' \
    -e '\+[0-9]{10,14}\b' \
    -e '\b([0-9a-fA-F]{1,4}:){4,7}[0-9a-fA-F]{1,4}\b' \
    -e 'sibforms\.com/serve/[A-Za-z0-9]{8}|templates/(email/)?import/[A-Za-z0-9_-]{16}' \
    -e '(phone_number|street_address|postal_code|ip_address)\\?"[: ]+\\?"[^"\\{]{4,}' \
    ${LEAK_EXTRA:+-e "$LEAK_EXTRA"} |
  grep -vE '\+10000000000|\+33612345678|2001:db8|"(phone_number|street_address|postal_code)": "[A-Za-z_.]+"|leakcheck|build_catalog.py' | cut -c1-200 | head -40 | grep . && { echo 'LEAK CHECK FAILED'; exit 1; }
echo 'leak check passed'
