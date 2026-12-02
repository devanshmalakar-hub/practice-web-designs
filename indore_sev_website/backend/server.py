#!/usr/bin/env python3
"""
Indore Sev - Backend Server
Marketing website for selling traditional Indore snacks
"""

from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import os
import json
from datetime import datetime
from email.mime.text import MIMEText
import smtplib

app = Flask(__name__, static_folder='../frontend', template_folder='../frontend')
CORS(app)

# Sample product data
PRODUCTS = {
    "traditional": {
        "id": "traditional",
        "name": "Traditional Sev",
        "description": "Classic golden sev made from premium gram flour, perfect with chai",
        "price": 120,
        "image": "/images/sev-traditional.png",
        "best_seller": True
    },
    "spicy": {
        "id": "spicy",
        "name": "Spicy Masala Sev",
        "description": "Fiery red chili and aromatic spices for an extra kick",
        "price": 150,
        "image": "/images/sev-spicy.png",
        "best_seller": False
    },
    "multigrain": {
        "id": "multigrain",
        "name": "Multigrain Sev",
        "description": "Protein-rich blend of millets and gram flour, guilt-free snacking",
        "price": 180,
        "image": "/images/sev-multigrain.png",
        "best_seller": False
    }
}

# Orders storage (in production, use database)
orders = []

@app.route('/')
def index():
    """Serve the main HTML page"""
    return render_template('index.html')

@app.route('/api/products', methods=['GET'])
def get_products():
    """Get all products"""
    return jsonify({
        'success': True,
        'products': PRODUCTS
    })

@app.route('/api/products/<product_id>', methods=['GET'])
def get_product(product_id):
    """Get specific product"""
    product = PRODUCTS.get(product_id)
    if product:
        return jsonify({
            'success': True,
            'product': product
        })
    return jsonify({
        'success': False,
        'message': 'Product not found'
    }), 404

@app.route('/api/orders', methods=['POST'])
def create_order():
    """Create a new order"""
    try:
        data = request.get_json()

        order = {
            'id': len(orders) + 1,
            'customer_name': data.get('name'),
            'customer_email': data.get('email'),
            'customer_phone': data.get('phone'),
            'customer_city': data.get('city'),
            'product': data.get('product'),
            'quantity': data.get('quantity'),
            'message': data.get('message', ''),
            'created_at': datetime.now().isoformat(),
            'status': 'pending'
        }

        orders.append(order)

        # In production, send email notification
        send_order_notification(order)

        return jsonify({
            'success': True,
            'message': 'Order placed successfully!',
            'order_id': order['id']
        })

    except Exception as e:
        return jsonify({
            'success': False,
            'message': str(e)
        }), 500

@app.route('/api/orders', methods=['GET'])
def get_orders():
    """Get all orders (admin only in production)"""
    return jsonify({
        'success': True,
        'orders': orders
    })

@app.route('/api/contact', methods=['POST'])
def contact():
    """Handle contact form submission"""
    try:
        data = request.get_json()

        message = f"""
        New Contact Request:

        Name: {data.get('name')}
        Email: {data.get('email')}
        Phone: {data.get('phone', 'N/A')}

        Message:
        {data.get('message')}
        """

        # In production, send email
        print(f"Contact message received: {message}")

        return jsonify({
            'success': True,
            'message': 'Message sent successfully!'
        })

    except Exception as e:
        return jsonify({
            'success': False,
            'message': str(e)
        }), 500

@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Get website statistics"""
    return jsonify({
        'success': True,
        'stats': {
            'years_in_business': 50,
            'happy_customers': 10000,
            'pure_ingredients': 100
        }
    })

def send_order_notification(order):
    """Send order notification (placeholder)"""
    # In production, implement email/SMS notifications
    print(f"Order notification for: {order['customer_name']}")
    print(f"Product: {order['product']}, Quantity: {order['quantity']}g")

# Error handlers
@app.errorhandler(404)
def not_found(error):
    return jsonify({
        'success': False,
        'message': 'Page not found'
    }), 404

@app.errorhandler(500)
def server_error(error):
    return jsonify({
        'success': False,
        'message': 'Internal server error'
    }), 500

if __name__ == '__main__':
    print("Starting Indore Sev Marketing Website Backend...")
    print("Server running at http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)