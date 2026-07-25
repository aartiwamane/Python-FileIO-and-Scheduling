import schedule
import time

def Display():
    print(f"Coding kar ...")

def main():
    print("-"*45)
    print(f"Program to display a statement after every 30 minutes")
    print("-"*45)

    schedule.every(30).minutes.do(Display)

    while True:
        schedule.run_pending()
        time.sleep(60)

if __name__ == "__main__":
    main()