import schedule
import time

def Display():
    print(f"Namaskar .. ")

def main():
    print("-"*45)
    print(f"Program to display a statement at 09:00 am everyday")
    print("-"*45)

    schedule.every().day.at("09:00").do(Display)

    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()