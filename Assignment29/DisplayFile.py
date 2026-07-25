import sys

def display_file(file_name):
    print("-"*40)
    print(f"Code for displaying the content from a file")
    print("-"*40)

    try:
        fobj = open(file_name,"r")
    
        Data = fobj.read()
    
        print(Data)
            
        fobj.close
    
    except FileNotFoundError as fobj:
        print("File is not present in current directory")

def main():

    filename = sys.argv[1]
  
    display_file(filename)

if __name__ == "__main__":
    main()