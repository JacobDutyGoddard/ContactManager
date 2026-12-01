import sys
import os
# LIBRARY START
def gatherNumberInput(prompt="Enter a number {FALLBACK}: "):
    # This function accepts one argument, prompt
    # It will call for the users input repeatedly, with the selected prompt
    # It will validate the input until its strictly an integer.
    while True:
        try:
            num = int(input(prompt))
            if num > 0:
                return num
            print("Please enter a positive integer.")
        except ValueError:
            print("Invalid input. Please enter an integer.")
# LIBRARY END / MENU START

options = ["Add Contact", "Search Contact", "Edit Contact", "Delete Contact", "Display All Contacts"]

def menu():
    while True:
        print_menu()
        option = gatherNumberInput("(6 or higher exits)\n> ")
        guide_program(option)
        input("Press any key to continue...")
    
def print_menu():
    index = 1
    for option in options:
        print(f"{index}: {option}")
        index += 1

def guide_program(choice):
    if choice == 1:
        addContact()
    elif choice == 2:
        searchContact()
    elif choice == 3:
        editContact()
    elif choice == 4:
        deleteContact()
    elif choice == 5:
        displayAllContacts()
    else:
        sys.exit(0)

# MENU END / MANAGER BEGIN
FILE_NAME = "contacts.dat"

# ADD CONTACT BEGIN
# ------------------------
def addContact():
    try:
        contact_data = open(FILE_NAME, "a")
    except IOError:
        print("Unable to open/create the file!")
        sys.exit(0)
    
    print("Successfully opened file.")
    
    name, address, phone, email = addContact_gatherInputs()

    contact_data.write(f"{name}\n{address}\n{phone}\n{email}\n")
    contact_data.close()

def addContact_gatherInputs():
    name = input("\nName: ")
    address = input("Address: ")
    phone = input("Phone Number: ")
    email = input("Email Address: ")

    return name, address, phone, email
# ------------------------
# ADD CONTACT END

# SEARCH CONTACT BEGIN
# ------------------------
def searchContact():
    try:
        contact_data = open(FILE_NAME, "r")
    except IOError:
        print("Unable to open the file! You must have a contacts.dat file in the same directory you are running this in!")
        return 1

    query = input("Who would you like to search for? ")
    found = searchLoop(contact_data, query)

    if not found:
        print("Unable to find the contact you searched for, make sure your spelling was correct!")

def searchLoop(infile, query):
    found = False
    go = True
    while go == True:
        line = infile.readline().rstrip("\n")
        if line == "":
            return False

        if line.lower() == query.lower():
            print(f"Name: {line}\nAddress: {infile.readline().rstrip("\n")} \
            \nPhone: {infile.readline().rstrip("\n")}\nEmail: {infile.readline().rstrip("\n")}")
            return True
# ------------------------
# SEARCH CONTACT END

# EDIT CONTACT BEGIN
# ------------------------
def editContact():
    try:
        infile = open(FILE_NAME, "r")
    except IOError:
        print("Unable to find the contacts file! Make sure you are executing in the correct directory!")
        return 1

    displayAllContacts()
    term = input("Enter the contact name to modify: ")

    new_contact = gatherNewContact()
    
    outfile = open("temp.dat", "w")
    contact = infile.readline()

    found = editContactLoop(contact, infile, outfile)

    infile.close()
    outfile.close()
    os.remove("contacts.dat")
    os.rename("temp.dat", "contacts.dat")

    if found == False:
        print("Unable to find the contact name you requested!")
    else:
        print("Updated the contact successfully!")

def editContactLoop(contact, infile, outfile):
    found = False
    while contact != "":
        contact = contact.rstrip("\n")

        if term.lower() == contact.lower():
            for field in new_contact:
                outfile.write(f"{field}\n")
            found = True
        else:
            outfile.write(f"{contact}\n")
            for i in range(3):
                outfile.write(f"{infile.readline()}")

        for i in range(3): 
            infile.readline()

        contact = infile.readline()
    return found

def gatherNewContact():
    new_contact = [
        input("Enter the new name: "), 
        input("Enter the new address: "), 
        input("Enter the new phone number: "), 
        input("Enter the new email address: ")
    ]

    return new_contact
# ------------------------
# EDIT CONTACT END

# DELETE CONTACT START
# ------------------------
def deleteContact():
    try:
        infile = open("contacts.dat", "r")
    except IOError:
        print("Unable to find the contacts file! Make sure you are executing in the correct directory!")
        return 1

    displayAllContacts()

    found = False
    term = input("Enter the contact to delete: ")

    outfile = open("temp.dat", "w")
    found = deleteContactLoop(term, infile, outfile)

    infile.close()
    outfile.close()

    os.remove("contacts.dat")
    os.rename("temp.dat", "contacts.dat")

    if found == False:
        print("Unable to find the contact you requested to delete!")
    else:
        print("Deleted the contact successfully!")

def deleteContactLoop(term, infile, outfile):
    found = False
    contact = infile.readline()
    while contact != "":
        contact = contact.rstrip("\n")

        if term.lower() == contact.lower():
            found = True
            for i in range(3):
                infile.readline()
        else:
            outfile.write(f"{contact}\n")
            for i in range(3):
                outfile.write(f"{infile.readline()}")

        contact = infile.readline()
    return found
# ------------------------
# DELETE CONTACT END

# DISPLAY ALL CONTACTS BEGIN
# ------------------------
def displayAllContacts():
    try:
        contact_data = open(FILE_NAME, "r")
    except IOError:
        print("Unable to open the file! You must have a contacts.dat file in the same directory you are running this in!")
        return 1
    
    go = True
    while go == True:
        line = contact_data.readline().rstrip("\n")
        if line == "":
            go = False
            break

        print(f"Name: {line}")
        print(f"Address: {contact_data.readline().rstrip("\n")}")
        print(f"Phone: {contact_data.readline().rstrip("\n")}")
        print(f"Email: {contact_data.readline()}")
# ------------------------
# DISPLAY ALL CONTACTS END

menu()