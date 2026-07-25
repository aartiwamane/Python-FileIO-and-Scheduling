import sys

def display_lines(file_name):

    try:

        fobj = open(file_name,"r")

        for line in fobj:
            print(line, end="")

        fobj.close()

    except FileNotFoundError:
        print(f"Error : File not found")

def main():
    filename = sys.argv[1]

    display_lines(filename)

if __name__ == "__main__":
    main()