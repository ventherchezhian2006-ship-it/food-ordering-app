# QuickBite - Python Food Ordering Web App

A beginner-friendly food ordering demo built with Python Flask. It stores placed orders in a local JSON file; no MongoDB, Firebase, or internet database is needed.

## Features
- Browse a sample food menu
- Add items to cart
- Change quantities or remove items from cart (set quantity to 0)
- Enter delivery details and place an order
- View saved order history
- Orders are stored in `data/orders.json`

## Requirements
- Python 3.9 or newer
- pip

## Run on Windows
1. Extract `food_ordering_app.zip`.
2. Open the extracted `food_ordering_app` folder in VS Code.
3. Open Terminal in that folder.
4. Create a virtual environment (recommended):

   ```powershell
   py -m venv venv
   .\venv\Scripts\activate
   ```

5. Install Flask:

   ```powershell
   py -m pip install -r requirements.txt
   ```

6. Start the application:

   ```powershell
   py app.py
   ```

7. Open this address in your browser:

   `http://127.0.0.1:5000`

## Local storage
The application creates a `data` folder and saves orders in `data/orders.json` after the first order is placed. Keep this file to retain your order history. The shopping cart is stored in the browser session cookie.

## Notes
- This is a learning/demo project. It does not process real payments or connect to a delivery service.
- Before deploying publicly, replace `app.secret_key` with a secure random value, turn off Flask debug mode, add proper validation and security protections, and use a production server.
