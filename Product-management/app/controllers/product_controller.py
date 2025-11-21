from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.services.product_service import ProductService

product_bp = Blueprint('product', __name__)


@product_bp.route('/')
def index():
    products = ProductService.get_all_products()
    return render_template('index.html', products=products)


@product_bp.route('/create', methods=['GET', 'POST'])
def create_product():
    if request.method == 'POST':
        product_data = {
            'name': request.form['name'],
            'price': request.form['price'],
            'description': request.form.get('description', ''),
            'category': request.form['category'],
            'in_stock': 'in_stock' in request.form
        }

        ProductService.create_product(product_data)
        flash('Product created successfully!', 'success')
        return redirect(url_for('product.index'))

    return render_template('create_product.html')


@product_bp.route('/edit/<int:product_id>', methods=['GET', 'POST'])
def edit_product(product_id):
    product = ProductService.get_product_by_id(product_id)

    if request.method == 'POST':
        product_data = {
            'name': request.form['name'],
            'price': request.form['price'],
            'description': request.form.get('description', ''),
            'category': request.form['category'],
            'in_stock': 'in_stock' in request.form
        }

        ProductService.update_product(product_id, product_data)
        flash('Product updated successfully!', 'success')
        return redirect(url_for('product.index'))

    return render_template('edit_product.html', product=product)


@product_bp.route('/delete/<int:product_id>')
def delete_product(product_id):
    ProductService.delete_product(product_id)
    flash('Product deleted successfully!', 'success')
    return redirect(url_for('product.index'))