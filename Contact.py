import csv

class Contacts:
    def __init__(self, cid, first_name, last_name, address, phone_number, birthday):
        # instantiating variables of class for reading
        self.cid = cid
        self.firstName = first_name
        self.lastName = last_name
        self.address = address
        self.phoneNumber = phone_number
        self.birthday = birthday

    def rowRead(self):

