contacts = {}

def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    if name in contacts:
        print("This contact already exists.")
    else:
        contacts[name] = phone
        print("Contact added successfully.")

def delete_contact():
    name = input("Enter name: ")
    if name in contacts:
        del contacts[name]
        print("Contact deleted successfully.")
    else:
        print("This contact does not exist.")

def update_contact():
    name = input("Enter name: ")
    if name in contacts:
        phone = input("Enter the new phone number: ")
        contacts[name] = phone
        print("Contact updated successfully.")
    else:
        print("This contact does not exist.")

def search_contact():
    name = input("Enter name: ")
    found = False
    for contact in contacts:
        if contact.lower() == name.lower():
            print(contact, contacts[contact])
            found = True
            break
    if not found:
        print("Contact not found.")

def display_contacts():
    if contacts == {}:
        print("There are no contacts.")
    else:
        for name, phone in contacts.items():
            print(f"{name}: {phone}")

while True:
    print("\nContact Book Menu:")
    print("1. Add Contact")
    print("2. Delete Contact")
    print("3. Update Contact")
    print("4. Search Contact")
    print("5. Display Contacts")
    print("6. Exit")

    try:
        choice = int(input("Enter your choice (1-6): "))
    except ValueError:
        print("Please enter a valid number.")
        continue

    if choice == 1:
        add_contact()
    elif choice == 2:
        delete_contact()
    elif choice == 3:
        update_contact()
    elif choice == 4:
        search_contact()
    elif choice == 5:
        display_contacts()
    elif choice == 6:
        print("Exiting Contact Book. Goodbye!")
        break
    else:
        print("Invalid choice. Please enter a number between 1 to 6.")