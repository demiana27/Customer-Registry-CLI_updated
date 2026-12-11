

customers = {}

def normalize_customer_id(customer_id):
    customer_id = customer_id.strip().upper()

    if not customer_id:
        raise ValueError("Customer ID cannot be empty!")

    return customer_id

def add_customer():
    customer_id = input("Enter customer ID: ")

    try:
        customer_id = normalize_customer_id(customer_id)
    except ValueError as error:
        print(error)
        return
    
    if customer_id in customers:
        print("Customer ID already exists!")
        return

    name = input("Enter customer name: ").strip()
    if not name:
        print("Name cannot be empty!")
        return

    phone = input("Enter phone number: ").strip()
    email = input("Enter email: ").strip()

    customers[customer_id] = {
        "name": name,
        "phone": phone,
        "email": email
    }

    print("Customer added successfully!")


def view_customers():
    if not customers:
        print("No customers registered yet.")
        return

    print("\n===== Customer List =====")

    for customer_id, details in customers.items():
        print(f"\nID: {customer_id}")
        print(f"Name: {details['name']}")
        print(f"Phone: {details['phone']}")
        print(f"Email: {details['email']}")


def search_customer():
    customer_id = input("Enter customer ID to search: ")
    try:
        customer_id= normalize_customer_id(customer_id)
    except ValueError as error:
        print(error)
        return
    
    if customer_id in customers:
        details = customers[customer_id]

        print("\nCustomer Found!")
        print(f"Name: {details['name']}")
        print(f"Phone: {details['phone']}")
        print(f"Email: {details['email']}")
    else:
        print("Customer not found.")


def update_customer():
    customer_id = input("Enter customer ID to update: ")
    try:
        customer_id = normalize_customer_id(customer_id)
    except ValueError as error:
        print(error)
        return

    if customer_id not in customers:
        print("Customer not found.")
        return

    details = customers[customer_id]

    print("Leave a field empty to keep its current value.")

    name = input(f"Enter new name ({details['name']}): ").strip()
    phone = input(f"Enter new phone ({details['phone']}): ").strip()
    email = input(f"Enter new email ({details['email']}): ").strip()

    if name:
        details["name"] = name

    if phone:
        details["phone"] = phone

    if email:
        details["email"] = email

    print("Customer updated successfully!")


def delete_customer():
    customer_id = input("Enter customer ID to delete: ")
    try:
        customer_id = normalize_customer_id(customer_id)
    except ValueError as error:
        print(error)
        return
    
    if customer_id not in customers:
        print("Customer not found.")
        return

    del customers[customer_id]
    print("Customer deleted successfully!")


def main():
    while True:
        print("\n===== Customer Registry CLI =====")
        print("1. Add Customer")
        print("2. View Customers")
        print("3. Search Customer")
        print("4. Update Customer")
        print("5. Delete Customer")
        print("6. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_customer()

        elif choice == "2":
            view_customers()

        elif choice == "3":
            search_customer()

        elif choice == "4":
            update_customer()

        elif choice == "5":
            delete_customer()

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
