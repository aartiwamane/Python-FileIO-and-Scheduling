import schedule
import time

def displayMessage(data):
    print(data)

def main():
    print("_"*50)
    print(f"Program which accepts message and interval from user\n and prints the message after every interval")
    print("_"*50)
    
    message = input(f"Enter a message :")

    try:
        interval = int(input(f"Enter the time interval in seconds : "))

        if interval <= 0:
            print(f"Interval must be greater than zero")
            return

    except ValueError:
        print(f"Enter the valid intger value")
        return
    
    schedule.every(interval).seconds.do(displayMessage,message)

    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()