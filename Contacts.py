class Record:
    """Provides a container for a record within a table."""

    def __init__(self, cid, first_name, last_name, address, phone_number, birthday):
        # instantiating variables of class for reading
        self.cid = cid
        self.firstName = first_name
        self.lastName = last_name
        self.address = address
        self.phoneNumber = phone_number
        self.birthday = birthday
        self.record = [self.cid, self.firstName, self.lastName, self.address, self.phoneNumber, self.birthday]


def create_table():
    """Stores values from a csv into a table. Records are stored as objects."""
    table = []
    i = 0
    with open("MOCK_DATA.csv", "r", 8) as csv_file:
        for line in csv_file:
            # Separates the values in the file line by line
            line = line.split(',')
            # Adds records to table with separated values
            table.append(Record(line[0], line[1], line[2], line[3], line[4], line[5]).record)
            i = i + 1
    print("-- Table Created --")
    return table


def ask_user():
    """Ask what user wants to do."""
    # Attempt at switch casing within python via dictionaries
    # https://bytebaker.com/2008/11/03/switch-case-statement-in-python/
    options = {
        -1: "NewTable = create_table()",
        0: "display_table(NewTable)",
        1: "print('Placeholder delete contact')",
        2: "print ('Placeholder Hellow Wrold')",
        3: "Placeholder altered contact",
        4: "write_to_file(NewTable)",
        5: "exit_program()"
    }
    action = int(input("What would you like to do?\n" +
                       " - Create Table(-1)\n - Display Table(0)\n - Delete Contact(1)\n - Add Contact(2)\n - Alter "
                       "Contact(3)\n - Save to File(4)\n - Exit(5)\n"))
    # Execute selected option
    exec(options[action])
    ask_user()


def display_table(table):
    """'Mode' refers to the way in which the table is displayed.
    Setting it to 0 will display the table in one whole line, else it will display line by line."""
    # 2 Modes for displaying table (testing)
    for i in table:
        print((",".join(i)).replace("\n", " "))


def write_to_file(table):
    """Writes back to file."""
    with open("MOCK_DATA.csv", "w+", 8) as csv_file:
        for i in table:
            # Writes new table back to file
            csv_file.write(",".join(i))


def exit_program():
    shutdown = input("Any/All changes to the data between your last save and now will be lost.\n Are you sure you "
                     "want to close? Y/N\n")
    if shutdown == "Y":
        exit()
    else:
        return


# You need to create an object on each loop in row_read
Newtable = []
ask_user()
# display_table(NewTable, 1)
# write_to_file(NewTable, "MOCK_DATA.csv")

# for loop inside for loop to make a list of objects that are automatically numbered
