# Password Manager

def save_password():
    website = input("Enter website name: ")
    username = input("Enter username: ")
    password = input("Enter password: ")

    data = f"{website},{username},{password}\n"

    with open("passwords.txt", "a") as file:
        file.write(data)

    print("Password saved successfully!")


def view_passwords():
    try:
        with open("passwords.txt", "r") as file:
            print("\nSaved Passwords:\n")

            for line in file:
                website, username, password = line.strip().split(",")

                print("Website:", website)
                print("Username:", username)
                print("Password:", password)
                print("----------------------")

    except FileNotFoundError:
        print("No passwords saved yet.")


def search_password():
    search_site = input("Enter website to search: ")
    found = False

    try:
        with open("passwords.txt", "r") as file:
            for line in file:
                website, username, password = line.strip().split(",")

                if website.lower() == search_site.lower():
                    print("\nPassword Found:")
                    print("Website:", website)
                    print("Username:", username)
                    print("Password:", password)
                    found = True
                    break

        if not found:
            print("No password found for this website.")

    except FileNotFoundError:
        print("No passwords saved yet.")


# Main Program
while True:

    print("\nPassword Manager")
    print("1. Save Password")
    print("2. View Passwords")
    print("3. Search Password")
    print("4. Exit")

    choice = input("Choose option: ")

    if choice == "1":
        save_password()

    elif choice == "2":
        view_passwords()

    elif choice == "3":
        search_password()

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid option")
