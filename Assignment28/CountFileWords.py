import sys

def count_file_words(file_name):

    try:

        fobj = open(file_name,"r")

        Data = fobj.read()

        words = Data.split()
        
        print("-"*40)
        print(f"Number of words : {len(words)}")
        print("-"*40)
        
        fobj.close()

    except FileNotFoundError:
        print(f"Erorr : File not found")

def main():
    filename = sys.argv[1]

    count_file_words(filename)


if __name__ == "__main__":
    main()