from app.REPL import REPL

isRunning = False

def main():
    repl = REPL()
    repl.start_loop()


if __name__ == "__main__":
    main()
