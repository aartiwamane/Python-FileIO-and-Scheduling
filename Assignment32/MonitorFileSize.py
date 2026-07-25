import os
import sys
import schedule
import time
import datetime

def count_file_size(DirectoryPath, target_file):
    Border = "-"*60
    
    timestamp = datetime.datetime.now()

    
    fobj = open("FileSizeLogs.txt","w")

    fobj.write(Border+"\n")
    fobj.write("Inside Log for Monitoring File size \n")
    fobj.write(Border+"\n")

    print(f"Log File created...")
    for Folder, Subfolder, FileName in os.walk(DirectoryPath):
        for fname in FileName:

            if(fname == target_file):
                full_path = os.path.join(Folder,fname)


                fobj.write(f"file name : {target_file}\n")
                fobj.write(f"Full path : {full_path}\n")
                fobj.write(f"File size : {os.path.getsize(full_path)}bytes \n")

                fobj.write(Border+"\n")
                fobj.write(f"Date of File Creation : {timestamp.date()}\n")

                fobj.write(f"Time of File creation : {timestamp.time()}\n")

                fobj.write(Border+"\n")

    fobj.close()

def main():

    Border = "-"*60

    print(Border)
    print(f"Program for Monitoring specified file size after a interval ")
    print(Border)

    DirectoryName = sys.argv[1]

    FileName = sys.argv[2]

    schedule.every(30).seconds.do(count_file_size,DirectoryName, FileName)

    while True:
        schedule.run_pending()
        time.sleep(2)


if __name__ == "__main__":
    main()