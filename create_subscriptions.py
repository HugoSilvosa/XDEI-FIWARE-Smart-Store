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

notif_url = "http://quantumleap:8668/v2/notify"

#  MotionSensors global
description = "Notify QuantumLeap of all Motion Sensor count changes"
entities_pattern = "Motion.*"
condition_attrs = ["count"]
notif_attrs = ["count"]
notif_metadata = ["dateCreated", "dateModified"]
code = ngsiv2.create_subscription(description, entities_pattern, condition_attrs, notif_url, notif_attrs, notif_metadata)
print(f"MotionSensors: código {code}")

#  Doors global
description = "Notify QuantumLeap of all Door state changes"
entities_pattern = "Door.*"
condition_attrs = ["state"]
notif_attrs = ["state"]
notif_metadata = ["dateCreated", "dateModified"]
code = ngsiv2.create_subscription(description, entities_pattern, condition_attrs, notif_url, notif_attrs, notif_metadata)
print(f"Doors: código {code}")


# 4 Lamparas
lamp_ids = ["001", "002", "003", "004"]
for lid in lamp_ids:
    description = f"Notify QuantumLeap of Lamp {lid} changes every five seconds"
    entities_pattern = lid  
    condition_attrs = ["luminosity", "location"]
    notif_attrs = ["luminosity", "location"]
    notif_metadata = ["dateCreated", "dateModified"]
    code = ngsiv2.create_subscription(
        description,
        entities_pattern,
        condition_attrs,
        notif_url,
        notif_attrs,
        notif_metadata,
        throttling=5
    )
    print(f"Lamp {lid}: código {code}")
