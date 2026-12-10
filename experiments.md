# Technical Experiments & Findings

## Project: Customer Registry CLI

### 1. Data Storage Using a Dictionary

**Objective:**  
Understand how customer records are stored and accessed using a Python dictionary.

**Experiment:**  
Store customer information using a unique customer ID as the dictionary key.

```python
customers = {}

customers["C001"] = {
    "name": "Ahmed",
    "email": "ahmed@example.com",
    "phone": "01012345678"
}

print(customers)
print(customers["C001"])
```

**Observation:**  
The dictionary stores each customer under a unique key. Using the customer ID allows us to access the corresponding customer record.

**Finding:**  
A dictionary is useful for this project because it allows us to organize customer records using unique IDs and retrieve them by key.

---

### 2. Preventing Duplicate Customer IDs

**Objective:**  
Understand how to check whether a customer ID already exists before adding a new record.

**Experiment:**

```python
customers = {"C001": {"name": "Ahmed"}}

customer_id = "C001"

if customer_id in customers:
    print("Customer ID already exists!")
else:
    print("Customer can be added.")
```

**Observation:**  
The condition checks whether the customer ID is already a key in the dictionary.

**Finding:**  
Checking for an existing ID before insertion helps prevent duplicate customer records.

---

### 3. Searching for a Customer

**Objective:**  
Understand how dictionary lookup can be used to search for a customer.

**Experiment:**

```python
customers = {
    "C001": {"name": "Ahmed"},
    "C002": {"name": "Mariam"}
}

customer_id = "C002"

if customer_id in customers:
    print(customers[customer_id])
else:
    print("Customer not found.")
```

**Observation:**  
When the ID exists, the corresponding customer information is retrieved. Otherwise, the program displays a not-found message.

**Finding:**  
Dictionary membership checking makes customer searches straightforward.

---

### 4. Updating Customer Information

**Objective:**  
Understand how mutable dictionaries allow customer information to be modified.

**Experiment:**

```python
customer = {
    "name": "Ahmed",
    "email": "ahmed@example.com"
}

customer["name"] = "Ahmed Ali"

print(customer)
```

**Observation:**  
The name changes while the other customer information remains unchanged.

**Finding:**  
Dictionaries are mutable, so we can update individual fields without replacing the entire customer record.

---

### 5. Deleting a Customer

**Objective:**  
Understand how dictionary deletion works.

**Experiment:**

```python
customers = {
    "C001": {"name": "Ahmed"},
    "C002": {"name": "Mariam"}
}

del customers["C001"]

print(customers)
```

**Observation:**  
The customer associated with `C001` is removed from the dictionary.

**Finding:**  
The `del` statement removes a dictionary entry using its key. The remaining customer records are not affected.

---

### 6. Using a Loop for the CLI Menu

**Objective:**  
Understand how a loop keeps the application running until the user chooses to exit.

**Experiment:**

```python
while True:
    choice = input("Enter your choice: ")

    if choice == "6":
        print("Goodbye!")
        break

    print("The program is still running.")
```

**Observation:**  
The loop continues accepting input until the exit condition is met. The `break` statement terminates the loop.

**Finding:**  
A `while` loop is suitable for interactive CLI applications because it allows users to perform multiple operations without restarting the program.

---

## Overall Findings

Through these experiments, I explored how Python dictionaries, conditions, loops, and mutable objects support the implementation of a Customer Registry CLI.

I also understood how basic data operations such as adding, searching, updating, and deleting records can be implemented using Python's built-in features without requiring an external database.
