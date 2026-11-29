import sys

from loandesk.manager import load_manager
from loandesk.commands import execute_command

def parse_command(line):
    #split interactive command keeping quotation marks

    arguments = []
    current = ""
    inside_quotes = False

    for character in line:
        if character == '"':
            inside_quotes = not inside_quotes

        elif character.isspace() and not inside_quotes:
            if current:
                arguments.append(current)
                current =""
        else:
            current += character

    if inside_quotes:
        raise ValueError("Unclosed quotation marks!")

    if current:
        arguments.append(current)

    return arguments

def interactive_mode(manager):
    #run commands until user exit

    print("LoanDesk interactive mode. Type 'exit' to quit")

    while True:
        try:
            line = input("> ")

            arguments = parse_command(line)

            if not arguments:
                continue

            if arguments[0].strip().casefold() == "exit":
                if len(arguments) != 1:
                    raise ValueError("Exit does not accept arguments")

                manager.save_holdings()
                print("Holdings saved. Goodbye!")
                break

            result = execute_command(arguments, manager)
            print(result)

        except (ValueError, OSError) as error:
            print(f"Error: {error}")

        except (EOFError, KeyboardInterrupt):
            manager.save_holdings()
            print("\nHoldings saved. Goodbye!")
            break

def main():
    try:
        manager = load_manager()
        arguments = sys.argv[1:]

        if arguments and arguments[0].strip().casefold() == "manage":

            if len(arguments) != 1:
                raise ValueError("Manage mode deos not accept extra arguments!")

            interactive_mode(manager)
        else:
            result = execute_command(arguments, manager)
            print(result)

        return 0
    
    except (ValueError, OSError, KeyError, TypeError) as error:
        print(f"Error: {error}")
        return 1


if __name__ == "__main__":
    sys.exit(main())

