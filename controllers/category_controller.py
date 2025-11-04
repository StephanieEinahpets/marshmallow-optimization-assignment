from flask import jsonify, request

from db import db
from models.category import Categories, category_schema, categories_schema
from util.reflection import populate_object



def create_category():
  post_data = request.form if request.form else request.get_json()
  category_name = post_data.get('category_name')
  
  if not category_name:
    return jsonify({"message": "category_name is required"}), 400
  
  new_category = Categories(category_name)
  
  try:
    db.session.add(new_category)
    db.session.commit()
  except Exception as e:
    db.session.rollback()
    return jsonify({"message": "unable to create record", "error": str(e)}), 400
  
  return jsonify({"message": "category created", "result": category_schema.dump(new_category)}), 201


def get_categories():
  category_query = db.session.query(Categories).all()
  return jsonify({"message": "categories found", "results": categories_schema.dump(category_query)}), 200


def get_category_by_id(category_id):
  category_query = db.session.query(Categories).filter(Categories.category_id == category_id).first()
  
  if not category_query:
    return jsonify({"message": "category not found"}), 404
  
  return jsonify({"message": "category found", "result": category_schema.dump(category_query)}), 200


def update_category_by_id(category_id):
  category_query = db.session.query(Categories).filter(Categories.category_id == category_id).first()
  
  if not category_query:
    return jsonify({"message": "category not found"}), 404
  
  post_data = request.form if request.form else request.get_json()
  populate_object(category_query, post_data)
  
  try:
    db.session.commit()
    return jsonify({"message": "category updated", "result": category_schema.dump(category_query)}), 200
  except Exception as e:
    db.session.rollback()
    return jsonify({"message": "unable to update record", "error": str(e)}), 400


def delete_category_by_id(category_id):
  query = db.session.query(Categories).filter(Categories.category_id == category_id).first()
  
  if not query:
    return jsonify({"message": "category not found"}), 404
  
  try:
    db.session.delete(query)
    db.session.commit()
    return jsonify({"message": "category deleted"}), 200
  except Exception as e:
    db.session.rollback()
    return jsonify({"message": "unable to delete category", "error": str(e)}), 400