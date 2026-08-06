import sys

isRunning = False

def main():
    global isRunning
    isRunning = True

    while isRunning:
        sys.stdout.write("$ ")

        command = input()

        if command == '':
            continue

        if not command_valid(command):
            write_response('{}: command not found\n'.format(command))
        else:
            handle_command(command)


def command_valid(command: str):
    valid_commands = ['exit']

    if command in valid_commands:
        return True;

    return False


def handle_command(command: str):
    if command == 'exit':
        global isRunning
        isRunning = False


def write_response(message: str):
    sys.stdout.write(message)


if __name__ == "__main__":
    main()
