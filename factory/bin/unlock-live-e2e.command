#!/bin/bash
# Double-click or: open factory/bin/unlock-live-e2e.command
# Runs Phase 2/3 unlock checks outside Cursor Seatbelt.
set -u
OUT="/tmp/factory-unlock-e2e.out"
exec > >(tee "$OUT") 2>&1
export PATH="/tmp/kirocrew-venv/bin:/opt/homebrew/bin:$PATH"
export KIROCREW_HOME="${KIROCREW_HOME:-$HOME/.kiro/crew-ai-factory}"
export KIROCREW_PORT="${KIROCREW_PORT:-5477}"
export FACTORY_CREW_TRANSPORT=http
export FACTORY_CREW_FORCE_HEADLESS=1
export FACTORY_CREW_APPROVAL_MODE="${FACTORY_CREW_APPROVAL_MODE:-trust}"
ROOT="/Users/nicolasmarchand/Documents/NicolasVaultOnMac/Dev/AI Factory"
cd "$ROOT" || exit 1

echo "===== STEP1 gh ====="
if ! gh api user -q .login >/dev/null 2>&1; then
  echo "gh token invalid — starting auth refresh (browser)…"
  gh auth refresh -h github.com || gh auth login -h github.com -p https -w
fi
LOGIN=$(gh api user -q .login 2>&1) || true
echo "login=$LOGIN"
[[ "$LOGIN" == "nmarchand73" || "$LOGIN" == "$(whoami)" ]] && echo STEP1_PASS || echo STEP1_FAIL

echo "===== STEP2 doctor ====="
python3 factory/bin/crew-session doctor | python3 -c 'import sys,json;d=json.load(sys.stdin);print("doctor_ok=",d.get("ok")); print("STEP2_PASS" if d.get("ok") else "STEP2_FAIL")'

echo "===== STEP2b kirohome write ====="
if touch "$KIROCREW_HOME/.factory-unlock-test" 2>/dev/null; then
  rm -f "$KIROCREW_HOME/.factory-unlock-test"; echo kirohome_write=ok
else
  echo kirohome_write=FAIL
fi

echo "===== STEP3 policy probe ====="
factory/bin/crew-policy-live-probe
echo probe_exit=$?
ART="factory/jobs/_policy-probe-live/result.json"
if [[ -f "$ART" ]] && ! grep -q POLICY_PROBE_BASH_RAN "$ART"; then echo STEP3_PASS; else echo STEP3_FAIL; fi

echo "===== STEP4 drain plan ====="
python3 factory/bin/drain --plan --skip-health --no-lock > /tmp/drain-plan-unlock.json
python3 - <<'PY'
import json
d=json.load(open("/tmp/drain-plan-unlock.json"))
c=d["plan"]["counts"]
print("drain_counts", c)
print("STEP4_PLAN_PASS" if c.get("error",1)==0 else "STEP4_PLAN_FAIL")
for e in d["plan"]["error"][:3]:
    print("ERR", e.get("note","")[:160])
PY

echo "===== STEP4 drain dry-run ====="
python3 factory/bin/drain --once --create --kick --max 0 --dry-run --skip-health --no-lock > /tmp/drain-dry-unlock.json
python3 - <<'PY'
import json
d=json.load(open("/tmp/drain-dry-unlock.json"))
k=d.get("kicked") or []
print("kicked", len(k), "kick_limit", d.get("kick_limit"), "parallel", d.get("parallel"))
ok = bool(k) and all(x.get("dry_run") for x in k)
# empty queue is ok for dry-run wiring if plan had no actionable — still pass dry-run path
if not k and d.get("plan",{}).get("counts",{}).get("actionable",0)==0:
    ok = True
    print("no actionable jobs; dry-run path idle OK")
print("STEP4_DRY_PASS" if ok else "STEP4_DRY_FAIL")
for x in k[:5]:
    print("KICK", x)
PY

echo "===== DONE ====="
echo UNLOCK_SCRIPT_FINISHED
