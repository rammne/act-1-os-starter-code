import os
import sys

def main():
    while True:
        try:
            cmd = input("py-sh> ").strip()
            if not cmd:
                continue
            
            args = cmd.split()
            
            # TODO 1: Call the system call to create a child process
            pid = None 

            if pid < 0:
                print("py-sh: fork failed", file=sys.stderr)
            elif pid == 0:
                # TODO 2: In the child process, execute the binary with arguments
                # TODO 3: Handle FileNotFoundError and PermissionError
                # TODO 4: Ensure the child NEVER falls through to the loop
                pass
            else:
                # Parent process execution path
                pass

        except (EOFError, KeyboardInterrupt):
            print("\nExiting shell...")
            break

if __name__ == "__main__":
    main()