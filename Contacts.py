import Inputs_Contacts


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
    search_contacts(table, chosen_field, search_term)


def search_contacts(table, chosen_field, search_term):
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


def add_contact(table, new_contact):
    table.append(new_contact)
    # Show user what they added
    print("Added record:\n[" + str((",".join(new_contact)).replace("\n", ""))
          + "] - Index: " + str(table.index(new_contact)))


def alter_contact(table, choose_contact, choose_field, new_data):
    """Alters a field in a contact"""
    # Make sure data was actually inputted
    if new_data and not new_data.isspace():
        table[choose_contact][choose_field] = new_data.strip()  # Removes whitespace before and after data in input
        print("Altered contact:" + ("\n[" + ((" , ".join(table[choose_contact])).replace("\n", " "))
                                    + "] - Index: " + str(table.index(table[choose_contact]))))
    else:
        print(" - Input valid data - ")
        return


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
    move_contact(table, chosen_record, chosen_destination)
    
    
def move_contact(table, chosen_record, chosen_destination):
    temp = table[chosen_record]
    table.pop(chosen_record)
    table.insert(chosen_destination, temp)
    print(" - Contact Moved Successfully - ")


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
    delete_contact(table, contact_index)
    
    
def delete_contact(table, contact_index):
    # Show user what they removed
    print("Removed record:\n[" + str((",".join(table[contact_index])).replace("\n", ""))
          + "] - Index: " + str(contact_index))
    table.pop(contact_index)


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
