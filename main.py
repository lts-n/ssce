from Command import Command
from SystemVariables import SystemVariables
from IntegratedProgram import IntegratedProgram
def main():
    Command("ver", "")
    print([p.name for p in SystemVariables.paths])
    
    while True:
        
        com = input(f"{SystemVariables.path} > ").strip()
        if not com:
            continue
        parts = com.split(" ", 1)
        cmd = parts[0]
        args = parts[1] if len(parts) > 1 else ""
        Command(cmd, args)
if __name__ == "__main__":
    main()