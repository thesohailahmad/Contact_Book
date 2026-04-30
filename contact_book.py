import json
import os

print("---Contact Book By Sohail---")
contact = []
#Function that save contact information by use of file (w).
def save_contact():
    with open("contacts.json" , "w") as file:
        json.dump(contact,file)

#Function that load contact when the program open after restart.
def load_contact():
    global contact
    if os.path.exists("contacts.json"):
        with open("contacts.json" , "r") as file:
            contact = json.load(file)
#Function that add contact 
#use of syntax.
#if condition
# .capitalize(),.append() method.
#Validation
def add_contact():
    user_name = input("Enter your name: ").capitalize()
    if user_name == "" or not user_name.isalpha():
        print("∆Invalid name!! Please enter a valid name..")
        return
    user_number = input("Enter your number: ")
    if not user_number.isdigit():
        print("Number must be contant digits only..")
        return
    elif len(user_number) != 11:
        print("Number must be in 11 digits only..")
        return
    add = {
        "Name": user_name,
        "Number" : user_number       
   }
    contact.append(add)
    save_contact()
    print("Your Number added Successfully..")
#function that used to view contact 
#uses of syntax.
#Conditions
#loop
def view_contact():
    if len(contact) == 0:
        print("No Contact yet!!")            
    else:
        for item in contact: print(item["Name"],":",item["Number"])  
#Function is used to search contact by enter of name.
#uses of syntax.
#Bolean True/False
#Conditions
#Loops
def search_contact():
    search = input ("Please enter the name : ").capitalize()
    found = False
    for item in contact:
        if item["Name"] == search:
         print("Name:" ,item["Name"])
         print("Number:" , item["Number"])
         found = True
    if found == False:
        print("Contact not found")    
#Function is uses to delete contact by entering of name
#uses of syntax.
#Bolean True/False
#Conditions
#Loops
def delete_contact():
    delete = input("Enter the name : ").capitalize()
    found = False
    for names in contact:
        if names ["Name"] == delete:
            contact.remove(names)
            save_contact()
            found = True           
            break
    if found == False:
        print("Contact not found..")
    else:
        print("Contact Deleted Sucessfully..")    
#This Function provided the menu to the user and each menu calls its function
#Conditions
#break keyword to stop loop
def view_menu():
    while True:
        print("1.View Contact")
        print("2.Add Contact")
        print("3.Search Contact")
        print("4.Delete Contact")
        print("5.Exit")
        
        user = input("Enter your number : ")
        if user == "1":
            view_contact()
        elif user == "2":
            add_contact()
        elif user == "3":
            search_contact()       
        elif user == "4":
            delete_contact()       
        elif user == "5":
            print("You Exit Successfully...")
            break
        else:
            print("∆Invalid Number please enter number correctly... ")
load_contact()#calls load function to load the existing contact
view_menu()#Excute main menu to the function.

