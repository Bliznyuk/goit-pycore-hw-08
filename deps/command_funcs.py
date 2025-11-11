from deps.address_book import AddressBook, Record
from deps.fields import ValidationError


def input_error(func):
    """
    Decorator that handles common user input errors for wrapped functions.
    """

    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValidationError as e:
            # Handle custom validation errors
            return str(e)
        except (ValueError, IndexError):
            return "Invalid command usage. Please see the correct usage and try again."
        except Exception as e:
            # Handle any unexpected errors
            return f"An unexpected error occurred: {str(e)}"

    return inner


@input_error
def parse_input(user_input):
    """
    Parse user input into a command and its arguments.
    """
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args


@input_error
def add_contact(args: list[str], book: AddressBook):
    """
    Add a new contact or add a phone to an existing contact.
    """
    name, phone, *_ = args
    record = book.find(name)
    message = "Contact updated."

    if record is None:
        record = Record(name)
        book.add_record(record)
        message = "Contact added."
    if phone:
        if record.find_phone(phone) is None:
            record.add_phone(phone)
        else:
            message = "Phone number already exists for this contact."
    return message


@input_error
def change_contact(args: list[str], book: AddressBook):
    """
    Change an existing contact's phone number.
    """
    name, old_phone, new_phone, *_ = args

    record = book.find(name)
    if record is None:
        return "Contact does not exist."

    if record.find_phone(old_phone) is None:
        return "Phone number not found."

    if record.find_phone(new_phone) is not None:
        return "Phone number already exists."

    record.edit_phone(old_phone, new_phone)
    return "Contact updated."


@input_error
def show_phone(args: list[str], book: AddressBook):
    """
    Show a contact's phone numbers by name.
    """

    (name,) = args

    record = book.find(name)
    if record is None:
        return "Contact does not exist."

    return record.phones_str


def show_all(book: AddressBook) -> str:
    """
    Display all records in the address book.
    """
    results = []
    for record in book.data.values():
        phone = record.phones_str
        result = f"{record.name} {phone}"
        results.append(result)
    return "\n".join(results)


@input_error
def add_birthday(args: list[str], book: AddressBook) -> str:
    """
    Add a birthday to an existing contact.
    """
    name, birthday, *_ = args

    record = book.find(name)
    if record is None:
        return "Record with that name doesn't exist."

    record.add_birthday(birthday)
    return "Birthday is added."


@input_error
def show_birthday(args: list[str], book: AddressBook) -> str:
    """
    Show the birthday of a contact.
    """
    name, *_ = args

    record = book.find(name)
    if record is None:
        return "Record with that name doesn't exist."

    if record.birthday is None:
        return "A birthday for this contact is not set."

    return record.birthday.strftime("%d.%m.%Y")


def birthdays(book: AddressBook) -> str:
    """
    Show upcoming birthdays within the next 7 days.
    """
    upcoming_birthdays = book.get_upcoming_birthdays()
    result = []

    for ubirthday in upcoming_birthdays:
        result.append(f"{ubirthday['name']} {ubirthday['congratulation_date']}\n")

    return "".join(result)
