class Record:
    def __init__(self, cid, first_name, last_name, address, phone_number, birthday):
        # instantiating variables of class for reading
        self.cid = cid
        self.firstName = first_name
        self.lastName = last_name
        self.address = address
        self.phoneNumber = phone_number
        self.birthday = birthday
        self.record = [self.cid, self.firstName, self.lastName, self.address, self.phoneNumber, self.birthday]



def row_read():
    with open("MOCK_DATA.csv", "r", 8) as csv_file:

        global objs
        objs = []
        i = 0
        for line in csv_file:
            line = line.split(',')
            # csv_file.write(line)
            print(line)
            objs.append(Record(line[0], line[1], line[2], line[3], line[4], line[5]).record)
            print(objs)
            # need to fix index range
            print(objs[1])

# You need to create an object on each loop in row_read


row_read()


# for loop inside for loop to make a list of objects that are automatically numbered
