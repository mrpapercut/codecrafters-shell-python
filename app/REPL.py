import os
import sys


class REPL:
    isRunning = False
    builtin_commands = ['exit', 'echo', 'type']

    def __init__(self):
        self.isRunning = True


    def start_loop(self):
        while self.isRunning:
            sys.stdout.write("$ ")

            inp = input()

            command, *args = inp.split(" ", 1)

            if command == '':
                continue

            if not self.is_builtin_command(command):
                self.write_response('{}: command not found'.format(command))
            else:
                self.handle_command(command, args)


    def is_builtin_command(self, command: str):
        if command in self.builtin_commands:
            return True;

        return False


    def handle_command(self, command: str, args: list[str]):
        if command == 'exit':
            self.isRunning = False
        elif command == 'echo':
            self.write_response(' '.join(args))
        elif command == 'type':
            self.handle_type(args)


    def write_response(self, message: str):
        print(message)


    def get_execution_paths(self):
        path = os.environ['PATH']
        return path.split(os.pathsep)


    def handle_type(self, args: list[str]):
        if len(args) == 0:
            return

        if self.is_builtin_command(args[0]):
            self.write_response('{} is a shell builtin'.format(args[0]))
            return

        execution_paths = self.get_execution_paths()
        for path in execution_paths:
            full_path = os.sep.join([path, args[0]])

            if os.access(full_path, os.F_OK | os.X_OK):
                self.write_response('{} is {}'.format(args[0], full_path))
                return

        self.write_response('{}: not found'.format(args[0]))
