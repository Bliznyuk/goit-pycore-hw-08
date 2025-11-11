from deps.address_book import AddressBook
from deps.command_funcs import (
    add_birthday,
    add_contact,
    birthdays,
    change_contact,
    parse_input,
    show_all,
    show_birthday,
    show_phone,
)
from deps.serialization import load_data, save_data


def main():
    """
    Entry point of the assistant bot.
    """
    book = load_data()
    print("Welcome to the assistant bot!")

    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Good bye!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, book))
        elif command == "change":
            print(change_contact(args, book))
        elif command == "phone":
            print(show_phone(args, book))
        elif command == "all":
            print(show_all(book))
        elif command == "add-birthday":
            print(add_birthday(args, book))
        elif command == "show-birthday":
            print(show_birthday(args, book))
        elif command == "birthdays":
            print(birthdays(book))
        else:
            print(
                """
                Invalid command. Available commands:
                hello
                add <name> <phone>
                change <name> <old_phone> <new_phone>
                phone <name>
                all
                add-birthday <name> <DD.MM.YYYY>
                show-birthday <name>
                birthdays
                close
                exit
                """.strip()
            )

    save_data(book)


if __name__ == "__main__":
    main()
