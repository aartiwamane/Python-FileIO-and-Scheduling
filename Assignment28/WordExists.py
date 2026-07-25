import sys

def find_word_exists(file_name,data):
    print("-"*40)
    print(f"Code for searching the word from a file")
    print("-"*40)
    
    try:

        fobj = open(file_name,"r")

        contents = fobj.read()

        word = contents.split()

        if(data in word):
            print(f"{data} found in {file_name}")

        else:
            print(f"{data} is not found in {file_name}")

        fobj.close()

    except FileNotFoundError:
        print(f"Error : File not found")

def main():
    filename = sys.argv[1]

    word = sys.argv[2]

    find_word_exists(filename,word)

if __name__ == "__main__":
    main()