
from data import orders

def search_order(order_id):
    for order in orders:
        if order["order_id"] == order_id:
            print("Order ID:", order["order_id"])
            print("Customer:", order["customer_name"])
            print("Dish:", order["dish"])
            print("Quantity:", order["quantity"])
            print("Unit Price:", order["unit_price"])
            print("Status:", order["status"])
            return

    print("Order not found")

def display_largest_order():
    if len(orders) == 0:
        print("No orders available")
        return

    largest_order = orders[0]

    for order in orders:
        total = order["quantity"] * order["unit_price"]
        largest_total = largest_order["quantity"] * largest_order["unit_price"]

        if total > largest_total:
            largest_order = order

    print("Customer:", largest_order["customer_name"])
    print("Dish:", largest_order["dish"])
    print("Total:", largest_order["quantity"] * largest_order["unit_price"])

def display_orders():
    if len(orders) == 0:
        print("No orders available")
        return

    for order in orders:
        print("----------------------")
        print("Order ID:", order["order_id"])
        print("Customer:", order["customer_name"])
        print("Dish:", order["dish"])
        print("Quantity:", order["quantity"])
        print("Unit Price:", order["unit_price"])
        print("Status:", order["status"])

def display_top_dish():
    if len(orders) == 0:
        print("No orders available")
        return

    dishes = {}

    for order in orders:
        dish = order["dish"]

        if dish in dishes:
            dishes[dish] += order["quantity"]
        else:
            dishes[dish] = order["quantity"]

    max_quantity = 0

    for quantity in dishes.values():
        if quantity > max_quantity:
            max_quantity = quantity

    for dish in dishes:
        if dishes[dish] == max_quantity:
            print(dish, ":", max_quantity)