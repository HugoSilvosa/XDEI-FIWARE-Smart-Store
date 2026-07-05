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
    ids = [sub['id'] for sub in subs]
    codes = ngsiv2.delete_subscriptions(ids)
    print(f"Eliminadas {len(codes)} suscripciones (códigos: {codes})")
else:
    print(f"No se pudieron obtener suscripciones. Código de respuesta: {status}")
