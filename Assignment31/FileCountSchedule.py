import schedule 
import time
import sys
import os

def file_count(DirectoryPath):
    timestamp = time.ctime()
    Border = "-"*60

    fobj = open("FileCountLog.txt","w")

    fobj.write(Border+"\n")
    fobj.write(f"Directory Name is : {DirectoryPath}\n")
    fobj.write(Border+"\n")

    file = 0
    for FolderName, SubFolder, FileName in os.walk(DirectoryPath):
        for fname in FileName:
            file = file+1

    fobj.write(f"Total Files from directory are : {file}\n")
    fobj.write(f"Date and Time are : {timestamp}\n")

    fobj.write(Border)

    fobj.close()

def main():
    Border = "-"*70

    print(Border)
    print(f"Program to Count the number of files from directory after every 10 minutes")
    print(Border)

    directoryname = sys.argv[1]

    schedule.every(5).minutes.do(file_count, directoryname)

    while True:
        schedule.run_pending()
        time.sleep(3)

if __name__ == "__main__":
    main()