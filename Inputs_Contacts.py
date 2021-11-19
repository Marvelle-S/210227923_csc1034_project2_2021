import Contacts


def ask_user():
    """Ask what user wants to do. [MAIN PROCEDURE]"""
    # Attempt at switch casing within python via dictionaries
    # https://bytebaker.com/2008/11/03/switch-case-statement-in-python/
    global new_table
    # Global required here to ensure only one "new_table" present throughout runtime
    new_table = Contacts.create_table()
    while True:
        options = {
            # Dictionary of code to run when option is picked
            1: "new_table = Contacts.create_table()",
            2: "Contacts.display_table(' - There are currently [' + str(len(new_table) - 1) + "
               "'] indexes. (' + str(len( new_table)) + ' records) - ')",
            3: "input_search_contacts(new_table)",
            4: "input_add_contact(new_table)",
            5: "input_insert_contact(new_table)",
            6: "input_alter_contact(new_table)",
            7: "input_move_contact(new_table)",
            8: "input_delete_contact(new_table)",
            9: "Contacts.exit_program()"
        }
        try:
            action = int(input("\nWhat would you like to do?\n - Create New Table(1) [To check table is accessable]\n "
                               "- Display Table(2)\n"
                               " - Search Contacts(3)\n - Add Contact(4)\n - Insert Contact(5)\n - Alter Contact(6)\n"
                               " - Move Contact(7)\n - Delete Contact(8)\n - Exit(9)\n"))
            # Execute selected option
            exec(options[action])
        # Built-In exceptions
        # except ValueError:
            # print(" - ValueError: Pick a valid option! - ")
            # continue
        except KeyError:
            print(" - KeyError: Pick a valid option! - ")
            continue
        except ValueError:
            print(" - ValueError: Pick a valid option! - ")
            continue


def input_search_contacts(table):
    # Input for search function in contact
    try:
        if not check_table_empty(table, " - There are no contacts - "):
            chosen_field = int(input("Which field to search?\n - First Name(0)\n - Last Name(1)\n - Address(2)\n"
                                     " - Phone Number(3)\n - Birthday(4)\n"))
            if check_choice_valid(chosen_field, 0, 4, " - Input valid choice - "):
                search_term = str(input("Search term?\n"))
                pass
            else:
                return
        else:
            return
    except ValueError:
        print(" - Pick a valid option - ")
        return
    Contacts.search_contacts(chosen_field, search_term)


def input_add_contact(table):
    # Creates new object and writes it into the current table
    Contacts.add_contact(input("First Name: "), input("Last name: "), input("Address: "),
                         input("Phone Number: "), input("Birthday: "))


def input_insert_contact(table):
    # Utilizing list manipulation for insertion of new contacts
    try:
        if not check_table_empty(table, " - There are no contacts - "):
            # Try/exception for an int input
            contact_index = int(input("Where would you like to insert a new contact?[index]\n"))
            # Avoids IndexError with if check
            if check_choice_valid(contact_index, 0, (len(table) - 1), "- You can only insert a new contact into "
                                                                      "index 0 up to " + str(len(table) - 1) + " - "):
                pass
            else:
                return
        else:
            return
    except ValueError:
        print(" - You can only insert a new contact into index 0 up to " + str(len(table) - 1) + ". - ")
        return
    Contacts.insert_contact(contact_index, input("First Name: "), input("Last name: "), input("Address: "),
                            input("Phone Number: "), input("Birthday: "))


def input_alter_contact(table):
    # input process for alter function in contacts
    try:
        # Check if there are any elements in the table and retrieve for inputs
        if not check_table_empty(table, " - There are no contacts - "):
            choose_contact = int(input("Which contact to alter?[index]\n"))
            choose_field = int(input("Which number field to alter?[index]\n"))

            if check_choice_valid(
                    choose_field, 0, 4, " - You can alter a contact from index 0 up to " + str(len(table) - 1)
                                        + ". - (There are 5 fields in a contact[0 to 4])") \
                    and check_choice_valid(
                choose_contact, 0, (len(table) - 1), "- You can alter a contact from index 0 up to " + str(
                    len(table) - 1) + ". - (There are 5 fields in a contact[0 to 4])"):
                # Really long if statement ^^
                pass
            else:
                return
        else:
            return
    except ValueError:
        print(" - Input integers in correct ranges.(There are 5 fields in a contact[0 to 4]) - ")
        return
    # Print what is to be changed and change
    print("Chosen data: " + str(table[choose_contact][choose_field]))
    new_data = str(input("Replace with?\n"))
    Contacts.alter_contact(choose_contact, choose_field, new_data)


def input_delete_contact(table):
    # Attempt to get a correct input from user
    try:
        if not check_table_empty(table, " - There are no contacts - "):
            contact_index = int(input("Which contact would you like to delete?\n"))
            if check_choice_valid(contact_index, 0, (len(table) - 1),
                                  " - You can only delete a contact from index 0 to " + str(len(table) - 1) + ". - "):
                pass
            else:
                return
        else:
            return
    except ValueError:
        print(" - You can only delete a contact from index 0 to " + str(len(table) - 1) + ". - ")
        return
    Contacts.delete_contact(contact_index)


def input_move_contact(table):
    try:
        # Check if there are any elements in the table and retrieve for inputs
        if not check_table_empty(table, " - There are no contacts - "):
            chosen_record = int(input("Move which contact?(index)\n"))
            chosen_destination = int(input("Move to where?(index)\n"))

            if check_choice_valid(chosen_record, 0, (len(table) - 1),
                                  " - You can choose a contact from index 0 up to " + str(len(table) - 1)) \
                    and check_choice_valid(chosen_destination, 0, (len(table) - 1),
                                           " - You can choose a contact from index 0 up to " + str(len(table) - 1)):
                # Another long if ^^
                pass
            else:
                return
        else:
            return
    except ValueError:
        print(" - Input valid index - ")
        return
    Contacts.move_contact(chosen_record, chosen_destination)


def check_table_empty(table, message):
    """Returns True and prints a message if the table is empty."""
    if (len(table) - 1) > -1:
        return False
    else:
        print(message)
        return True


def check_choice_valid(number, lower_bound, upper_bound, outside_message):
    """Checks if user input is valid for the program; if not, an error message is printed"""
    if lower_bound <= number <= upper_bound:
        return True
    else:
        print(outside_message)
        return False


if __name__ == '__main__':
    ask_user()
    pass
