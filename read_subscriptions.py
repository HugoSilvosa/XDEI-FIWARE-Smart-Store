# -----------------------------------------------------------------------------
#
#  XDEI – Application Upgraded (Flask + FIWARE NGSI‑v2)
#
#  Hugo Silvosa - Sergio Castiñeiras
#
#  Last modified: 06 / 05 / 2025
#
# -----------------------------------------------------------------------------
import ngsiv2

status, subs = ngsiv2.read_subscriptions()
if status == 200 and subs is not None:
    print(f"{'ID':<40} {'Description':<60} {'Status':<10}")
    print("-" * 110)
    for sub in subs:
        sub_id = sub.get('id', '')
        desc = sub.get('description', '')
        st = sub.get('status', '')
        print(f"{sub_id:<40} {desc:<60} {st:<10}")
else:
    print(f"Error when reading subs (code {status})")
