import time
import schedule

def lunch():
    print(f"Lunch  Time")

def wrap_up():
    print(f"Wrap-up Work")

def main():
    print("-"*55)
    print(f"Program to display a lunch time and wrap-up time every day")
    print("-"*55)

    schedule.every().day.at("13:00").do(lunch)

    schedule.every().day.at("18:00").do(wrap_up)

    while True:
        schedule.run_pending()
        time.sleep(5)

if __name__ == "__main__":
    main()
