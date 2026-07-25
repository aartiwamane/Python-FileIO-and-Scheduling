import schedule
import time
import datetime 

def Display():

    fobj = open("Result.txt","a")

    fobj.write(f"Task Executed at : {datetime.datetime.now()}\n")
    

def main():
    print("-"*45)
    print(f"Program to display a statement in a separate file")
    print("-"*45)

    schedule.every(1).minutes.do(Display)

    while True:
        schedule.run_pending()
        time.sleep(5)

if __name__ == "__main__":
    main()