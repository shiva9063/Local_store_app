# 🥬 Local Store – Online Grocery Shopping Website

## 📌 Project Overview

Local Store is an online grocery shopping web application developed using Python Flask and MySQL. It allows customers to browse grocery products, search for items, add products to their shopping cart, manage their wishlist and purchase products online.

The main objective is to provide a simple and convenient online shopping experience for customers to order fresh fruits, vegetables, dairy products and daily groceries.

## 🚀 Features

### 👤 User Management
- User registration and login.
- Secure password handling.
- Session-based authentication.
- User account management.

### 🛒 Product Management
- Display grocery products.
- Browse products by category.
- Search products.
- View product details.
- Display product prices and units.

### ❤️ Wishlist
- Add products to wishlist.
- View saved products.
- Remove products from wishlist.

### 🛍️ Shopping Cart
- Add products to cart.
- Update product quantities.
- Remove products from cart.
- Clear shopping cart.
- Calculate total price.

### 💳 Online Payments
- Cashfree Payment Gateway integration.
- Online payment through supported payment methods.
- Payment status verification.
- Order confirmation.
- Payment failure handling.

*Payment features require Cashfree account approval and successful integration.*

### 📦 Order Management
- Checkout and order placement.
- Store customer order details.
- Track payment status.
- Maintain order records.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web framework |
| MySQL | Database |
| HTML5 | Web page structure |
| CSS3 | Styling and responsive design |
| JavaScript | Frontend interactions |
| Jinja2 | Dynamic HTML templates |
| Cashfree | Online payment gateway |
| Git & GitHub | Version control |

## 📂 Project Structure

```text
Local-Store-App/
│
├── app.py
├── config.py
├── requirements.txt
│
├── database/
│   ├── __init__.py
│   ├── cart.py
│   ├── wishlist.py
│   ├── orders.py
│   └── payments.py
│
├── templates/
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── account.html
│   ├── my_cart.html
│   ├── my_wishlist.html
│   ├── buy_now.html
│   ├── checkout.html
│   └── payment_success.html
│
├── static/
│   ├── css/
│   │   ├── index.css
│   │   ├── login.css
│   │   └── wishlist.css
│   │
│   └── images/
│       └── products/
│
├── .env
├── .gitignore
└── README.md
```

*The structure above is a suggested overview; adjust filenames to match your actual repository.*

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/shiva9063/Local_store_app.git
```

### 2. Navigate to the Project Folder

```bash
cd Local_store_app
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment.

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure MySQL Database

Create a MySQL database:

```sql
CREATE DATABASE local_store_db;
```

Configure the database connection using your environment variables.

### 6. Configure Environment Variables

Create a `.env` file in the project root directory.

```env
SECRET_KEY=your_secret_key

DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=local_store_db
DB_PORT=3306

CASHFREE_CLIENT_ID=your_client_id
CASHFREE_CLIENT_SECRET=your_client_secret
CASHFREE_ENV=sandbox
BASE_URL=http://127.0.0.1:5000
```

For production payments, use your approved Cashfree production credentials and production environment configuration. Never upload `.env` to GitHub.

### 7. Run the Application

```bash
python app.py
```

Open your browser:

```text
http://127.0.0.1:5000
```

## 💳 Cashfree Payment Integration

The application is designed to support Cashfree Payment Gateway integration.

Payment workflow:

1. Customer adds products to the shopping cart.
2. Customer proceeds to checkout.
3. Flask calculates the order amount using database prices.
4. Backend creates a payment order through Cashfree.
5. Customer completes payment using the hosted checkout.
6. Backend verifies payment status.
7. Order and payment information are stored in MySQL.
8. Customer receives order confirmation.

Official documentation:

https://www.cashfree.com/docs/

## 🔐 Security

- Store sensitive credentials in environment variables.
- Never expose API secrets in frontend JavaScript.
- Verify payment signatures on the backend.
- Validate user sessions.
- Use parameterized SQL queries.
- Verify payment status before marking orders as paid.
- Protect customer information.

## 🌐 Deployment

The application can be deployed using a cloud hosting platform that supports Python Flask applications.

Deployment configuration requires:
- Python environment.
- MySQL-compatible database.
- Environment variables.
- Production WSGI server.
- HTTPS-enabled domain.
- Payment gateway production credentials and webhook configuration.

## 🔮 Future Enhancements

- Admin dashboard.
- Product inventory management.
- Order tracking.
- Email and SMS notifications.
- Discount coupons.
- Product ratings and reviews.
- Improved payment and refund management.
- Sales analytics dashboard.

## 👨‍💻 Developer

**Shiva Kumar Neerati**

- GitHub: https://github.com/shiva9063
- LinkedIn: https://linkedin.com/shivakumar17

## 📄 License

This project is developed for educational and portfolio purposes.

---

⭐ If you find this project useful, consider giving the repository a star!
