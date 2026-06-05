from flask import Blueprint, jsonify

products_routes = Blueprint("products_routes", __name__)

@products_routes.route("/products", methods=["POST"])
def insert_product():
    return jsonify({"message": "Product created successfully"})\

@products_routes.route("/products/<product_name>", methods=["GET"])
def get_product(product_name):
    return jsonify({"message": f"Product {product_name}"})