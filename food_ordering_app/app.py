from flask import Flask, render_template, request, redirect, url_for, session, flash
from pathlib import Path
import json
from datetime import datetime

app = Flask(__name__)
app.secret_key = "change-this-secret-key"
DATA_DIR = Path(__file__).parent / "data"
ORDERS_FILE = DATA_DIR / "orders.json"
DATA_DIR.mkdir(exist_ok=True)

MENU = [
    {"id": 1, "name": "Veg Burger", "description": "Fresh vegetable patty with lettuce and sauce", "price": 90, "category": "Fast Food", "emoji": "🍔"},
    {"id": 2, "name": "Margherita Pizza", "description": "Classic cheese and tomato pizza", "price": 180, "category": "Pizza", "emoji": "🍕"},
    {"id": 3, "name": "Masala Dosa", "description": "Crispy dosa with potato masala", "price": 80, "category": "South Indian", "emoji": "🥞"},
    {"id": 4, "name": "Veg Fried Rice", "description": "Rice tossed with vegetables and spices", "price": 120, "category": "Rice", "emoji": "🍚"},
    {"id": 5, "name": "Paneer Roll", "description": "Spiced paneer wrapped in a soft roti", "price": 110, "category": "Fast Food", "emoji": "🌯"},
    {"id": 6, "name": "Fresh Lime Juice", "description": "Refreshing sweet and lime drink", "price": 40, "category": "Drinks", "emoji": "🍹"},
    {"id": 7, "name": "Chocolate Brownie", "description": "Warm chocolate brownie", "price": 70, "category": "Dessert", "emoji": "🍫"},
    {"id": 8, "name": "Idli (3 pieces)", "description": "Soft idlis served with chutney", "price": 50, "category": "South Indian", "emoji": "🥘"},
]

def read_orders():
    if not ORDERS_FILE.exists():
        return []
    try:
        return json.loads(ORDERS_FILE.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return []

def save_orders(orders):
    ORDERS_FILE.write_text(json.dumps(orders, indent=2), encoding="utf-8")

def cart_items():
    cart = session.get("cart", {})
    result = []
    for item_id, quantity in cart.items():
        item = next((m for m in MENU if m["id"] == int(item_id)), None)
        if item and int(quantity) > 0:
            result.append({**item, "quantity": int(quantity), "subtotal": item["price"] * int(quantity)})
    return result

@app.route("/")
def index():
    return render_template("index.html", menu=MENU, cart_count=sum(session.get("cart", {}).values()))

@app.post("/add/<int:item_id>")
def add_to_cart(item_id):
    if not any(item["id"] == item_id for item in MENU):
        flash("That menu item was not found.")
        return redirect(url_for("index"))
    cart = session.get("cart", {})
    key = str(item_id)
    cart[key] = int(cart.get(key, 0)) + 1
    session["cart"] = cart
    flash("Item added to your cart.")
    return redirect(url_for("index"))

@app.route("/cart")
def cart():
    items = cart_items()
    total = sum(item["subtotal"] for item in items)
    return render_template("cart.html", items=items, total=total)

@app.post("/update-cart")
def update_cart():
    cart = session.get("cart", {})
    for key in list(cart.keys()):
        try:
            quantity = int(request.form.get(f"quantity_{key}", 0))
        except ValueError:
            quantity = 0
        if quantity <= 0:
            cart.pop(key, None)
        else:
            cart[key] = min(quantity, 20)
    session["cart"] = cart
    return redirect(url_for("cart"))

@app.route("/checkout", methods=["GET", "POST"])
def checkout():
    items = cart_items()
    if not items:
        flash("Your cart is empty. Add an item before checkout.")
        return redirect(url_for("index"))
    total = sum(item["subtotal"] for item in items)
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        phone = request.form.get("phone", "").strip()
        address = request.form.get("address", "").strip()
        if not name or not phone or not address:
            flash("Please fill in your name, phone number and delivery address.")
            return render_template("checkout.html", items=items, total=total)
        orders = read_orders()
        order_id = max([o.get("id", 0) for o in orders], default=0) + 1
        order = {
            "id": order_id,
            "customer": name,
            "phone": phone,
            "address": address,
            "items": items,
            "total": total,
            "status": "Received",
            "created_at": datetime.now().strftime("%d-%m-%Y %I:%M %p")
        }
        orders.append(order)
        save_orders(orders)
        session["cart"] = {}
        return render_template("success.html", order=order)
    return render_template("checkout.html", items=items, total=total)

@app.route("/orders")
def orders():
    return render_template("orders.html", orders=list(reversed(read_orders())))

if __name__ == "__main__":
    app.run(debug=True)
