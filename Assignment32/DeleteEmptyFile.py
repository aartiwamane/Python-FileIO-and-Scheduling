import schedule
import time
import sys
import os


def DirectoryScanner(DirectoryPath):
    Border = "-"*50

    timestamp = time.ctime()

    Logfile = "Result%s.log"%(timestamp)
    Logfile = Logfile.replace(" ","_")
    Logfile = Logfile.replace(":","_")

    ret = False

    ret = os.path.exists(DirectoryPath)

    if(ret == False):
        print(f"Error : There is no such file or Directory with name {DirectoryPath}")
        return

    ret = os.path.isdir(DirectoryPath)

    if(ret == False):
        print(f"Error : There is no such file or directory with name {DirectoryPath}")

    print(f"Log file created with with name : {Logfile}\n")

    fobj = open(Logfile,"w")

    fobj.write(Border+"\n")
    fobj.write("Automation Script for deleting empty files : \n")
    fobj.write(Border+"\n")

    fobj.write("File from the directory are : \n")
    fobj.write(Border+"\n")

    total_files = 0
    empty_files = 0

    for Folder, Subfolder, Filename in os.walk(DirectoryPath):
        for fname in Filename:
            total_files = total_files+1

            fname = os.path.join(Folder,fname)

            fobj.write(f"{fname} : {os.path.getsize(fname)}bytes \n")

            if (os.path.getsize(fname) == 0):
                empty_files = empty_files+1
                os.remove(fname)

    fobj.write(Border+"\n")
    fobj.write(f"Total Files Scanned : {total_files}\n")
    fobj.write(f"Total empty files Scanned : {empty_files}\n")

    fobj.write(Border+"\n")
    fobj.write(f"Log file created at : {timestamp}\n")
    fobj.write(Border)

    fobj.close()

def main():
    Border = "-"*50

    print(Border)
    print("Script for deleting empty files from directory")
    print(Border)

    if (len(sys.argv) == 2):
        if(sys.argv[1] == "--h" or sys.argv[1] == "--H"):
            print("This automation script is used to travel the directory")
            print("Better usage please check --u flag")

        elif(sys.argv[1] == "--u" or sys.argv[1]=="U"):
            print("Please execute the script as ")
            print("Pyhton fileName.py DirectoryName")
            print("Directory name should be absolute path")

        else:
            schedule.every(1).minute.do(DirectoryScanner,sys.argv[1])

            while True:
                schedule.run_pending()
                time.sleep(2)
    else:
        print(f"Invalid Number of Arguments")
        print("Please use --h or --u for more informatoin")

    print(Border)
    print("Thank you for using Script")
    print(Border)

if __name__ == "__main__":
    main()