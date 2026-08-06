import sys

isRunning = False

def main():
    global isRunning
    isRunning = True

    while isRunning:
        sys.stdout.write("$ ")

        inp = input()

        command, *args = inp.split(" ", 1)

        if command == '':
            continue

        if not command_valid(command):
            write_response('{}: command not found'.format(command))
        else:
            handle_command(command, args)


def command_valid(command: str):
    valid_commands = ['exit', 'echo', 'type']

    if command in valid_commands:
        return True;

    return False


def handle_command(command: str, args: list[str]):
    if command == 'exit':
        global isRunning
        isRunning = False
    elif command == 'echo':
        write_response(' '.join(args))
    elif command == 'type':
        if command_valid(args[0]):
            write_response('{} is a shell builtin'.format(args[0]))
        else:
            write_response('{}: not found'.format(args[0]))


def write_response(message: str):
    print(message)


if __name__ == "__main__":
    main()
