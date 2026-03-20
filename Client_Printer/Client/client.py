import sys
import requests

url = "http://127.0.0.1:8000"

def order(args):
    print("Create Order")

    customer_name = args[1]
    items = []
    for i in range(2, len(args), 3):
        print_type = args[i]
        pages = int(args[i + 1])
        quantity = int(args[i + 2])
        items.append({
            "print_type": print_type,
            "pages": pages,
            "quantity": quantity
        })
    
    data = {
        "client_name": customer_name,
        "items": items
    }

    response = requests.post(f"{url}/orders", json=data)

    if response.status_code == 201:
        print("Order Completed! Total Cost: ", response.json()['total_cost'])
    
    else:
        print("Failed to create order.")

def search(args):
    print("Searching for orders...")

    order_id = args[1]

    response = requests.get(f"{url}/orders/{order_id}")

    if response.status_code == 200:
        order = response.json()
        print(f"Order ID: {order['order_id']} | Name: {order['client_name']}")

        for item in order['items']:
                print(f"  Type: {item['print_type']} | Pages: {item['pages']} | Quantity: {item['quantity']}")

        print(f"  Total Cost: {order['total_cost']} | Status: {order['status']}")
    
    else:
        print("Order not found.")

def view():
    print("List of all orders")

    response = requests.get(f"{url}/orders")

    if response.status_code == 200:
        orders = response.json()
        for idx, order in enumerate(orders):
            print(f"Order ID: {order['order_id']} | Name: {order['client_name']}")

            for item in order['items']:
                print(f"  Type: {item['print_type']} | Pages: {item['pages']} | Quantity: {item['quantity']}")

            print(f"  Total Cost: {order['total_cost']} | Status: {order['status']}")

    else:
        print("Failed to retrieve orders.")

def complete_order(args):
    print("Completing Order")

    order_id = args[1]

    response = requests.put(
        f"{url}/orders/{order_id}",
        params={"status_update": "Done"}
    )

    if response.status_code == 200:
        print("Order Completed")
    else:
        print("Failed to complete order.")

def stats():
    print("Printing Statistics")

    response = requests.get(f"{url}/stats")

    if response.status_code == 200:
        stats = response.json()
        print(f"Total Orders: {stats['total_orders']}")
        print(f"Total Revenue: {stats['total_revenue']}")
        print("Orders by Status:")
        for status, count in stats['status_breakdown'].items():
            print(f"{status}: {count}")

    else:
        print("Failed to retrieve statistics.")


def main():
    cmnd = sys.argv[1]

    if cmnd == "order":
        order(sys.argv[1:])

    elif cmnd == "search":
        search(sys.argv[1:])

    elif cmnd == "view":
        view()

    elif cmnd == "complete_order":
        complete_order(sys.argv[1:])

    elif cmnd == "stats":
        stats()

if __name__ == "__main__":
    main()