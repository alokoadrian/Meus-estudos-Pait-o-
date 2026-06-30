class Contact:

    def __init__(self, name, phone):

        self.name = name
        self.phone = phone


contacts = []


def add_contact():

    while True:

        name = input("Contact name: ")

        if not name.isalpha():
            print("Please use only letters.")
            continue

        phone = input("Phone number: ")

        if not phone.isdigit():
            print("Please use only numbers.")
            continue

        new_contact = Contact(name, phone)
        contacts.append(new_contact)

        print("Contact saved!")
        return


def show_contacts():

    if len(contacts) == 0:
        print("No contacts found.")
        return

    while True:

        number = 1

        for contact in contacts:
            print(f"{number}) {contact.name}")
            number += 1

        choice = input("Which contact do you want to see? ")

        if not choice.isdigit():
            print("Please enter only numbers.")
            continue

        choice = int(choice)

        if choice < 1 or choice > len(contacts):
            print("Invalid option.")
            continue

        print(f"""
========== CONTACT ==========
Name : {contacts[choice - 1].name}
Phone: {contacts[choice - 1].phone}
=============================
""")

        again = input("""
View another contact?
1) Yes
2) No
""")

        if not again.isdigit():
            print("Please enter only numbers.")
            continue

        again = int(again)

        if again == 1:
            continue

        elif again == 2:
            return

        else:
            print("Invalid option.")


while True:

    menu = input("""
====== CONTACT BOOK ======

1) Add Contact
2) Show Contacts
3) Exit

Choose: """)

    if not menu.isdigit():
        print("Please enter only numbers.")
        continue

    menu = int(menu)

    if menu == 1:
        add_contact()

    elif menu == 2:
        show_contacts()

    elif menu == 3:
        print("Closing Contact Book...")
        break

    else:
        print("Invalid option.")
