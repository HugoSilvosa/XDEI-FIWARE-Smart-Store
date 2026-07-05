# -----------------------------------------------------------------------------
#
#  XDEI – Application Upgraded (Flask + FIWARE NGSI‑v2)
#
#  Hugo Silvosa - Sergio Castiñeiras
#
#  Last modified: 06 / 05 / 2025
#
# -----------------------------------------------------------------------------

import requests
import json

# Orion Context Broker (NGSI‑v2)
base_path = 'http://localhost:1026/v2'

headers = {
    "Content-Type": "application/json",
    "Accept": "application/json",
    "Link": '<https://uri.etsi.org/ngsi-ld/v1/ngsi-ld-core-context.jsonld>; '
            'rel="http://www.w3.org/ns/json-ld#context"; type="application/ld+json"'
}




# ---------------------------------------------------------------------------
# CRUD ENTIDADES
# ---------------------------------------------------------------------------

def create_entity(entity):
    r = requests.post(f"{base_path}/entities", json=entity)
    return r.status_code


def read_entity(entity_id, options=None, attrs=None):
    params = {}
    if options:
        params["options"] = options
    if attrs:
        params["attrs"] = attrs
    r = requests.get(f"{base_path}/entities/{entity_id}", params=params)
    return r.status_code, (r.json() if r.ok else None)



def list_entities(type=None, options='count', attrs=None, query=None):
    params = {'options': options}
    if type:
        params['type'] = type
    if attrs:
        params['attrs'] = attrs
    if query:
        params['q'] = query

    r = requests.get(f"{base_path}/entities", params=params)
    return (r.status_code, r.json()) if r.ok else (r.status_code, None)


def delete_entity(entity_id):
    r = requests.delete(f"{base_path}/entities/{entity_id}")
    return r.status_code


# ---------------------------------------------------------------------------
# CRUD ATRIBUTOS
# ---------------------------------------------------------------------------

def read_attr(entity_id, attr):
    r = requests.get(f"{base_path}/entities/{entity_id}/attrs/{attr}")
    return r.status_code, (r.json() if r.ok else None)


def update_attr(entity_id, attr, val):
    payload = {"type": "Property", "value": val}
    r = requests.put(f"{base_path}/entities/{entity_id}/attrs/{attr}/value",
                     headers=headers, data=json.dumps(payload))
    return r.status_code


def update_attrs(entity_id, attrs_vals):
    payload = {a: {"type": "Property", "value": v} for a, v in attrs_vals.items()}
    r = requests.patch(f"{base_path}/entities/{entity_id}/attrs",
                       headers=headers, data=json.dumps(payload))
    return r.status_code


def delete_attr(entity_id, attr):
    r = requests.delete(f"{base_path}/entities/{entity_id}/attrs/{attr}")
    return r.status_code



# ------------------------- FUNCIONES PRÁCTICA 3
# ---------------------------------------------------------------------------
# CRUD SUSCRIPCIONES
# ---------------------------------------------------------------------------

common_headers = {
    "Accept": "application/json",
    "fiware-service": "openiot",
    "fiware-servicepath": "/"
}
post_headers = {
    "Content-Type": "application/json",
    "Accept": "application/json",
    "fiware-service": "openiot",
    "fiware-servicepath": "/"
}

def create_subscription(description, entities_id_pattern, condition_attrs, notif_http_url, notif_attrs, notif_metadata, throttling=None):
    subscription = {
        "description": description,
        "subject": {
            "entities": [
                {"idPattern": entities_id_pattern}
            ],
            "condition": {
                "attrs": condition_attrs
            }
        },
        "notification": {
            "http": {"url": notif_http_url},
            "attrs": notif_attrs,
            "metadata": notif_metadata
        }
    }
    if throttling is not None:
        subscription["throttling"] = throttling

    r = requests.post(base_path + '/subscriptions', json=subscription, headers=post_headers)
    return r.status_code

def read_subscriptions():
    try:
        r = requests.get(base_path + '/subscriptions', headers=common_headers)
        if r.status_code == 200:
            return (200, json.loads(r.text))
        elif r.status_code == 404:
            return (200, [])
        else:
            print(f"Error when reading subs: {r.status_code}, {r.text}")
            return (r.status_code, [])
    except Exception as e:
        print(f"Error when reading subs: {str(e)}")
        return (500, [])

def delete_subscription(sub_id):
    r = requests.delete(base_path + f'/subscriptions/{sub_id}', headers=common_headers)
    return r.status_code

def delete_subscriptions(ids):
    codes = []
    for sub_id in ids:
        code = delete_subscription(sub_id)
        codes.append(code)
    return codes
