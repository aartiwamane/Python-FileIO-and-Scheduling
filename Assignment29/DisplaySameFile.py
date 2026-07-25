import sys

def compare_file_content(file1,file2):

    print("-"*55)
    print(f"Code for comparing the content from two files")
    print("-"*55)

    try:
        fobj = open(file1,"r")
        
        Data = fobj.read()
        
        fobj2 = open(file2,"r")
        
        Data2 = fobj2.read()
        
        if (Data == Data2):
            return True
        
        else:
            return False
        
    except FileNotFoundError:
        print(f"Error : File not found")

def main():
    filename1 = sys.argv[1]
    filename2 = sys.argv[2]

    ret = compare_file_content(filename1,filename2)

    if ret:
        print(f"Success")
    else:
        print(f"Failure")
    
if __name__ == "__main__":
    main()