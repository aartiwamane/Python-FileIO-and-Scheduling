import sys


def copy_file_content(file_name):

    print("-"*50)
    print(f"Code for copying the content from one file to another")
    print("-"*50)

    try:
        fobj = open(file_name,"r")

        data = fobj.read()

        fobj1 = open("Demo.txt","w")

        fobj1.write(data)

        print(f"Contents are successfully copied from {file_name} to Demo.txt;\nKindly check in a folder.")
        

    except FileNotFoundError:
        print(f"Error : file not found")

def main():
   
    filename = sys.argv[1]

    copy_file_content(filename)


if __name__ == "__main__":
    main()