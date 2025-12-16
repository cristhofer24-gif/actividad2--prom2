#Programación, Actividad N°1, super_list.py

#  Supermarkadetion Listation
super_list = []

# --- Function to show the main menu ---
def show_menu():
    print("Supermarket List")
    print("1. Add product")
    print("2. Remove product")
    print("3. View list")
    print("4. Search product")
    print("5. Exit")

# --- Function to add a product ---
def add_product():
    product = input("Enter product name: ").strip()
    if product in super_list:  # Check if product already exists
        print(" Product already in the list.")
    else:
        super_list.append(product)
        print(" Product added!")

# --- Function to remove a product ---
def remove_product():
    product = input("Enter product name: ").strip()
    if product in super_list:
        super_list.remove(product)
        print(" Product removed.")
    else:
        print(" Product not found.")

# --- Function to view all products ---
def view_list():
    if not super_list:
        print(" The list is empty.")
    else:
        print(" Your products:")
        for i, product in enumerate(super_list, start=1):
            print(f"{i}. {product}")

# --- Function to search for a product ---
def search_product():
    product = input("Enter product name: ").strip()
    if product in super_list:
        print(" Found!")
    else:
        print(" Not found.")

# --- Main program function ---
def main():
    while True:
        show_menu()
        option = input("Select an option: ").strip()

        if option == "1":
            add_product()
        elif option == "2":
            remove_product()
        elif option == "3":
            view_list()
        elif option == "4":
            search_product()
        elif option == "5":
            print(" Thanks for using Supermarket List!")
            break
        else:
            print(" Invalid option. Please try again.")

# Run the program
if __name__ == "__main__":
    main()