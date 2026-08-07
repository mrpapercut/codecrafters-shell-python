import os
import subprocess
import sys


class REPL:
    isRunning = False
    builtin_commands = ['exit', 'echo', 'type']

    def __init__(self) -> None:
        self.isRunning = True


    def start_loop(self) -> None:
        while self.isRunning:
            sys.stdout.write("$ ")

            inp = input()

            command, *args = inp.split(" ", 1)

            if command == '':
                continue

            if self.is_builtin_command(command):
                self.handle_builtin_command(command, args)
            elif self.is_executable(command):
                self.handle_executable(command, args)
            else:
                self.write_response('{}: command not found'.format(command))


    def write_response(self, message: str) -> None:
        print(message)


    def is_builtin_command(self, command: str) -> bool:
        if command in self.builtin_commands:
            return True;

        return False


    def handle_builtin_command(self, command: str, args: list[str]) -> None:
        if command == 'exit':
            self.isRunning = False
        elif command == 'echo':
            self.write_response(' '.join(args))
        elif command == 'type':
            self.handle_type(args)


    def get_execution_paths(self) -> list[str]:
        return os.environ['PATH'].split(os.pathsep)


    def get_executable_path(self, command: str) -> str:
        execution_paths = self.get_execution_paths()
        for path in execution_paths:
            full_path = os.sep.join([path, command])

            if os.name == 'nt' and not full_path.endswith('.exe'):
                full_path = full_path + '.exe'

            if os.access(full_path, os.F_OK | os.X_OK):
                return full_path

        return ''


    def is_executable(self, command: str) -> bool:
        executable_path = self.get_executable_path(command)

        return executable_path != ''


    def handle_executable(self, command: str, args: list[str]) -> None:
        executable_path = self.get_executable_path(command)

        process = subprocess.run([executable_path, *args], encoding='utf8', capture_output=True)

        self.write_response(str(process.stdout))


    def handle_type(self, args: list[str]) -> None:
        if len(args) == 0:
            return

        if self.is_builtin_command(args[0]):
            self.write_response('{} is a shell builtin'.format(args[0]))
            return

        executable_path = self.get_executable_path(args[0])
        if executable_path == '':
            self.write_response('{}: not found'.format(args[0]))
            return

        self.write_response('{} is {}'.format(args[0], executable_path))
