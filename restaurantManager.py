# Python project
# Using while loops lists and string manipulation


print("\tWelcome to the restaurant manager, you will keep track of customers in your list.")

names = []

# Infinite Loop
while True:
    print("Names: ", names)

    print("\nChoose your action, (add) (remove) (edit) (quit): ")
    action = input()

    if action.lower().strip() == "add":
        print("What name do you want to add?")
        name = input()
        names.append(name)
    elif action.lower().strip() == "remove":
            print("What name do you want to remove?")
            name = input()
            if name in names:
                names.remove(name)
            else:
                print("I am sorry that name is not in our list.")
    elif action.lower().strip() == "edit":
            print("What name do you want to edit?")
            name = input()
            
            if name in names:
                print("Enter the new name: ")
                newName = input()
                pos = names.index(name)
                names[pos] = newName
            else:
                print("That name isnt in our database.")
    elif action.lower().strip() == "quit":
        print("Exiting the program .....")

        break # Stops the infinite loop
                 


    
