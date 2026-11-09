#!/usr/bin/env bash
# Checks the machine for the guides in examples/rheinrausch/: the tools, one AI coding assistant, and the optional parts
# (Node.js for the headless guide, Java for the fs-cli import of the starting project). Reads versions only. Installs nothing,
# changes nothing, sends nothing but one request to github.com. macOS and Linux; on Windows run it in Git Bash or WSL.
#
#   scripts/check-prerequisites.sh
#
# Exit 1 when something required is missing. The toolkit and the connection have their own checks: scripts/check-skills.py and
# scripts/check-connection.py.

ok=0; warn=0; miss=0

line() { printf '  %-5s %-16s %s\n' "$1" "$2" "$3"; }

have() { command -v "$1" >/dev/null 2>&1; }

check_required() {  # name, command, version-command
  if have "$2"; then line "OK" "$1" "$($3 2>&1 | head -1)"; ok=$((ok+1))
  else line "MISS" "$1" "not found (required)"; miss=$((miss+1)); fi
}

check_optional() {  # name, command, version-command, note
  if have "$2"; then line "OK" "$1" "$($3 2>&1 | head -1)"; ok=$((ok+1))
  else line "skip" "$1" "not found ($4)"; fi
}

echo
echo "Required for every guide"
check_required "git"     git     "git --version"
check_required "python3" python3 "python3 --version"
check_required "curl"    curl    "curl --version"
check_required "jq"      jq      "jq --version"

echo
echo "AI coding assistant (one is enough, with your own licence)"
found_ai=0
for pair in "Claude Code:claude:claude --version" "Copilot CLI:copilot:copilot --version" "Codex CLI:codex:codex --version" "Gemini CLI:gemini:gemini --version" "Cursor:cursor:cursor --version"; do
  name="${pair%%:*}"; rest="${pair#*:}"; cmd="${rest%%:*}"; ver="${rest#*:}"
  if have "$cmd"; then line "OK" "$name" "$($ver 2>&1 | head -1)"; ok=$((ok+1)); found_ai=1; fi
done
if [ "$found_ai" -eq 0 ]; then line "MISS" "AI assistant" "none found on PATH. A desktop app counts too; then check the toolkit with scripts/check-skills.py"; miss=$((miss+1)); fi

echo
echo "Guide B (headless): a frontend app"
check_optional "node" node "node --version" "needed for Guide B; an active LTS release"
check_optional "npm"  npm  "npm --version"  "comes with node"

echo
echo "Import of the starting project with fs-cli"
if have java; then
  v=$(java -version 2>&1 | head -1)
  major=$(printf '%s' "$v" | sed -E 's/.*"([0-9]+)(\.[0-9]+)?.*/\1/')
  if [ "${major:-0}" -ge 21 ] 2>/dev/null; then line "OK" "java" "$v"; ok=$((ok+1))
  else line "WARN" "java" "$v (21 or newer for fs-cli)"; warn=$((warn+1)); fi
else
  line "skip" "java" "not found (only for the fs-cli import, see examples/rheinrausch/project-export/README.md)"
fi

echo
echo "Network"
if have curl; then
  code=$(curl -s -o /dev/null -m 8 -w '%{http_code}' https://github.com 2>/dev/null)
  if [ "$code" = "200" ] || [ "$code" = "301" ] || [ "$code" = "302" ]; then line "OK" "github.com" "reachable (HTTP $code)"; ok=$((ok+1))
  else line "WARN" "github.com" "not reachable (HTTP ${code:-none}); the toolkit install needs it. Proxy or VPN?"; warn=$((warn+1)); fi
fi

echo
echo "Result: $ok ok, $warn warning(s), $miss missing"
if [ "$miss" -gt 0 ]; then echo "Fix the MISS lines first. examples/rheinrausch/START-HERE.md says what each is for."; exit 1; fi
exit 0
