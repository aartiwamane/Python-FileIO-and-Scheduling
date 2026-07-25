import time
import schedule

def monday():
    print(f"Start yoy weekly goal")

def Wednesday():
    print(f"Review your weekly progress")

def Friday():
    print(f"Weekly work Completed")

def main():
    schedule.every().monday.at("09:00").do(monday)

    schedule.every().wednesday.at("17:00").do(Wednesday)

    schedule.every().friday.at("18:00").do(Friday)

    while True:
        schedule.run_pending()
        time.sleep(2)


if __name__ == "__main__":
    main()