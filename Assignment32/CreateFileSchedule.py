import schedule
import time
import datetime

def create_file():

    timestamp = time.ctime()
    current = datetime.datetime.now()

    timestamp = timestamp.replace(" ","_")
    timestamp = timestamp.replace(":","_")

    filename = "File%s.log"%(timestamp)
    fobj = open(filename,"w")

    fobj.write("File Name is : "+filename+"\n")
    fobj.write("Creation Date : "+str(current.date())+"\n")
    fobj.write("Creation Time : "+str(current.time()))
    
    fobj.close()

def main():
    Border = "-"*60

    print(Border)
    print(f"Program to create a file periodically with created date and time")
    print(Border)

    schedule.every(1).minute.do(create_file)

    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()