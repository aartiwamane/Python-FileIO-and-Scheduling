import sys

def copy_file(file_name):
    print("-"*50)
    print(f"Code for copying the content from one file to another file")
    print("-"*50)

    try:
        fobj = open(file_name,"r")

        data = fobj.read()

        fobj1 = open("copy.py","w")

        fobj1.write(data)

        print(f"Contents are succesfully copied in copy.py file")

    except FileNotFoundError:
        print("Error : File Not Found")

def main():
    filename = sys.argv[1]

    copy_file(filename)

if __name__ == "__main__":
    main()