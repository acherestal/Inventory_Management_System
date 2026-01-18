import requests

BASE_URL = "http://127.0.0.1:5000"


def view_inventory():
    response = requests.get(f"{BASE_URL}/inventory")
    response.raise_for_status()
    print(response.json())


def add_item():
    name = input("Item name: ").strip()
    price = float(input("Price: ").strip())
    stock = int(input("Stock: ").strip())

    res = requests.post(
        f"{BASE_URL}/inventory",
        json={"name": name, "price": price, "stock": stock},
        timeout=15,
    )
    res.raise_for_status()
    print("Added:", res.json())


def menu():
    while True:
        print("\n1. View Inventory")
        print("2. Add Item")
        print("3. Exit")

        choice = input("> ").strip()

        if choice == "1":
            view_inventory()
        elif choice == "2":
            add_item()
        elif choice == "3":
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    menu()
