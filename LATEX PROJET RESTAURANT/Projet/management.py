
from data import orders

def add_order(order):
    for o in orders:
        if o["order_id"] == order["order_id"]:
            print("Order already exists")
            return

    if type(order["quantity"]) != int or order["quantity"] <= 0:
        print("Invalid quantity")
        return

    orders.append(order)
    print("Order added successfully")

def delete_order(order_id):
    for order in orders:
        if order["order_id"] == order_id:
            orders.remove(order)
            print("Order deleted successfully")
            return

    print("Order not found")

def update_order_status(order_id, status):
    for order in orders:
        if order["order_id"] == order_id:
            if status == "en préparation" or status == "prête" or status == "servie":
                order["status"] = status
                print("Status updated successfully")
                return
            else:
                print("Invalid status")
                return

    print("Order not found")