import schedule
import os
import datetime
import sys
import time

def DirectoryScan(DirectoryPath):

    print(f"Directory name: {DirectoryPath}")

    sub_folder = 0
    file = 0

    for FolderName, Subfolder, filename in os.walk(DirectoryPath):
        for subf in Subfolder:
            sub_folder = sub_folder+1

        for fname in filename:
            file = file+1

    print(f"Total Number of Subfolders in a directory : {sub_folder}")
    print(f"Total Number of files in a directory : {file}")

    print(f"scan time : {datetime.datetime.now()}")

def main():
    DirectoryName = sys.argv[1]

    schedule.every(1).minute.do(DirectoryScan,DirectoryName)

    while True:
        schedule.run_pending()
        time.sleep(10)

if __name__ == "__main__":
    main()