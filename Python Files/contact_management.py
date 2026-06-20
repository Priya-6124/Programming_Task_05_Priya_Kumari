# contact_management.py

contacts = []

while True:
    print("\n===== Contact Management System =====")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter contact name: ")
        contacts.append(name)
        print("Contact added successfully.")

    elif choice == "2":
        print("\n--- Contact List ---")

        if len(contacts) == 0:
            print("No contacts available.")
        else:
            for index, contact in enumerate(contacts, start=1):
                print(f"{index}. {contact}")

    elif choice == "3":
        search_name = input("Enter name to search: ")

        if search_name in contacts:
            print("Contact Found")
        else:
            print("Contact Not Found")

    elif choice == "4":
        delete_name = input("Enter contact name to delete: ")

        if delete_name in contacts:
            contacts.remove(delete_name)
            print("Contact deleted successfully.")
        else:
            print("Contact not found.")

    elif choice == "5":
        print("Exiting program...")
        break

    else:
        print("Invalid choice. Please try again.")
