import sys


def main():
    while True:
        sys.stdout.write("$ ")

        command = input()

        if not command_valid(command):
            write_response('{}: command not found\n'.format(command))

def command_valid(command: str):
    return False

def write_response(message: str):
    sys.stdout.write(message)

if __name__ == "__main__":
    main()
