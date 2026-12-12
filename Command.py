from SystemVariables import SystemVariables
from subprocess import run
import sys
import shlex
from shutil import which

class Command:
    def __init__(self, program, args):
        found = False

        for prog in SystemVariables.paths:
            if program.lower() == prog.name.lower():   
                code = prog.exec(args)
                if code != 0:
                    print("ERROR")
                found = True
                break

        if not found:
            try:
                parsed_args = shlex.split(args)  # convierte string → lista

                path = which(program)
                if not path:
                    print(f"{program}: command not found")
                    return

                result = run(
                    [path] + parsed_args,
                    stderr=sys.stderr
                )

                if result.returncode != 0:
                    print("ERROR")

            except Exception as e:
                print("ERROR:", e)