
orders = []

file = open("Restaurant.txt", "r")

content = file.read()

file.close()

lines = content.split("\n")

for line in lines:
    if line != "":
        informations = line.split(",")

        order = {
            "order_id": int(informations[0]),
            "customer_name": informations[1],
            "dish": informations[2],
            "quantity": int(informations[3]),
            "unit_price": float(informations[4]),
            "status": informations[5]
        }

        orders.append(order)


def save_orders():
    file = open("Restaurant.txt", "w")

    for order in orders:
        file.write(
            str(order["order_id"]) + "," +
            order["customer_name"] + "," +
            order["dish"] + "," +
            str(order["quantity"]) + "," +
            str(order["unit_price"]) + "," +
            order["status"] + "\n"
        )

    file.close()
