def hospital_expert_system():

    print("   HOSPITAL MANAGEMENT SYSTEM")

    name = input("Enter patient name: ")
    age = int(input("Enter age: "))

    print("\nSelect symptoms:")
    print("1. Fever")
    print("2. Cold/Cough")
    print("3. Stomach Pain")
    print("4. Headache")
    print("5. Injury")

    choice = input("\nEnter symptom choice (1-5): ")

    print("\n PATIENT DETAILS ")
    print("Patient Name :", name)
    print("Age          :", age)

    if choice == "1":

        print("Problem      : Fever")
        print("Doctor       : General Physician")
        print("Room Number  : 101")
        print("Medicine     : Paracetamol")
        print("Advice       : Drink plenty of water and take rest")

    elif choice == "2":

        print("Problem      : Cold/Cough")
        print("Doctor       : ENT Specialist")
        print("Room Number  : 102")
        print("Medicine     : Cough Syrup")
        print("Advice       : Avoid cold food and take steam")

    elif choice == "3":

        print("Problem      : Stomach Pain")
        print("Doctor       : Gastroenterologist")
        print("Room Number  : 103")
        print("Medicine     : Antacid")
        print("Advice       : Eat light food and avoid oily items")

    elif choice == "4":

        print("Problem      : Headache")
        print("Doctor       : Neurologist")
        print("Room Number  : 104")
        print("Medicine     : Pain Reliever")
        print("Advice       : Take rest and avoid stress")

    elif choice == "5":

        print("Problem      : Injury")
        print("Doctor       : Orthopedic")
        print("Room Number  : 105")
        print("Medicine     : First Aid / Painkiller")
        print("Advice       : Immediate medical attention required")

    else:

        print("Invalid symptom choice")

    print("\nThank you for using Hospital Expert System")


hospital_expert_system()