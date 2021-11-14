class Record:
    """Provides a container for a record within a table."""

    def __init__(self, first_name, last_name, address, phone_number, birthday):
        # instantiating variables of class for reading
        self.firstName = str(first_name)
        self.lastName = str(last_name)
        self.address = str(address)
        self.phone_number = str(phone_number)
        self.birthday = str(birthday)
        self.record = [self.firstName, self.lastName, self.address, self.phone_number, self.birthday]


def ask_user():
    """Ask what user wants to do. [MAIN PROCEDURE]"""
    # Attempt at switch casing within python via dictionaries
    # https://bytebaker.com/2008/11/03/switch-case-statement-in-python/
    new_table = create_table()
    while True:
        options = {
            0: "new_table = create_table()",
            1: "display_table(new_table)",
            2: "search_contacts(new_table)",
            3: "delete_contact(new_table)",
            4: "add_contact(new_table)",
            5: "insert_contact(new_table)",
            6: "alter_contact(new_table)",
            7: "write_to_file(new_table)",
            8: "exit_program()",
        }
        try:
            action = int(input("\nWhat would you like to do?\n - Create New Table(0)\n - Display Table(1)\n"
                               " - Search Contacts(2)\n - Delete Contact(3)\n - Add Contact(4)\n - Insert Contact(5)\n"
                               " - Alter Contact(6)\n - Save to File(7)\n - Exit(8)\n"))
            # Execute selected option
            exec(options[action])
        except ValueError:
            print(" - Please pick a valid option! - ")
            continue
        except KeyError:
            print(" - Please pick a valid option! - ")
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
        # Error message if the DATA.csv file is not present in the directory
        print(" - Could not locate Data.csv file - ")
    except IndexError:
        print(
            " - Data in csv not in correct format (5 fields per contact) - \n - Data may not be fully read correctly - "
        )
    return table


def display_table(table):
    """'Mode' refers to the way in which the table is displayed.
    Setting it to 0 will display the table in one whole line, else it will display line by line."""
    # 2 Modes for displaying table (testing)
    if (len(table) - 1) > -1:
        for i in table:
            print((" , ".join(i)).replace("\n", " "))
    else:
        print(" - There are no contacts - ")


def search_contacts(table):
    while True:
        try:
            field = int(input("Which field to search?\n - First Name(0)\n - Last Name(1)\n - Address(2)\n"
                              " - Phone Number(3)\n - Birthday(4)\n"))
            break
        except ValueError:
            print(" - Please pick a valid option! - ")
            return
    search_term = str(input("Search term?\n"))
    results = []
    for i in table:
        if search_term in (i[field]):
            results.append(i)
        elif (i == table[-1]) and not results:
            print(" - Nothing was found - ")
            return
        else:
            continue
    # print results of search
    print(" - Found - ")
    for i in results:
        print((" , ".join(i)).replace("\n", " "))
    while True:
        narrow = str(input(" - Narrow search results?(Y/N) - \n"))
        if (narrow == "Y") or (narrow == "y"):
            search_contacts(results)
            return
        elif (narrow == "N") or (narrow == "n"):
            return
        else:
            print(" - You can only reply Y or N - ")


def delete_contact(table):
    while True:
        try:
            if (len(table) - 1) > -1:
                contact_num = int(input("Which contact would you like to delete?\n"))
                if 0 <= contact_num <= (len(table) - 1):
                    break
                else:
                    print(" - You can only delete a contact from slot 0 to " + str(len(table) - 1) + ". - ")
                    return
            else:
                print(" - There are no contacts - ")
                return
        except ValueError:
            print(" - You can only delete a contact from slot 0 to " + str(len(table) - 1) + ". - ")
            return

    print("Removed record:\n[" + str((",".join(table[contact_num])).replace("\n", "")) + "]")
    table.pop(contact_num)
    print(" - Deletion successful -")


def add_contact(table):
    # Creates new object and writes it into the current table
    table.append(
        Record(input("First Name: "), input("Last name: "), input("Address: "),
               input("Phone Number: "), input("Birthday: ")
               ).record
    )


def insert_contact(table):
    # Utilizing list manipulation for insertion of new contacts
    while True:
        try:
            contact_num = int(input("Where would you like to add a new contact?\n"))
            if 0 <= contact_num <= (len(table) - 1):
                break
            else:
                print(" - You can only insert a new contact in slot 0 to " + str(len(table) - 1) + ". - ")
        except ValueError:
            print(" - You can only insert a new contact in slot 0 to " + str(len(table) - 1) + ". - ")
    table.insert(contact_num, Record(input("First Name: "), input("Last name: "), input("Address: "),
                                     input("Phone Number: "), input("Birthday: ")).record)
    print(table[contact_num])


def alter_contact(table):
    """Alters a field in a contact"""
    while True:
        try:
            if (len(table) - 1) > -1:
                choose_contact = int(input("Which contact to alter?\n"))
                choose_field = int(input("Which number field to alter?\n"))
                if (0 <= choose_field <= 4) and (0 <= choose_contact <= (len(table) - 1)):
                    break
                else:
                    print("- You can only input integers in the correct ranges.(There are 5 fields in a contact[0 to "
                          "4]) - \n - You can alter a contact from slot " + "0 to " + str(len(table) - 1) + ". - ")
                    return
            else:
                print(" - There are no contacts - ")
                return
        except ValueError:
            print(" - Please input integers in correct ranges.(There are 5 fields in a contact[0 to 4]) - ")
            return
    print("Chosen field: " + str(table[choose_contact][choose_field]))
    new_data = str(input("Replace with?\n"))
    table[choose_contact][choose_field] = new_data


def write_to_file(table):
    """Writes back to file."""
    try:
        with open("DATA.csv", "w+", 8) as csv_file:
            for i in table:
                # Writes new table back to file
                csv_file.write(",".join(i))
    except:
        print("!Error during saving!")


def exit_program():
    exit(" - Exiting - ")


# You need to create an object on each loop in row_read
ask_user()

# for loop inside for loop to make a list of objects that are automatically numbered
