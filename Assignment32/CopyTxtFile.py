import schedule
import sys
import time
import os
import datetime
import shutil

def copy_txt_files(SourceDir,DesDir):
    timestamp  = datetime.datetime.now()

    Border = "-"*50
    fobj = open("CopyLog.txt","w")

    fobj.write(Border)
    fobj.write(f"coying the file at : {timestamp}\n")
    fobj.write(Border)

    for Folder, Subfolder, FileName in os.walk(SourceDir):
        for fname in FileName:
            if fname.endswith(".txt"):

                SourceFile = os.path.join(Folder,fname)
                Destfile = os.path.join(DesDir,fname)

                try:

                    shutil.copy(SourceFile,Destfile)

                    fobj.write(f"Data Copied\n")

                except Exception as eobj:
                    fobj.write(f"Failed : {fname}\n")
                    fobj.write(f"Reason : {eobj}\n")
def main():
    Border = "-"*75

    print(Border)
    print(f"Program to Copy .txt files from Source Directory to Destination Directory")
    print(Border)

    Source = sys.argv[1]
    Destination = sys.argv[2]

    Ret = os.path.isdir(Source)

    if Ret == False:
        print(f"Source Directory does not exists")
        return

    ret = os.path.isdir(Destination)

    if ret == False:
        print(f"Destination Directory does not exists")
        return

    schedule.every(10).minutes.do(copy_txt_files,Source,Destination)

    while True:
        schedule.run_pending()
        time.sleep(1)


if __name__ == "__main__":
    main()