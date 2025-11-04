from flask import jsonify, request

from db import db
from models.company import Companies, company_schema, companies_schema
from util.reflection import populate_object


def create_company():
  post_data = request.form if request.form else request.get_json()
  
  company_name = post_data.get('company_name')
  
  if not company_name:
    return jsonify({"message": "company_name is required"}), 400
  
  new_company = Companies(company_name)
  
  try:
    db.session.add(new_company)
    db.session.commit()
  except Exception as e:
    db.session.rollback()
    return jsonify({"message": "unable to create record", "error": str(e)}), 400
  
  return jsonify({"message": "company created", "result": company_schema.dump(new_company)}), 201


def get_companies():
  company_query = db.session.query(Companies).all()
  return jsonify({"message": "companies found", "results": companies_schema.dump(company_query)}), 200


def get_company_by_id(company_id):
  company_query = db.session.query(Companies).filter(Companies.company_id == company_id).first()
  
  if not company_query:
      return jsonify({"message": "company not found"}), 404
  
  return jsonify({"message": "company found", "result": company_schema.dump(company_query)}), 200


def update_company_by_id(company_id):
  company_query = db.session.query(Companies).filter(Companies.company_id == company_id).first()
  
  if not company_query:
    return jsonify({"message": "company not found"}), 404
  
  post_data = request.form if request.form else request.get_json()
  populate_object(company_query, post_data)
  
  try:
    db.session.commit()
    return jsonify({"message": "company updated", "result": company_schema.dump(company_query)}), 200
  except Exception as e:
    db.session.rollback()
    return jsonify({"message": "unable to update record", "error": str(e)}), 400


def delete_company_by_id(company_id):
  company_query = db.session.query(Companies).filter(Companies.company_id == company_id).first()
  
  if not company_query:
    return jsonify({"message": "company not found"}), 404
  
  try:
    db.session.delete(company_query)
    db.session.commit()
    return jsonify({"message": "company deleted"}), 200
  except Exception as e:
    db.session.rollback()
    return jsonify({"message": "unable to delete company", "error": str(e)}), 400