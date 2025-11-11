from datetime import datetime


class ValidationError(Exception):
    """
    Custom exception for validation errors in the address book system.
    """
    def __init__(self, field_type: str, message: str):
        self.field_type = field_type
        self.message = message
        super().__init__(f"{field_type} validation error: {message}")


class Field:
    """
    A generic field class to store a value.
    """

    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):
    """
    Field for storing contact name.
    """

    pass


class Phone(Field):
    """
    Field for storing and validating phone number.
    """

    def __init__(self, value: str):
        if not (value.isdigit() and len(value) == 10):
            raise ValidationError(
                "Phone", "Phone number must be exactly 10 digits (XXXXXXXXXX)"
            )
        super().__init__(value)


class Birthday(Field):
    """
    Field for storing and validating birthday.
    """

    def __init__(self, value: str):
        try:
            super().__init__(datetime.strptime(value, "%d.%m.%Y"))
        except ValueError:
            raise ValidationError("Birthday", "Invalid date format. Use DD.MM.YYYY")
