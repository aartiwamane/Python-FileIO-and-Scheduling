import os

def main():
    if(os.path.exists("ABC.txt")):
        print(f"File is present in current directory..")
    else:
        print(f"File is not present in current directory")

if __name__ == "__main__":
    main()