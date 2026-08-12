contacts={} #empty dictionary

while True:
    
    print("Contact Book App")
    print("1.Create contact")
    print("2.View contact")
    print("3.Update contact")
    print("4.Delete contact")
    print("5.Search contact")
    print("6.Count contact")
    print("7.Exit")

    choice=input("Enter your choice=")

    if (choice=="1"):
        name=input("Enter your name=")
        if name in contacts:
            print(f"Contact name {name} already exists!")

        else:
            phone_number=input("Enter phone number=")
            email=input("Enter email=")
            address=input("Enter address=")

            contacts[name]={"phone number":phone_number,"email":email,"address":address}

            print(f"Contact name{name} has been created successfully")

    elif(choice=="2"):
        name=input("Enter contact name to view=")

        if name in contacts:
            print(f"Name:{name},Phone number:{phone_number},Email:{email},Address:{address}")

    elif(choice=="3"):
        name=input("Enter name to update contact=")
        if name in contacts:
            phone_number=input("Enter phone number=")
            email=input("Enter email=")
            address=input("Enter address=")
            
            contacts[name]={"phone number":phone_number,"email":email,"address":address}

        else:
            print("Contact not found!")

    elif(choice=="4"):
        name=input("Enter contact name to delete=")

        if name in contacts:
            del contacts[name]
            print(f"Contact name{name} has been deleted successfully!")

        else:
            print("Contact not found")


    elif(choice=="5"):
        search_name=input("Enter contact name to search=")

        found=False
        for name,phone_number in contacts.items():
            if search_name.lower() in name.lower():
                print(f"Found-Name:{name},phone number:{phone_number},email:{email},address:{address}")

                found=True

            if not found:
               print("No contact found with that name ")

    elif (choice=="6"):
        print(f"Total contact in your book:{len(contacts)}")

    elif(choice=="7"):
        print(f"Good bye... closing thr program")
        break

    else:
        print("Invalid input")
    
            

