from app.models.product import Product
from app import db
from decimal import Decimal


class ProductService:
    @staticmethod
    def get_all_products():
        return Product.query.all()

    @staticmethod
    def get_product_by_id(product_id):
        return Product.query.get_or_404(product_id)

    @staticmethod
    def create_product(product_data):
        product = Product(
            name=product_data['name'],
            price=Decimal(product_data['price']),
            description=product_data['description'],
            category=product_data['category'],
            in_stock=product_data.get('in_stock', True)
        )

        db.session.add(product)
        db.session.commit()
        return product

    @staticmethod
    def update_product(product_id, product_data):
        product = Product.query.get_or_404(product_id)

        product.name = product_data['name']
        product.price = Decimal(product_data['price'])
        product.description = product_data['description']
        product.category = product_data['category']
        product.in_stock = product_data.get('in_stock', True)

        db.session.commit()
        return product

    @staticmethod
    def delete_product(product_id):
        product = Product.query.get_or_404(product_id)
        db.session.delete(product)
        db.session.commit()
        return True

    @staticmethod
    def search_products(search_term):
        return Product.query.filter(
            (Product.name.ilike(f'%{search_term}%')) |
            (Product.category.ilike(f'%{search_term}%'))
        ).all()