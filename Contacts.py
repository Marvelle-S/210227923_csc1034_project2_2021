class Contacts:
    def __init__(self, cid, first_name, last_name, address, phone_number, birthday):
        # instantiating variables of class for reading
        self.cid = cid
        self.firstName = first_name
        self.lastName = last_name
        self.address = address
        self.phoneNumber = phone_number
        self.birthday = birthday



def row_read():
    with open("MOCK_DATA.csv", "r", 8) as csv_file:
        for line in csv_file:
            line = line.split(',')
            # csv_file.write(line)
            arr.append(line)
            print(arr)
            Obj = Contacts(arr[0], arr[1], arr[2], arr[3], arr[4], arr[5])
            Obj.name = arr[0]
            print("ok")


# You need to create an object on each loop in row_read

global arr
arr = []
row_read()
