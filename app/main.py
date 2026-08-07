import shlex
import sys

from app.REPL import REPL

def main():
    repl = REPL()

    if len(sys.argv) == 1:
        repl.start_loop()
    else:
        command, *args = sys.argv[1:]
        repl.process_command(command, args)


if __name__ == "__main__":
    main()
