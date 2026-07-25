import sys
import os

def count_lines_file(file_name):


    try:
        fobj = open(file_name,"r")

        count = 0
        for lines in fobj:
            count = count+1

        print("-"*40)
        print(f"Number of Lines from file : {count}")
        print("-"*40)
        
    except FileNotFoundError:
        print(f"Error : File not found ")
    
def main():
    filename = sys.argv[1]

    count_lines_file(filename)

if __name__ == "__main__":
    main()