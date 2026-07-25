import sys
import schedule 
import time

def ReadFile(FileName):
    Border = "-"*50
    try:

        fobj = open(FileName,"r")

        Data = fobj.read()

        if(len(Data) == 0):
            print(f"File is Empty")

        else:
            print(Border)
            print(f"File Contents are : ")
            print(Data)
            print(Border)
        fobj.close()

    except FileNotFoundError:
        print(f"Error : File Does not exists ")

    except PermissionError:
        print("Error: Permission denied.")

    except OSError:
        print("Error: File cannot be opened.")

def main():
    Border = "-"*60

    print(Border)
    print(f"Program to Read and Display Contents from specific file")
    print(Border)
    
    file_name = sys.argv[1]

    schedule.every(1).minute.do(ReadFile,file_name)

    while True:
        schedule.run_pending()
        time.sleep(5)

if __name__ == "__main__":
    main()