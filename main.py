import utils.session
import re
#re اختصار لـ Regular Expressions.
customers = {}


# If email contains a value (not empty), the condition is True.
# If email is empty, the condition is False.


def normalize_customer_id(customer_id):
    customer_id = customer_id.strip().upper()

    if not customer_id:
        raise ValueError("Customer ID cannot be empty!")

    if not re.fullmatch(r"[A-Z0-9_-]+", customer_id):
        raise ValueError("Invalid Customer ID!")

    return customer_id

#3shan mmkn el sha5s y7oot 7rof w ashy2a tanya fe el esm zay - ' . w spaces
def is_valid_name(name):
    return (
        bool(name)
        and all(
            char.isalpha() or char.isspace() or char in "-'."
            for char in name
        )
        and any(char.isalpha() for char in name)
    )

def is_valid_phone(phone):
    if phone.startswith("+"):
        digits = phone[1:]
    else:
        digits = phone

    return (
        digits.isascii()
        and digits.isdigit()
        and len(digits) >= 7
    )



def is_valid_email(email):

    if not email:
        return False

    # Exactly one @
    if email.count("@") != 1:
        return False

    local, domain = email.split("@")

    # Local part validation
    if not local or len(local) > 64:
        return False

    if local.startswith(".") or local.endswith("."):
        return False

    if ".." in local:
        return False

    local_pattern = r"[A-Za-z0-9.!#$%&'*+/=?^_`{|}~-]+"

    if not re.fullmatch(local_pattern, local):
        return False

    # Domain must contain exactly one dot
    if domain.count(".") != 1:
        return False

    domain_name, extension = domain.split(".")

    # Domain name validation
    if not domain_name or len(domain_name) > 63:
        return False

    if not re.fullmatch(
        r"[A-Za-z](?:[A-Za-z0-9-]*[A-Za-z0-9])?",
        domain_name
    ):
        return False

    # Extension validation
    if not re.fullmatch(r"[A-Za-z]{2,}", extension):
        return False

    return True


def email_exists(email, exclude_id=None):
    for customer_id, details in customers.items():
        if customer_id == exclude_id:
            continue

        if details["email"].lower() == email.lower():
            return True

    return False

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
    if not is_valid_name(name):
        print("Invalid name! Name must contain letters only.")
        return

    phone = input("Enter phone number: ").strip()

    if not is_valid_phone(phone):
        print("Invalid phone number!")
        return

    email = input("Enter email: ").strip().lower()

    if not is_valid_email(email):
        print("Invalid email address!")
        return

    if email_exists(email):
        print("Email already exists!")
        return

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
    if name and not is_valid_name(name):
        print("Invalid name!")
        return

    if phone and not is_valid_phone(phone):
        print("Invalid phone number!")
        return

    if email:
        email = email.lower()

        if not is_valid_email(email):
            print("Invalid email address!")
            return

        if email_exists(email, exclude_id=customer_id):
            print("Email already exists!")
            return
        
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
