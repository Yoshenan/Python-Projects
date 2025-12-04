contact = {}

def display():
    print("\n--- Contact List ---")
    if not contact:
        print("No contacts saved yet.")
    else:
        for name, number in contact.items():
            print(f"Name: {name} | Number: {number}")
    print("---------------------\n")

def search_contact(name):
    if name in contact:
        print(f"{name}'s number is {contact[name]}")
    else:
        print(f"{name} not found in contacts.")

while True:
    print("Contact Management System")
    print("1. Add Contact")
    print("2. View All Contacts")
    print("3. Delete Contact")
    print("4. Search Contact")
    print("5. Exit")

    option = input("Enter option number: ").strip()

    if option == "1":
        name = input("Enter Name: ").strip()
        number = input("Enter Number: ").strip()
        contact[name] = number
        print(f"✅ {name} added successfully!\n")

    elif option == "2":
        display()

    elif option == "3":
        name = input("Enter Name to Delete: ").strip()
        if name in contact:
            del contact[name]
            print(f"🗑️ {name} deleted successfully!\n")
        else:
            print(f"❌ {name} not found.\n")

    elif option == "4":
        name = input("Enter Name to Search: ").strip()
        search_contact(name)

    elif option == "5":
        print("👋 Goodbye!")
        break

    else:
        print("⚠️ Invalid choice, please try again.\n")
