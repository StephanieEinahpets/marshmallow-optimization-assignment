import uuid
from sqlalchemy.dialects.postgresql import UUID
import marshmallow as ma

from db import db, product_categories


class Products(db.Model):
  __tablename__ = "Products"

  product_id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
  product_name = db.Column(db.String(), nullable=False)
  description = db.Column(db.String())
  price = db.Column(db.Float())
  active = db.Column(db.Boolean(), default=True)
  company_id = db.Column(UUID(as_uuid=True), db.ForeignKey("Companies.company_id"), nullable=False)
  
  company = db.relationship("Companies", back_populates='products')
  categories = db.relationship("Categories", secondary=product_categories, back_populates="products")
  warranty = db.relationship("Warranties", back_populates="product", uselist=False, cascade="all, delete-orphan")

  def __init__(self, product_name, description, price, company_id, active=True):
    self.product_name = product_name
    self.description = description
    self.price = price
    self.company_id = company_id
    self.active = active


class ProductsSchema(ma.Schema):
  class Meta:
    fields = ['product_id', 'product_name', 'description', 'price', 'active', 'company', 'categories', 'warranty']
  
  product_id = ma.fields.UUID()
  product_name = ma.fields.Str()
  description = ma.fields.Str()
  price = ma.fields.Float()
  active = ma.fields.Bool()
  company = ma.fields.Nested("CompaniesSchema", exclude=['products'])
  categories = ma.fields.Nested("CategoriesSchema", many=True, exclude=['products'])
  warranty = ma.fields.Nested("WarrantiesSchema", exclude=['product'])

product_schema = ProductsSchema()
products_schema = ProductsSchema(many=True)