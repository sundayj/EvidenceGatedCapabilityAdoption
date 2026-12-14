#!/bin/sh
# Fixed disposable-guest route, run only inside the outer PID namespace/watchdog.
# Reuses the previously qualified installed proxy config; does not rewrite settings.
set -eu
test ! -e /mnt/c/Windows
test -f /controller/toy-attempt-instrumented-01/attempt.reserved.json
test -f /controller/toy-attempt-instrumented-01/evidence.json
mkdir -m 700 /controller/toy-attempt-instrumented-01/route.claimed
test ! -e /egca-relay/provider.sock
test -z "$(ss -H -ltn 'sport = :38491')"
umask 077
squid -N -f /etc/squid/egca-egress.conf >/dev/null 2>&1 &
sq=$!
relay=''
trap 'test -z "$relay" || kill "$relay" 2>/dev/null || :; kill "$sq" 2>/dev/null || :; rm -f /egca-relay/provider.sock' EXIT
socat UNIX-LISTEN:/egca-relay/provider.sock,fork,mode=0600 TCP4:127.0.0.1:38491 >/dev/null 2>&1 &
relay=$!
i=0
until test -S /egca-relay/provider.sock && ss -H -ltn 'sport = :38491' | grep -q '127.0.0.1:38491'; do
 i=$((i+1)); test "$i" -lt 25; sleep 0.1
done
unshare --net /bin/sh -s <<'NETNS'
set -eu
ip link set dev lo up
test "$(ip -o link | wc -l)" -eq 1
test -z "$(ip -4 route show default)"
test -z "$(ip -6 route show default)"
socat TCP4-LISTEN:38492,bind=127.0.0.1,reuseaddr,fork UNIX-CONNECT:/egca-relay/provider.sock >/dev/null 2>&1 &
bridge=$!
trap 'kill "$bridge" 2>/dev/null || :' EXIT
i=0
until ss -H -ltn 'sport = :38492' | grep -q '127.0.0.1:38492'; do
 i=$((i+1)); test "$i" -lt 25; sleep 0.1
done
cd /work
setpriv --reuid=65534 --regid=65534 --clear-groups --no-new-privs env -i \
 PATH=/usr/bin:/bin HOME=/session CODEX_HOME=/session/codex \
 https_proxy=http://127.0.0.1:38492 HTTPS_PROXY=http://127.0.0.1:38492 \
 HTTP_PROXY=http://127.0.0.1:38492 http_proxy=http://127.0.0.1:38492 NO_PROXY= no_proxy= \
 python3 /opt/egca-toy-instrumented/toy_dispatch.py worker-instrumented 3</controller/toy-attempt-instrumented-01/evidence.json 4<>/controller/toy-attempt-instrumented-01/phases.jsonl
NETNS
