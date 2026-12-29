"""Checks whether the saved secret is the public data.gov.in sample key (never prints the key)."""
import os, re
k = os.environ.get("AGMARKNET_API_KEY", "").strip()
m = re.search(r"api-key=([0-9a-fA-F]{20,})", k)
k = m.group(1) if m else k
SAMPLE = "579b464db66ec23bdd000001cdd3946e44ce4aad7209ff7b23ac571b"
msg = f"key length {len(k)}; public sample key: {k == SAMPLE}; same first 20 as sample (all user keys start alike): {k[:20] == SAMPLE[:20]}"
print(msg); os.makedirs("data/logs", exist_ok=True); open("data/logs/agmarknet_test.txt", "w").write(msg + "\n")
