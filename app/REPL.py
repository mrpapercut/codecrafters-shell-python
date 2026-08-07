import os
from pathlib import Path
import re
import shlex
import subprocess
import sys


class REPL:
    isRunning: bool = False
    builtin_commands: list[str] = ['exit', 'echo', 'type', 'pwd', 'cd']

    history_commands: list[str] = []
    history_paths: list[str] = []

    def __init__(self) -> None:
        self.history_paths.append(os.path.abspath(os.curdir))

        pass


    def start_loop(self) -> None:
        self.isRunning = True
        while self.isRunning:
            sys.stdout.write("$ ")

            inp = input()

            command, *args = shlex.split(inp, posix=False)

            if command == '':
                continue

            self.process_command(command, args)


    def write_response(self, message: str) -> None:
        print(message)


    def write_raw(self, message: str) -> None:
        sys.stdout.write(message)


    def process_command(self, command: str, args: list[str]) -> None:
        if self.is_builtin_command(command):
            self.handle_builtin_command(command, args)
        elif self.is_executable(command):
            self.handle_executable(command, args)
        else:
            self.write_response('{}: command not found'.format(command))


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
        elif command == 'pwd':
            self.write_response(self.history_paths[len(self.history_paths) - 1])
        elif command == 'cd':
            self.handle_change_directory(args)


    def get_current_directory(self) -> str:
        return self.history_paths[len(self.history_paths) - 1]


    def get_execution_paths(self) -> list[str]:
        return [self.get_current_directory(), *os.environ['PATH'].split(os.pathsep)]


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
        full_command = [command, *args]

        process = subprocess.run(full_command, encoding='utf8', capture_output=True)

        self.write_raw(str(process.stdout))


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


    def handle_change_directory(self, args: list[str]) -> None:
        if len(args) == 0 or args[0] == '~':
            self.history_paths.append(str(Path.home()))
            return

        argpath: Path
        if args[0].startswith('/') or re.search('^[a-zA-Z]:', args[0]) is not None:
            argpath = Path(args[0]).resolve()
        else:
            argpath = Path(self.get_current_directory(), args[0]).resolve()

        if not os.path.isdir(argpath):
            self.write_response('cd: {}: No such file or directory'.format(argpath))
            return

        self.history_paths.append(str(argpath))
