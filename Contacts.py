class Record:
    """Provides a container for a record within a table."""

    def __init__(self, first_name, last_name, address, phone_number, birthday):
        # Instantiating variables of class for reading
        self.firstName = str(first_name)
        self.lastName = str(last_name)
        self.address = str(address)
        self.phone_number = str(phone_number)
        self.birthday = str(birthday)
        # Creating list which will be altered
        self.record = [self.firstName, self.lastName, self.address, self.phone_number, self.birthday]


def ask_user():
    """Ask what user wants to do. [MAIN PROCEDURE]"""
    # Attempt at switch casing within python via dictionaries
    # https://bytebaker.com/2008/11/03/switch-case-statement-in-python/
    global new_table
    # Global required here to ensure only one "new_table" present throughout runtime
    new_table = create_table()
    while True:
        options = {
            # Dictionary of code to run when option is picked
            0: "exit_program()",
            1: "new_table = create_table()",
            2: "display_table(new_table, ' - There are currently [' + str(len(new_table) - 1) + '] indexes. (' + str("
               "len( new_table)) + ' records) - ')",
            3: "search_contacts(new_table)",
            4: "add_contact(new_table)",
            5: "insert_contact(new_table)",
            6: "alter_contact(new_table)",
            7: "move_contact(new_table)",
            8: "delete_contact(new_table)",
            9: "write_to_file(new_table)"
        }
        try:
            action = int(input("\nWhat would you like to do?\n - Create New Table(1)\n - Display Table(2)\n"
                               " - Search Contacts(3)\n - Add Contact(4)\n - Insert Contact(5)\n - Alter Contact(6)\n"
                               " - Move Contact(7)\n - Delete Contact(8)\n - Write to File(9)\n - Exit(0)\n"))
            # Execute selected option
            exec(options[action])
        # Built-In exceptions
        # except ValueError:
            # print(" - ValueError: Pick a valid option! - ")
            # continue
        except KeyError:
            print(" - KeyError: Pick a valid option! - ")
            continue


def create_table():
    """Stores values from a csv into a table. Records are stored as objects."""
    table = []
    i = 0
    try:
        # Attempts to read file
        with open("DATA.csv", "r", 8) as csv_file:
            for line in csv_file:
                # Separates the values in the file line by line
                line = line.split(',')
                # Adds records to table with separated values
                table.append(Record(line[0], line[1], line[2], line[3], line[4]).record)
                i = i + 1
        print("-- Table Created --")
    except FileNotFoundError:
        print("!FileNotFoundError: Could not locate Data.csv file!")
        return
    except IndexError:
        print(
            "- IndexError: Data in csv not in correct format (5 fields per contact) - \n - Data may not be fully read "
            "correctly - "
        )
        return
    return table


def display_table(table, display_message):
    """Shows a line by line print out of the current table."""

    if not check_table_empty(table, " - There are no contacts - "):
        if display_message and not display_message.isspace():
            print(str(display_message))
        for i in table:
            print("[" + ((" , ".join(i)).replace("\n", "")) + "] - Index: " + str(table.index(i)))
    else:
        return


def search_contacts(table):
    # Attempt to get integer input from user
    try:
        if not check_table_empty(table, " - There are no contacts - "):
            chosen_field = int(input("Which field to search?\n - First Name(0)\n - Last Name(1)\n - Address(2)\n"
                                     " - Phone Number(3)\n - Birthday(4)\n"))
            if check_choice_valid(chosen_field, 0, 4, " - Input valid choice - "):
                pass
            else:
                return
        else:
            return
    except ValueError:
        print(" - Pick a valid option - ")
        return
    search_term = str(input("Search term?\n"))
    results = []
    results_indexes = []
    # Use search term to find matching results or return stating there was nothing found
    for i in table:
        if search_term in (i[chosen_field]):
            results.append(i)
            results_indexes.append(table.index(i))
        elif (i == table[-1]) and not results:
            print(" - Nothing was found - ")
            return
        else:
            continue
    # Print results of search line by line
    print("Found:")
    display_table(results, "")

    # Ask to Narrow Search:
    while True:
        narrow = str(input("\n - Narrow search results?(Y/N) - \n"))
        if (narrow == "Y") or (narrow == "y"):
            search_contacts(results)
            return
        elif (narrow == "N") or (narrow == "n"):
            return
        else:
            print(" - You can only reply Y or N - ")
            # While loop repeats question


def add_contact(table):
    # Creates new object and writes it into the current table
    new_contact = Record(input("First Name: "), input("Last name: "), input("Address: "),
                         input("Phone Number: "), input("Birthday: ")).record
    table.append(new_contact)
    # Show user what they added
    print("Added record:\n[" + str((",".join(new_contact)).replace("\n", ""))
          + "] - Index: " + str(table.index(new_contact)))


def insert_contact(table):
    # Utilizing list manipulation for insertion of new contacts
    try:
        if not check_table_empty(table, " - There are no contacts - "):
            # Try/exception for an int input
            contact_num = int(input("Where would you like to insert a new contact?\n"))
            # Avoids IndexError with if check
            if check_choice_valid(contact_num, 0, (len(table) - 1), "- You can only insert a new contact into index 0 "
                                                                    "up to " + str(len(table) - 1) + " - "):
                pass
            else:
                return
        else:
            return
    except ValueError:
        print(" - You can only insert a new contact into index 0 up to " + str(len(table) - 1) + ". - ")
        return

    table.insert(contact_num, Record(input("First Name: "), input("Last name: "), input("Address: "),
                                     input("Phone Number: "), input("Birthday: ")).record)
    # Confirm insertion was successful
    print("Inserted record:\n["
          + str((",".join(table[contact_num])).replace("\n", "")) + "] - Index: " + str(contact_num))


def alter_contact(table):
    """Alters a field in a contact"""
    # while True:
    try:
        # Check if there are any elements in the table and retrieve for inputs
        if not check_table_empty(table, " - There are no contacts - "):
            choose_contact = int(input("Which contact to alter?\n"))
            choose_field = int(input("Which number field to alter?\n"))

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
    # Make sure data was actually inputted
    if new_data and not new_data.isspace():
        table[choose_contact][choose_field] = new_data.strip()  # Removes whitespace before and after data in input
        print("Altered contact:" + ("\n[" + ((" , ".join(table[choose_contact])).replace("\n", " "))
                                    + "] - Index: " + str(table.index(table[choose_contact]))))
    else:
        print(" - Input valid data - ")
        return


def move_contact(table):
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
    temp = table[chosen_record]
    table.pop(chosen_record)
    table.insert(chosen_destination, temp)
    print(" - Contact Moved Successfully - ")


def delete_contact(table):
    # Attempt to get a correct input from user
    try:
        if not check_table_empty(table, " - There are no contacts - "):
            contact_num = int(input("Which contact would you like to delete?\n"))

            if check_choice_valid(contact_num, 0, (len(table) - 1),
                                  " - You can only delete a contact from index 0 to " + str(len(table) - 1) + ". - "):
                pass
            else:
                return
        else:
            return
    except ValueError:
        print(" - You can only delete a contact from index 0 to " + str(len(table) - 1) + ". - ")
        return
    # Show user what they removed
    print("Removed record:\n[" + str((",".join(table[contact_num])).replace("\n", ""))
          + "] - Index: " + str(contact_num))
    table.pop(contact_num)


def write_to_file(table):
    """Writes back to file."""
    try:
        with open("DATA.csv", "w+", 8) as csv_file:
            for i in table:
                # Writes current table into file
                csv_file.write(",".join(i))
    except FileNotFoundError:
        print("!File not found!")
        return
    print(" - Write Complete - ")


def exit_program():
    # Simple exit code with final message shutting program down
    exit(" - Exiting - ")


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


# You need to create an object on each loop in row_read
ask_user()

# for loop inside for loop to make a list of objects that are automatically numbered
