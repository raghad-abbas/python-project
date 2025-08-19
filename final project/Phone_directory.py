#Raghad Munir Abbas

#----------------------------------------------------------------------------------------------------

admin_username = "raghad"
admin_password = "16122004"

# Phone number database (stored as a list of dictionaries)
List_phone = []


def login():
    while True:
        username = input("Enter username: ")
        password = input("Enter password: ")

        if username == admin_username and password == admin_password:
            print("Login successful!")
            return True
        else:
            print("Wrong username or password.")
            print("1- Try again")
            print("2- Back to main menu")
            choice = input("Enter your choice: ")

            if choice == "2":
                return False  # يرجع False ونرجع للقائمة الرئيسية



def add_phone_number():
    while True:
        phone = input("Enter phone number (should start with 059 and add 7 digits other than the start): ")
        if phone.startswith("059") and len(phone) == 10 and phone.isdigit():
            break
        print("Invalid phone number. Please try again.")


    while True:
        id_number = input("Enter ID number (must be 9 digits): ")
        if len(id_number) == 9 and id_number.isdigit():
            break

        print("Invalid ID number. Please try again.")

    name = input("Enter name: ")
    age = input("Enter age: ")
    address = input("Enter address: ")

    List_phone.append({
        "phone": phone,
        "id": id_number,
        "name": name,
        "age": age,
        "address": address
    })
    print("Phone number added successfully.")



def show_all_numbers():
    if not List_phone:
        print("No phone numbers available.")
        return
    for person in List_phone:
        print(person)



def search_number():
    while True:
        search = input("Enter phone number to search (or type 'exit' to go back): ")
        if search.lower() == "exit":
            print("Returning to main menu.")
            break

        for person in List_phone:
            if person["phone"] == search:
                print("Phone number found:")
                print(person)
                return

        print("Phone number not found. Please try again.")



def delete_number():
    number = input("Enter phone number to delete: ")
    for person in List_phone:
        if person["phone"] == number:
            List_phone.remove(person)
            print("Phone number deleted.")
            return
    print("Phone number not found.")



def update_number():
    number = input("Enter phone number to update: ")
    for person in List_phone:
        if person["phone"] == number:
            while True:
                print("What do you want to update?")
                print("1- Name\n2- Age\n3- Address\n4- Exit")
                choice = input("Enter choice: ")

                if choice == "1":
                    person["name"] = input("Enter new name: ")
                elif choice == "2":
                    person["age"] = input("Enter new age: ")
                elif choice == "3":
                    person["address"] = input("Enter new address: ")
                elif choice == "4":
                    print("Exiting update.")
                    break
                else:
                    print("Invalid choice.")

                print("Data updated.")
                return
    print("Phone number not found.")


def main():
    while True:
        print("*" * 100)
        print("*\n*        Welcome , the System is ready now\n*")
        print("*" * 100)
        print("\n1- Admin Dashboard")
        print("2- Searching for details about phone number")
        print("3- Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            if login():
                while True:
                    print("-" * 100)
                    print("\n1- Add Phone Number")
                    print("2- Show All Phone Numbers")
                    print("3- Searching for details about phone number")
                    print("4- Update phone number data")
                    print("5- Delete phone number")
                    print("6- Exit")
                    admin_choice = input("Enter your choice: ")

                    if admin_choice == "1":
                        add_phone_number()
                    elif admin_choice == "2":
                        show_all_numbers()
                    elif admin_choice == "3":
                        search_number()
                    elif admin_choice == "4":
                        update_number()
                    elif admin_choice == "5":
                        delete_number()
                    elif admin_choice == "6":
                        break
                    else:
                        print("Invalid choice.")
            else:
                print("Wrong username or password.")
        elif choice == "2":
            search_number()
        elif choice == "3":
            print("Exiting system.")
            break
        else:
            print("Invalid choice.")


# Run the program
main()
