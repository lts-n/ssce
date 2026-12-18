from pathlib import Path

class SystemVariables:
    mayorversion = "1"
    minorversion = "2"
    paths = []
    path = Path("./")
    @classmethod
    def add(cls, prog):
        cls.paths.append(prog)