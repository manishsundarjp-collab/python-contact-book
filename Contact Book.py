import json

# Load existing contacts
try:
    with open("contacts.json", "r") as file:
        contacts = json.load(file)
except FileNotFoundError:
    contacts = {}

print("--------Contacts----------")

while True:
    print("\n1. Add a contact")
    print("2. View all contacts")
    print("3. Search for a contact")
    print("4. Update a contact")
    print("5. Delete a contact")
    print("6. Exit")

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Please enter a valid number!")
        continue

    if choice == 1:
        name = input("Enter the name of the contact: ")

        if name in contacts:
            print("Contact already exists!")
            continue

        phone = input("Enter the phone number of the contact: ")
        email = input("Enter the email of the contact: ")

        contacts[name] = {"phone": phone, "email": email}

        with open("contacts.json", "w") as file:
            json.dump(contacts, file, indent=5)

        print("Contact added successfully!")

    elif choice == 2:
        if not contacts:
            print("No contacts found!")
        else:
            for name, info in contacts.items():
                print(f"Name: {name}, Phone: {info['phone']}, Email: {info['email']}")

    elif choice == 3:
        search = input("Enter a name to search: ")

        if search in contacts:
            info = contacts[search]
            print(f"Name: {search}, Phone: {info['phone']}, Email: {info['email']}")
        else:
            print("Details not found")

    elif choice == 4:
        update = input("Enter a name to update: ")

        if update in contacts:
            phone = input("Enter the new phone number: ")
            email = input("Enter the new email: ")

            contacts[update] = {"phone": phone, "email": email}

            with open("contacts.json", "w") as file:
                json.dump(contacts, file, indent=5)

            print("Contact updated successfully!")
        else:
            print("Details not found")

    elif choice == 5:
        delete = input("Enter a name to delete: ")

        if delete in contacts:
            del contacts[delete]

            with open("contacts.json", "w") as file:
                json.dump(contacts, file, indent=5)

            print("Contact deleted successfully!")
        else:
            print("Details not found")

    elif choice == 6:
        print("Exiting the program...")
        break

    else:
        print("Invalid choice! Please choose between 1 and 6.")