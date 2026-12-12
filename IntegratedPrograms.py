from SystemVariables import SystemVariables
from Video import Video
import broadcasting_script
from os import system
class IntegratedPrograms:
    @staticmethod
    def dir(args):
        try:
            for item in SystemVariables.path.iterdir():
                print(item.name)
            return 0
        except Exception as e:
            print("ERROR:", e)
            return 1

    @staticmethod
    def cls(args):
        print("\n" * 128)
        return 0

    @staticmethod
    def ver(args):
        print(f"Sistema Semicontenerizado de Control de Emisión (SSCE) v{SystemVariables.mayorversion}.{SystemVariables.minorversion}\n\nDesarrollado por el Laboratorio Tecnológico de Sevilla-Norte. Este software es libre (GPLv3) y se proporciona sin garantía de ningún tipo.\n")
        return 0

    @staticmethod
    def echo(args):
        print("".join(args))
        return 0


    @staticmethod
    def cd(args):
        try:
            if args == "..":
                SystemVariables.path = SystemVariables.path.parent
            else:
                SystemVariables.path = (SystemVariables.path / args).resolve()

            return 0
        except Exception as e:
            print("ERROR:", e)
            return 1
        
    
    @staticmethod
    def pause(args):
        input("Press ENTER to continue...")
        return 0 

    @staticmethod
    def dvideo(args):
        from pathlib import Path
        schedule = Path("./tvschedule")

        if not args.strip():
            files = sorted(schedule.glob("*.mp4"))
            if not files:
                print("No videos found in tvschedule/")
                return 1
            for f in files:
                print(f"Dividing: {f.name}")
                Video(f).divide()
            return 0

        video_path = SystemVariables.path / args
        if not video_path.is_file():
            print("ERROR: File not found")
            return 1

        try:
            Video(video_path).divide()
            return 0
        except Exception as e:
            print("ERROR:", e)
            return 1
        
    @staticmethod
    def broadcast(args):

        try:
            broadcasting_script.main()
            return 0
        except Exception as e:
            print("ERROR:", e)
            return 1

    @staticmethod
    def bconce(args):

        try:
            broadcasting_script.play_once()
            return 0
        except Exception as e:
            print("ERROR:", e)
            return 1
        
    @staticmethod
    def serverstart(args):
        try:
            system("python3 -m http.server 8080")
        except Exception as e:
            print("ERROR:", e)
            return 1
    
    @staticmethod
    def cat(args):
        try:
            with open(args, "r") as file:
                print(file.read())
            return 0
        except:
            print("ERROR")
            return 1