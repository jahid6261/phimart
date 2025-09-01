# 🛒 Phimart - E-commerce API

Phimart is a **Django Rest Framework (DRF)** based e-commerce backend project.  
It provides API endpoints for managing **products, categories, orders, and carts**, with **JWT authentication** for secure access.  
The project also includes interactive API documentation using **Swagger (drf_yasg)**.

---

## 🚀 Features

- 🔑 **User Authentication & Authorization**
  - JWT authentication using [Djoser](https://djoser.readthedocs.io/en/latest/)
- 📦 **Products & Categories**
  - CRUD operations for products and categories
- 🛍 **Carts & Orders**
  - Add to cart, remove from cart, checkout, and order management
- 📖 **API Documentation**
  - Swagger UI (`/swagger/`)
  

---

## 🏗 Tech Stack

- **Backend Framework**: Django, Django Rest Framework  
- **Authentication**: JWT (Djoser + SimpleJWT)  
- **Documentation**: drf_yasg (Swagger & Redoc)  
- **Database**: SQLite (default, can be switched to PostgreSQL/MySQL)  

---

## ⚙️ Installation & Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/phimart.git
   cd phimart
Create and activate virtual environment

bash
Copy code
python -m venv venv
source venv/bin/activate   # On Linux/Mac
venv\Scripts\activate      # On Windows
Install dependencies

bash
Copy code
pip install -r requirements.txt
Apply migrations

bash
Copy code
python manage.py migrate
Create superuser

bash
Copy code
python manage.py createsuperuser
Run development server

bash
Copy code
python manage.py runserver


🔑 Authentication Flow
Register using Djoser (/auth/users/)

Login to get JWT token (/auth/jwt/create/)

Use token in headers for protected routes:

makefile
Copy code
Authorization: Bearer <your_token>
🧑‍💻 Development Notes
You can switch to PostgreSQL/MySQL by updating DATABASES in settings.py.

Media & static files can be served using Cloudinary, AWS S3, or local storage.

📜 License
This project is open-source and available under the MIT License.

👨‍💻 Author
Your Name

