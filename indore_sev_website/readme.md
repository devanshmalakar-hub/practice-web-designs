# Indore Sev - Marketing Website

## Overview
A modern marketing and e-commerce website for selling authentic Indore Sev (savory snack).

## Project Structure
```
indore_sev_website/
├── frontend/
│   ├── index.html          # Main HTML template
│   ├── css/
│   │   └── style.css       # All styles with animations
│   ├── js/
│   │   └── main.js         # JavaScript with animations and functionality
│   └── images/               # Product images (add your images here)
└── backend/
    └── server.py           # Flask backend API
```

## Features

### Frontend
- **Modern Design**: Attractive hero section with animations
- **Responsive Layout**: Mobile-friendly across all devices
- **Smooth Animations**:
  - Fade-in effects on scroll
  - Button hover effects
  - Floating animations for product images
  - Type-writer effect on hero title
- **Product Showcase**: 3 product cards with different varieties
- **Order System**: Complete order form with validation
- **Contact Form**: Direct message system
- **Testimonials**: Customer reviews with star ratings
- **Navigation**: Sticky navbar with smooth scrolling

### Backend
- **RESTful API**:
  - `/api/products` - Get all products
  - `/api/products/<id>` - Get specific product
  - `/api/orders` - Place new order
  - `/api/contact` - Submit contact form
  - `/api/stats` - Get business statistics
- **Flask Server**: Python-based backend for quick deployment
- **Order Management**: Track orders with status

## Installation

### Backend Setup
```bash
# Navigate to project
cd indore_sev_website

# Create virtual environment (optional)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Start server
python backend/server.py
```

### Frontend Usage
Simply open `frontend/index.html` in a browser, or serve via Flask:
- Visit `http://localhost:5000`

## Technologies Used

### Frontend
- HTML5, CSS3, JavaScript (ES6+)
- Font Awesome Icons
- Google Fonts (Poppins)
- CSS Variables for theming
- Grid & Flexbox for responsive layout

### Backend
- Python 3.x
- Flask Framework
- Flask-CORS for cross-origin requests
- RESTful API architecture

## Customization

### Colors
Edit `frontend/css/style.css`:
- `--primary-color`: Main CTA color (#FF6B35)
- `--secondary-color`: Accent color (#F7931E)
- `--dark-color`: Text color (#2D2D2D)
- `--accent-color`: Highlight color (#FFD166)

### Products
Edit `backend/server.py`:
- Add/remove products in the `PRODUCTS` dictionary
- Update prices, descriptions, and images

### Images
Add your product images to `frontend/images/`:
- `hero-bowl.png` - Hero section image
- `about-traditional.jpg` - About section image
- `sev-traditional.png` - Traditional Sev product image
- `sev-spicy.png` - Spicy sev product image
- `sev-multigrain.png` - Multigrain sev product image

## Deployment

### Local Development
```bash
python backend/server.py
```

### Production (Heroku, Render, etc.)
```bash
# Set production environment
export FLASK_ENV=production

# Run with production server
gunicorn backend.server:app
```

## Next Steps

1. Add your own product images
2. Configure email notifications
3. Connect to a database (PostgreSQL, MySQL)
4. Add payment gateway integration
5. Deploy to cloud platform

## License
MIT License - Feel free to customize and use for your business.