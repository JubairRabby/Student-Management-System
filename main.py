
# MAIN FUNCTION: Menu-driven program

from add_product import add_product
from delete_product import delete_product
from display_product import display_product
from generate_report import generate_report
from search_product import search_product
from show_departments import show_departments
from update_marks import update_marks
def main():
    while True:
        print("\n" + "=" * 35)
        print("   product MANAGEMENT SYSTEM")
        print("=" * 35)
        print("1. Add product")
        print("2. Search product")
        print("3. Update product")
        print("4. Delete product")
        print("5. Display All product")
        print("6. Show Category")
        print("7. Generate Report")
        print("0. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            search_student()
        elif choice == "3":
            update_marks()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            display_students()
        elif choice == "6":
            show_departments()
        elif choice == "7":
            generate_report()
        elif choice == "0":
            print("Thank you for using the system!")
            break
        else:
            print("Invalid option. Please try again.")


# Start the program
if __name__ == "__main__":
    main()