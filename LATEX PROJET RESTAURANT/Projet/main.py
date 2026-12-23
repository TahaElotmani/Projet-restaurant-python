from management import add_order, delete_order, update_order_status
from display import search_order, display_largest_order, display_orders, display_top_dish
from data import save_orders

def display_menu():
    print("===== RESTAURANT MANAGEMENT SYSTEM =====")
    print("1. Add order")
    print("2. Delete order")
    print("3. Search order")
    print("4. Display largest order")
    print("5. Display all orders")
    print("6. Update order status")
    print("7. Display top dish")
    print("0. Exit")

def main():
    while True:
        display_menu()

        choice = input("Enter your choice: ")

        match choice:
            case "1":
                order_id = int(input("Enter order ID: "))
                customer_name = input("Enter customer name: ")
                dish = input("Enter dish: ")
                quantity = int(input("Enter quantity: "))
                unit_price = float(input("Enter unit price: "))
                status = input("Enter status: ")

                order = {
                    "order_id": order_id,
                    "customer_name": customer_name,
                    "dish": dish,
                    "quantity": quantity,
                    "unit_price": unit_price,
                    "status": status
                }

                add_order(order)

            case "2":
                order_id = int(input("Enter order ID: "))
                delete_order(order_id)

            case "3":
                order_id = int(input("Enter order ID: "))
                search_order(order_id)

            case "4":
                display_largest_order()

            case "5":
                display_orders()

            case "6":
                order_id = int(input("Enter order ID: "))
                status = input("Enter new status: ")
                update_order_status(order_id, status)

            case "7":
                display_top_dish()

            case "0":
                save_orders()
                print("Goodbye!")
                break

            case _:
                print("Invalid choice")

if __name__ == "__main__":
    main()