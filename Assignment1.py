# Program Name: Assignment1.py
# Course: IT3883/Section 01
# Student Name: Mikayla Currie
# Assignment Number: Lab 1
# Due Date: 1/24/2026
# Purpose: This program displays options for a user to interact with the input buffer. The user can add data into the input buffer.
# The user can display the data put into the buffer, as well as clear any data that was put into it.
# List Specific resources used to complete the assignment. -- Module 1-1, Module 1-2, stackoverflow.com(Creating a menu in Python)
#Medium.com(Creating a python menu to run various commands)

#Option 1: Append data to the input buffer
#This option will prompt the user for a string and append it to any previous input that has been provided.
#Option 2: Clear the input buffer
#This option will clear any data that has been previously input.
#Option 3: Display the input buffer
#This option will print to the screen whatever input data is currently being saved.
#Option 4: Exit the program



def show_menu():
    print("Input Buffer Menu")
    print("1. Append data to the input buffer")
    print("2. Remove data from the input buffer")
    print("3. Print data")
    print("4. Exit")

input_buffer = " "

while True:
    show_menu()
    choice = input("Choose an option between 1 and 4: ")

    if choice == "1":
        text = input("Enter data to append: ")
        input_buffer += text
        print("Data appended successfully.")

    elif choice == "2":
        input_buffer = ""
        print("Input buffer cleared.")

    elif choice == "3":
        if input_buffer == "":
            print("Input buffer is empty.")

        else:
            print("Current input buffer is: ", input_buffer)

    elif choice == "4":
        print("Exiting, Goodbye!")
        break

    else:
        print("Invalid option. Choose 1-4")





