import schedule
import time

def Display():
    print("-"*60)
    print(f"Program to creat ea Log file after every 10 minutes with time")
    print("-"*60)

    timestamp = time.ctime()

    Logfilename ="Result%s.log"%(timestamp)
    Logfilename = Logfilename.replace(" ","_")
    Logfilename = Logfilename.replace(":","_")

    print(f"Log file created with name : {Logfilename}")
    fobj = open(Logfilename,"w")

    fobj.write(f"Log file created successfully.\n Creation Time : {timestamp}\n")

    fobj.write("-"*60)

def main():
    schedule.every(10).minutes.do(Display)

    while True:
        schedule.run_pending()
        time.sleep(60)

if __name__ == "__main__":
    main()