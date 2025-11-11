from collections import UserDict
from datetime import datetime, timedelta
from deps.fields import Birthday, Name, Phone, ValidationError
from typing import TypedDict

type ContactName = str


class UpcomingBirthday(TypedDict):
    name: str
    congratulation_date: str


class Record:
    """
    Represents a contact record with name, phones, and birthday.
    """

    def __init__(self, name: str):
        self.__name: Name = Name(name)
        self.__phones: list[Phone] = []
        self.__birthday: Birthday | None = None

    @property
    def name(self) -> str:
        """Get the contact's name."""
        return self.__name.value

    @property
    def phones_str(self) -> str:
        return "; ".join(p.value for p in self.__phones)

    @property
    def birthday(self) -> datetime | None:
        return None if self.__birthday is None else self.__birthday.value

    def add_phone(self, phone: str):
        """
        Add a phone number to the contact.
        """
        if self.find_phone(phone) is not None:
            raise ValidationError("Phone", "Phone number already exists for this contact")
        self.__phones.append(Phone(phone))

    def find_phone(self, phone: str) -> Phone | None:
        """
        Find a phone number in the contact.
        """
        for phone_inst in self.__phones:
            if phone_inst.value == phone:
                return phone_inst
        return None

    def remove_phone(self, phone: str):
        """
        Remove a phone number from the contact.
        """
        phone_inst = self.find_phone(phone)
        if phone_inst:
            self.__phones.remove(phone_inst)

    def edit_phone(self, old_phone: str, new_phone: str) -> None:
        """
        Edit an existing phone number.
        """
        phone_inst = self.find_phone(old_phone)
        if phone_inst:
            # Check if new phone number already exists
            if self.find_phone(new_phone) is not None:
                raise ValidationError("Phone", "Phone number already exists for this contact")
            # Validate new phone number format
            Phone(new_phone)  # This will raise ValidationError if invalid
            phone_inst.value = new_phone

    def add_birthday(self, birthday: str) -> None:
        """
        Add a birthday to the contact.
        """
        self.__birthday = Birthday(birthday)

    def __str__(self):
        return f"Contact name: {self.name}, phones: {self.phones_str}"


class AddressBook(UserDict[ContactName, Record]):
    """
    Address book class to manage multiple records.

    Inherits from UserDict to utilize dictionary functionalities,
    where keys are contact names and values are Record instances.
    """

    def add_record(self, record: Record) -> None:
        """
        Add a record to the address book.
        """
        self.data[record.name] = record

    def find(self, name: str) -> Record | None:
        """
        Find a record by name.
        """
        if name in self.data:
            return self.data[name]
        return None

    def delete(self, name: str) -> None:
        """
        Delete a record by name.
        """
        del self.data[name]

    def get_upcoming_birthdays(self) -> list[UpcomingBirthday]:
        """
        Gets a list of users with upcoming birthdays within the next 7 days.
        If a birthday falls on a weekend, it is moved to the next Monday.
        Returns a list of dictionaries with "name" and "congratulation_date",
        where "congratulation_date" is in "DD.MM.YYYY" format.
        """
        today = datetime.today().date()
        upcoming_birthdays = []
        users = self.data.values()

        for user in users:
            if user.birthday is None:
                continue

            # Parse the birthday and set the year to the current year
            birthday = user.birthday.date().replace(year=today.year)

            date_subtraction = birthday - today
            # Skip iteration if the birthday is not within  the next 7 days
            if date_subtraction.days > 7 or date_subtraction.days < 0:
                continue

            # If birthday weekday is Saterday or Sunday - move the birthday to the next Monday
            if birthday.weekday() > 4:
                birthday += timedelta(days=7 - birthday.weekday())

            upcoming_birthdays.append(
                {
                    "name": user.name,
                    "congratulation_date": birthday.strftime("%d.%m.%Y"),
                }
            )

        return upcoming_birthdays
