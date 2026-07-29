print("=====  CONTACT BOOK  =====")

contact = {}


def show_function():
    print("Name \tcontact")
    print("-" * 25)
    for key in contact:
        print(f"{key} \t{contact[key]}")

while True:
    choice = input(
   "1. Add  New contact\n"
   "2. Search contact\n"
   "3. View all contacts\n"
   "4. Update contact\n"
    "5. Delete contact\n"
    "6. Exit\n"
    "Write number between 1-6:  "
    ) 
    
    if choice == "1":
     name = input(" Add Name:  ")
     number = input(" Add Number: ")
     if name in contact:
         print(" Name already exists.")
     else:
         contact[name] = number
         print("New contact added successfully.")
         show_function()
     
     
    elif choice == "2":
        if not contact:
            print("Empty contact!")
        else:
            search_contact = input("Search contact: ")
            if search_contact in contact:
                print(f"{search_contact}'s number is: {contact[search_contact]}")
            else:
                print("Didn't match with any contact")
    
    
    
    elif choice == "3":
        if not contact:
            print("Empty contact")
        else:
            show_function()
            
    elif choice == "4":
         update_contact = input("Update contact:  ")
         if update_contact in contact:
             phone = input("New  number:  ")
             contact[update_contact] = phone
             show_function()
             print("Selected contact updated successfully.")
         else:
             print("Didn't match with any contact.")
             
             
    elif choice == "5":
         if not contact:
             print(" Empty contact!")
         else:
             delete_contact = input("Whice contact do you want to delete?:  ")
             if delete_contact in contact:
                 delete_confirm = input(" Do you want to delete this contact permanently?(y/n):")
                 if delete_confirm.lower() == "y":
                       contact.pop(delete_contact)
                       print(" Your selected contact deleted successfully.")
                       show_function()
                 else:
                     print("Delete cancelled.")
             else:
                print("Didn't match with any contact.")
     
    elif choice == "6":
             print("Thank you for using contact book.")
             break
    else:
        print(" Invalid option!Please enter a number between 1 and 6.")
             
                 
                     
                         
            