from flask import jsonify, request

from db import db
from models.product import Products, product_schema, products_schema
from models.category import Categories, category_schema, categories_schema  # FIXED TYPO: catagories -> categories
from util.reflection import populate_object


def create_product():
    post_data = request.form if request.form else request.get_json()
    
    product_name = post_data.get('product_name')
    description = post_data.get('description')
    price = post_data.get('price')
    company_id = post_data.get('company_id')
    active = post_data.get('active', True)  # Default to True
    
    if not product_name or not company_id or price is None:
        return jsonify({"message": "product_name, company_id, and price are required"}), 400
    
    new_product = Products(product_name, description, price, company_id, active)
    
    try:
        db.session.add(new_product)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return jsonify({"message": "unable to create record", "error": str(e)}), 400
    
    return jsonify({"message": "product created", "result": product_schema.dump(new_product)}), 201


def add_product_to_category():
    post_data = request.form if request.form else request.get_json()
    product_id = post_data.get("product_id")
    category_id = post_data.get("category_id")
    
    if not product_id or not category_id:
        return jsonify({"message": "product_id and category_id are required"}), 400
    
    product_query = db.session.query(Products).filter(Products.product_id == product_id).first()
    category_query = db.session.query(Categories).filter(Categories.category_id == category_id).first()
    
    if not product_query:
        return jsonify({"message": "product not found"}), 404
    if not category_query:
        return jsonify({"message": "category not found"}), 404
    if category_query in product_query.categories:
        return jsonify({"message": "product already in this category"}), 400
    
    try:
        product_query.categories.append(category_query)
        db.session.commit()
        return jsonify({"message": "product added to category", "result": product_schema.dump(product_query)}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"message": "unable to add product to category", "error": str(e)}), 400


def get_products():
    product_query = db.session.query(Products).all()
    return jsonify({"message": "products found", "results": products_schema.dump(product_query)}), 200


def get_active_products():
    active_products_query = db.session.query(Products).filter(Products.active == True).all()
    return jsonify({"message": "active products found", "results": products_schema.dump(active_products_query)}), 200


def get_product_by_id(product_id):
    product_query = db.session.query(Products).filter(Products.product_id == product_id).first()
    
    if not product_query:
        return jsonify({"message": "product not found"}), 404
    
    return jsonify({"message": "product found", "result": product_schema.dump(product_query)}), 200


def get_product_by_company_id(company_id):
    query = db.session.query(Products).filter(Products.company_id == company_id).all()
    return jsonify({"message": "products found", "results": products_schema.dump(query)}), 200


def update_product_by_id(product_id):
    product_query = db.session.query(Products).filter(Products.product_id == product_id).first()
    
    if not product_query:
        return jsonify({"message": "product not found"}), 404
    
    post_data = request.form if request.form else request.get_json()
    populate_object(product_query, post_data)
    
    try:
        db.session.commit()
        return jsonify({"message": "product updated", "result": product_schema.dump(product_query)}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"message": "unable to update record", "error": str(e)}), 400


def delete_product_by_id(product_id):
    query = db.session.query(Products).filter(Products.product_id == product_id).first()
    
    if not query:
        return jsonify({"message": "product not found"}), 404
    
    try:
        db.session.delete(query)
        db.session.commit()
        return jsonify({"message": "product deleted"}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"message": "unable to delete product", "error": str(e)}), 400