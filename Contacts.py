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
    """Ask what user wants to do."""
    # Attempt at switch casing within python via dictionaries
    # https://bytebaker.com/2008/11/03/switch-case-statement-in-python/
    while True:
        options = {
            -1: "global NewTable\nNewTable = create_table()",
            0: "display_table(NewTable)",
            1: "delete_contact(NewTable)",
            2: "add_contact(NewTable)",
            3: "print('Placeholder altered contact')",
            4: "write_to_file(NewTable)",
            5: "exit_program()"
        }
        action = int(input("\nWhat would you like to do?\n" +
                           "- Create New Table(-1)\n - Display Table(0)\n - Delete Contact(1)\n - Add Contact(2)\n - "
                           "Alter Contact(3)\n - Save to File(4)\n - Exit(5)\n"))
        # Execute selected option
        exec(options[action])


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
        print("Could not locate Data.csv file")
    return table


def display_table(table):
    """'Mode' refers to the way in which the table is displayed.
    Setting it to 0 will display the table in one whole line, else it will display line by line."""
    # 2 Modes for displaying table (testing)
    for i in table:
        print((" , ".join(i)).replace("\n", " "))


def delete_contact(table):
    contact_num = int(input("Which contact would you like to delete?\n"))
    print("Removed record:\n" + "[" + str((",".join(table[contact_num])).replace("\n", "")) + "]")
    table.pop(contact_num)
    print(table)
    print(" - Deletion successful -")


def add_contact(table):
    # Utilizing list manipulation for insertion of new contacts
    contact_num = int(input("Where would you like to add a new contact?\n"))
    table.insert(Record("Jim", "Halberd", "Pizza town", "999", "911 September 2001").record)
    print(table)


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
