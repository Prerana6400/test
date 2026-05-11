def resto():

    print("Hello my name is RESTOBOT")
    print("I am your virtual restaurant assistant")

    print("\nWhat would like to do today?")
    print("1. Dine in - Place order")
    print("2. Reserve Table")
    print("3. Take away - Place order")

    choice = input("Enter your choice (1/2/3): ")

    if choice == "1":

        print("Great your choice is dine-in")
        print("Here is our menu:")
        showmenu()

        starter = input("Choose a starter: ")
        main_course = input("Choose a main course: ")
        dessert = input("Choose a dessert: ")
        drink = input("Choose a drink: ")

        print("Order is confirmed")

    elif choice == "2":

        print("Table reservation was selected")

        date = input("Enter reservation date: ")
        time = input("Enter time: ")
        people = input("Enter count of people: ")
        phone = input("Enter contact number: ")
        request = input("Any special requests? ")

        print("Reservation confirmed")
        print(f"See you on {date} at {time}")

    elif choice == "3":

        print("You requested for takeaway")
        print("Here is our menu")
        showmenu()

        order = input("Enter your order: ")
        add = input("Enter your address: ")
        contact = input("Enter your contact: ")
        req = input("Any special requests? ")

        print("Your order is placed successfully")

    else:

        print("Invalid choice try again")


def showmenu():

    print("\nMENU")

    print("Starters :")
    print("1. Chicken Chili")
    print("2. Paneer Chili")
    print("3. Manchurian")
    print("4. Paneer Fry")
    print("5. Chicken Roast")

    print("\nMain Course :")
    print("1. Roti")
    print("2. Rice")
    print("3. Chicken Handi")
    print("4. Veg Mix")
    print("5. Paneer")

    print("\nDesserts :")
    print("1. Icecream")
    print("2. Brownie")
    print("3. Gulabjamun")

    print("\nDrinks :")
    print("1. Mojito")
    print("2. Watermelon Shake")
    print("3. Mango Shake")
    print("4. Pepsi")
    print("5. Coca Cola")


resto()