# Student class
# student={
#     "John Doe":"1234",
#     "adnan":"5678"
#     }
# username = input("Enter username: ")
# password = input("Enter password: ")
# if username in student and student[username] == password:
#         print("Login successful.")
# elif username in student and student[username] == password:


#         print(" Login successful.")
# else:
#         print("Invalid username or password.")


# student ={}
# name=input("enter name:")
# password=input("enter password:")
# print("add successful.")
# username=input("enter username:")
# userpassword=input("enter userpassword:")
# if name==username and password==userpassword:
#     print("login successful.")

# else:
#     print("invalid password.")

#########################################
#recomdashon shop

shop = {
    "milk":"220",
    "ceak":"100",

}

while True:
    print(shop)
    print("\n1. Create Product")
    print("2. Check Product List")
    print("3. Delete Product")
    print("4. Update Product")
    print("5. Exit")
    

    choice = int(input("Enter your choice: "))

    if choice == 1:
        product = input("Enter product name: ")
        price = input("Enter price: ")

        shop[product] = price
        print("Product Added Successfully")

   
    elif choice == 2:
        print("\nProduct List:")

        if len(shop) == 0:
            print("No products found")
        else:
            for product, price in shop.items():
                print(product, ":", price)

    elif choice == 3:
        parheazproduct = input("Enter product name to delete: ")

        if parheazproduct in shop:
            del shop[parheazproduct]
            print("Product Deleted")
        else:
            print("Product not found")

   
    elif choice == 4:
        product = input("Enter product name to update: ")

        if product in shop:
            new_price = input("Enter new price: ")
            shop[product] = new_price
            print("Product Updated")
        else:
            print("Product not found")

   
    elif choice == 5:
        print("Program Closed")
        break

    else:
        print("Invalid Choice")
