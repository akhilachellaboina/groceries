from flask import Flask,jsonify
import os
app = Flask(___name___)

#grocery products
products = [
	{"id": 1,"name": "Rice", "price":60},
	{"id": 2,"name": "Milk", "price":30},
	{"id": 3,"name": "Sugar", "price":45},
	{"id": 4,"name": "Tomatoes", "price":40},
	{"id": 5,"name": "Potatoes", "price":35},
]

cart = []
orders = []

#home page
@app.route("/")
def home():
	return"""
	<h1>OMLINE GROCERY DELIVERY</h1>
	<h2>Welcome to grocery store</h2>
	<p>Python FLask Cloud Application</p>
	<a href="/products">View products</a><br><br>
	<a href="/cart">View Cart</a><br><br>
	<a href="/orders">Place Order</a>
	"""

#VIew products
@app.route("/products")
def view products():
	return jsonfy(products)

#add rice to cart
@app.route("/cart")
def add_cart():
	cart.append(products[0])
	return jsonify({
		"message": "Rice added to cart",
		"cart":cart
	})

#place order
@app.route("/orders")
def place_order():
	
	if not cart:

		return jsonify({"message": "cart is empty"})
	total  =sum(item["price"] for item in cart)
	order = {
		"order_id": len(orders) + 1,
		"total":total,
		"status":"Order Confirmed"
	}
	orders.append(order)
	cart.clear()

	return jsonify(order)

#run application
if___name___=="___main___":
	app.run(
		host='0.0.0",
		port=int(os.environ.get("PORT" , 5000))
	)

