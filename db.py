from flask import Flask
from flask_sqlalchemy import SQLAlchemy
import uuid
from sqlalchemy.dialects.postgresql import UUID

__all__ = ('db', 'init_db', 'product_categories')

db = SQLAlchemy()

product_categories = db.Table('ProductCategories',
    db.Column('product_id', UUID(as_uuid=True), db.ForeignKey('Products.product_id'), primary_key=True),
    db.Column('category_id', UUID(as_uuid=True), db.ForeignKey('Categories.category_id'), primary_key=True)
)

def init_db(app=None, db_instance=None):
  if isinstance(app, Flask) and isinstance(db_instance, SQLAlchemy):
    db_instance.init_app(app)
  else:
    raise ValueError('cannot init db without db and app objects')