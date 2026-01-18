from flask import Flask, jsonify, request
from server.inventory import inventory
from server.external_api import fetch_product

app = Flask(__name__)


@app.route("/inventory", methods=["GET"])
def get_inventory():
    return jsonify(inventory), 200


@app.route("/inventory/<int:item_id>", methods=["GET"])
def get_item(item_id: int):
    item = next((i for i in inventory if i["id"] == item_id), None)
    if not item:
        return {"error": "Item not found"}, 404
    return jsonify(item), 200


@app.route("/inventory", methods=["POST"])
def add_item():
    data = request.get_json(silent=True) or {}
    if "name" not in data or "price" not in data or "stock" not in data:
        return {"error": "Missing required fields: name, price, stock"}, 400

    data["id"] = (max([i["id"] for i in inventory]) + 1) if inventory else 1
    inventory.append(data)
    return jsonify(data), 201


@app.route("/inventory/<int:item_id>", methods=["PATCH"])
def update_item(item_id: int):
    item = next((i for i in inventory if i["id"] == item_id), None)
    if not item:
        return {"error": "Item not found"}, 404

    patch = request.get_json(silent=True) or {}
    item.update(patch)
    return jsonify(item), 200


@app.route("/inventory/<int:item_id>", methods=["DELETE"])
def delete_item(item_id: int):
    # mutate list in place to keep references stable
    inventory[:] = [i for i in inventory if i["id"] != item_id]
    return "", 204


@app.route("/lookup/<barcode>", methods=["GET"])
def lookup_product(barcode: str):
    """Helper route: fetch a product from OpenFoodFacts by barcode."""
    product = fetch_product(barcode)
    if not product:
        return {"error": "Product not found"}, 404
    return jsonify(product), 200
