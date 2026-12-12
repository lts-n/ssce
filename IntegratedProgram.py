from SystemVariables import SystemVariables
from IntegratedPrograms import IntegratedPrograms

class IntegratedProgram:
    def __init__(self, name, function):
        self.name = name
        self.function = function
        SystemVariables.add(self)

    def exec(self, args):
        try:
            return self.function(args)
        except Exception as e:
            print("ERROR:", e)
            return 1

dir = IntegratedProgram("dir", IntegratedPrograms.dir)
ls = IntegratedProgram("ls", IntegratedPrograms.dir)
clear = IntegratedProgram("clear", IntegratedPrograms.cls)
cls = IntegratedProgram("cls", IntegratedPrograms.cls)
ver = IntegratedProgram("ver", IntegratedPrograms.ver)
echo = IntegratedProgram("echo", IntegratedPrograms.echo)
cd = IntegratedProgram("cd", IntegratedPrograms.cd)
pause = IntegratedProgram("pause", IntegratedPrograms.pause)
cat = IntegratedProgram("cat", IntegratedPrograms.cat)
exitcom = IntegratedProgram("exit", exit)
dvideo = IntegratedProgram("dvideo", IntegratedPrograms.dvideo)
broadcast = IntegratedProgram("broadcast", IntegratedPrograms.broadcast)
bconce = IntegratedProgram("bconce", IntegratedPrograms.bconce)
serverstart = IntegratedProgram("serverstart", IntegratedPrograms.serverstart)