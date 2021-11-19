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
        with open("DATA.csv", "r+", 8) as csv_file:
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


def display_table(display_message):
    """Shows a line by line print out of the current table."""
    table = create_table()
    if len(table) - 1 > 0:
        if display_message and not display_message.isspace():
            print(str(display_message))
        for i in table:
            print("[" + ((" , ".join(i)).replace("\n", "")) + "] - Index: " + str(table.index(i)))
    else:
        print(" - There are no contacts - ")
        return


def search_contacts(chosen_field, search_term):
    """Main function to search retrieved record for specific contacts"""
    table = create_table()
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
    for i in results:
        print("[" + ((" , ".join(i)).replace("\n", "")) + "] - Index: " + str(table.index(i)))


def add_contact(first_name, last_name, phone_number, address, birthday):
    """Procedure to add contact to csv"""
    table = create_table()
    record = Record(first_name, last_name, address, phone_number, (birthday + "\n")).record
    table.append(record)
    # Show user what they added
    print("Added record:\n[" + str((",".join(record)).replace("\n", ""))
          + "] - Index: " + str(table.index(record)))
    write_to_file(table)


def insert_contact(contact_index, first_name, last_name, address, phone_number, birthday):
    """Inserts contact into chosen space in csv"""
    table = create_table()
    table.insert(contact_index, Record(first_name, last_name, address, phone_number, (birthday + "\n")).record)
    # Confirm insertion was successful
    print("Inserted record:\n["
          + str((",".join(table[contact_index])).replace("\n", "")) + "] - Index: " + str(contact_index))
    write_to_file(table)


def alter_contact(choose_contact, choose_field, new_data):
    """Alters a field in a contact within the csv"""
    table = create_table()
    # Make sure data was actually inputted
    if new_data and not new_data.isspace():
        table[choose_contact][choose_field] = new_data.strip()  # Removes whitespace before and after data in input
        print("Altered contact:" + ("\n[" + ((" , ".join(table[choose_contact])).replace("\n", " "))
                                    + "] - Index: " + str(table.index(table[choose_contact]))))
    else:
        print(" - Input valid data - ")
        return
    write_to_file(table)


def move_contact(chosen_record, chosen_destination):
    """Moves a contact to another chosen index"""
    table = create_table()
    temp = table[chosen_record]
    table.pop(chosen_record)
    table.insert(chosen_destination, temp)
    print(" - Contact Moved Successfully - ")
    write_to_file(table)


def delete_contact(contact_index):
    """Deletes a chosen contact"""
    table = create_table()
    # Show user what they removed
    print("Removed record:\n[" + str((",".join(table[contact_index])).replace("\n", ""))
          + "] - Index: " + str(contact_index))
    table.pop(contact_index)
    write_to_file(table)

