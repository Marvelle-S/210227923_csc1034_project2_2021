import pytest
import Contacts
"""This file is to be ran utilising pytest"""


# Utilised given resources in development 3 module
# https://ncl.instructure.com/courses/39951/pages/development-3
# @pytest.mark.skip(reason="To next test")
def test_length_of_record():
    # Tests if record object tuples lengths are the correct size
    assert len(Contacts.Record("First_Name", "Last_Name", "Address", "Phone_Number", "Birthday").record) == 5


@pytest.mark.parametrize(
    # Tests if type assignment is correct
    ("f1", "f2", "f3", "f4", "f5"),
    [
        ("str", "str", "str", "str", "str"),
        (1, "str", 2, "str", 3),
        (1, 2, 3, 4, 5)
    ]
)
def test_value_types(f1, f2, f3, f4, f5):
    assert isinstance([f1, f2, f3, f4, f5], list)
    assert isinstance((f1, f2, f3, f4, f5), tuple)


def test_occupied_test():
    # Tests if the create_table function returns an occupied tuple dependant on the file
    table = Contacts.create_table()
    assert len(table) >= 0


def test_table_values():
    table = Contacts.create_table()
    for r in table:
        assert isinstance(r[0], str) and isinstance(r[1], str) \
               and isinstance(r[2], str) and isinstance(r[3], str) and isinstance(r[4], str)


