from flask import jsonify, request

from db import db
from models.warranty import Warranties, warranty_schema, warranties_schema
from util.reflection import populate_object


def create_warranty():
  post_data = request.form if request.form else request.get_json()
  product_id = post_data.get('product_id')
  warranty_months = post_data.get('warranty_months')

  if not product_id or not warranty_months:
    return jsonify({"message": "product_id and warranty_months are required"}), 400
  
  new_warranty = Warranties(product_id, warranty_months)
  
  try:
    db.session.add(new_warranty)
    db.session.commit()
  except Exception as e:
    db.session.rollback()
    return jsonify({"message": "unable to create record", "error": str(e)}), 400
  
  return jsonify({"message": "warranty created", "result": warranty_schema.dump(new_warranty)}), 201


def get_warranty_by_id(warranty_id):
  warranty_query = db.session.query(Warranties).filter(Warranties.warranty_id == warranty_id).first()

  if warranty_query:
    return jsonify({"message": "warranty found", "result": warranty_schema.dump(warranty_query)}), 200
  
  return jsonify({"message": "warranty not found"}), 404


def update_warranty_by_id(warranty_id):
  warranty_query = db.session.query(Warranties).filter(Warranties.warranty_id == warranty_id).first()
  
  if not warranty_query:
    return jsonify({"message": "warranty not found"}), 404
  
  post_data = request.form if request.form else request.get_json()
  populate_object(warranty_query, post_data)
  
  try:
    db.session.commit()
    return jsonify({"message": "warranty updated", "result": warranty_schema.dump(warranty_query)}), 200
  except Exception as e:
    db.session.rollback()
    return jsonify({"message": "unable to update record", "error": str(e)}), 400


def delete_warranty_by_id(warranty_id):
  query = db.session.query(Warranties).filter(Warranties.warranty_id == warranty_id).first()
  
  if not query:
    return jsonify({"message": "warranty not found"}), 404
  
  try:
    db.session.delete(query)
    db.session.commit()
    return jsonify({"message": "warranty deleted"}), 200
  except Exception as e:
    db.session.rollback()
    return jsonify({"message": "unable to delete warranty", "error": str(e)}), 400