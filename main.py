from customer import customer,customermanager,premiumcustomer

m = customermanager()

while True :

    print("\n--- customer management --- ")
    print("1. add customer")
    print("2. view customer")
    print("3. delete customer")
    print("4. add premium customer")
    print("5. Search customer")
    print("6. Exit")
 
    choice = input("enter :")
 
    if choice == "1": 
        n = input("name :")
        e = input("email :")
        p = input("phone :")

        m.add_customer(customer(n,e,p))

    elif choice == "2":
        for c in m.customer :
            print(c.get_details())
       

    elif choice == "3":
        n = input("enter the name to delete ")
        print("deleted"if m.delete(n) else "not found")

    elif choice == "4":
        n =input("name")
        e =input("email")
        p =input("phone no")
        pts = int(input("points"))    

        m.add_customer(premiumcustomer(n,e,p,pts))

    elif choice == "5":
        n = input("enter the name to search")
        c = m.find(n)
        print(c.get_details() if c else "not found")
        

        


    


   
