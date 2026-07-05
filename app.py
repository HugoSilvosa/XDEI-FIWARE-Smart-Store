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
from flask import (
    Flask, render_template, request,
    redirect, url_for, abort, flash
)
import math


app = Flask(__name__)
app.secret_key = "secreto"


@app.route("/")
@app.route("/home")
def home():
    return render_template("home.html")


@app.route("/products")
def display_products():
    (status, products) = ngsiv2.list_entities(type = 'Product', options = 'keyValues')
    if status == 200: 
      return render_template('products.html', products = products)
    else:
        return abort(int(status))


@app.route("/products/<id>")
def display_product(id): 
    full_id = f"urn:ngsi-ld:Product:{id}"  
    
    (status, product) = ngsiv2.read_entity(full_id) 
        
    if status == 200:
        (status, inventory_items) = ngsiv2.list_entities(
            type='InventoryItem', 
            options='keyValues', 
            query=f'refProduct=={full_id}'  
        )
        return render_template('product.html', product=product, inventory_items=inventory_items)
    else:
        return abort(int(status))

@app.route("/stores")
def display_stores():
    (status, stores) = ngsiv2.list_entities(type = 'Store', options = 'keyValues')
    if status == 200: 
        return render_template('stores.html', stores = stores)
    else:
        return abort(int(status))

    
@app.route("/stores/<id>")
def display_store(id): 

    full_id = f"urn:ngsi-ld:Store:{id}" # Para recortar la url a solo el id (no ngsi-ld) 

    (status, store) = ngsiv2.read_entity(full_id)
    if status == 200:
        zoom = 15
        coords = store['location']['value']['coordinates']
        lon_deg = coords[0]
        lat_deg = coords[1]
        
        n = 1 << zoom
        lat_rad = math.radians(lat_deg)
        xtile = int((lon_deg + 180.0) / 360.0 * n)  
        ytile = int((1.0 - (math.asinh(math.tan(lat_rad)) / math.pi)) / 2.0 * n)

        
        (status, inventory_items) = ngsiv2.list_entities(
            type='InventoryItem', 
            options='keyValues', 
            query=f'refStore=={full_id}'
        )
        
        return render_template(
            'store.html', store=store, inventory_items=inventory_items, zoom=zoom, xtile=xtile, ytile=ytile
        )
    else:
        return abort(int(status))


# 
@app.route("/subscriptions")
def subscriptions():
    status, subs = ngsiv2.read_subscriptions()
    if status == 200:
        subs = subs or []  # Si subs es None, lo convertimos en lista vacía
        return render_template("subscriptions.html", subscriptions=subs)
    else:
        return abort(status)

@app.route("/subscriptions/<sub_id>/edit", methods=["GET", "POST"])
def edit_subscription(sub_id: str):
    if request.method == "POST":
        try:
            desc = request.form["description"]
            pattern = request.form["entities_id_pattern"]
            condition_attrs = [a.strip() for a in request.form["condition_attrs"].split(",") if a.strip()]
            notif_url = request.form["notif_http_url"]
            notif_attrs = [a.strip() for a in request.form["notif_attrs"].split(",") if a.strip()]
            notif_metadata = [a.strip() for a in request.form["notif_metadata"].split(",") if a.strip()]
            throttling = request.form.get("throttling")
            throttling = int(throttling) if throttling else None

            ngsiv2.delete_subscription(sub_id)

            status = ngsiv2.create_subscription(
                desc,
                pattern,
                condition_attrs,
                notif_url,
                notif_attrs,
                notif_metadata,
                throttling,
            )

            url = url_for("subscriptions")
            return redirect(url) if status in [201, 204] else abort(status)
        except Exception as e:
            print(f"[ERROR] edit_subscription: {e}")
            return redirect(url_for("subscriptions"))

    status, subs = ngsiv2.read_subscriptions()
    subscription = next((s for s in subs if s.get('id') == sub_id), None) if status == 200 else None
    return render_template("edit_subscription.html", subscription=subscription) if subscription else abort(404)


@app.route("/subscriptions/add", methods=["GET", "POST"])
def add_subscription():
    if request.method == "POST":
        desc = request.form.get("description")
        pattern = request.form.get("entities_id_pattern")
        condition_attrs = request.form.get("condition_attrs").split(",")  
        notif_url = request.form.get("notif_http_url")
        notif_attrs = request.form.get("notif_attrs").split(",")
        notif_metadata = request.form.get("notif_metadata").split(",")
        throttling = request.form.get("throttling")
        throttling = int(throttling) if throttling else None
        code = ngsiv2.create_subscription(desc, pattern, condition_attrs, notif_url, notif_attrs, notif_metadata, throttling)
        return redirect(url_for('subscriptions'))
    else:
        return render_template("add_subscription.html")

@app.route("/subscriptions/<sub_id>/delete", methods=["POST"])
def delete_subscription(sub_id):
    try:
        status = ngsiv2.delete_subscription(sub_id)
        return redirect(url_for("subscriptions")) if status in [204] else abort(status)
    except Exception as e:
        print(f"[ERROR] delete_subscription: {e}")
        return redirect(url_for("subscriptions"))




@app.route("/visualizaciones")
def visualizaciones():
    return render_template('visualizaciones.html')



@app.route("/about")
def about():
    return render_template("about.html")


@app.errorhandler(404)
def not_found_error(error):
    return render_template("error.html", error_code=404, message="Page not found"), 404

@app.errorhandler(500)
def internal_error(error):
    return render_template("error.html", error_code=500, message="Internal server error"), 500