#seek(kuthe,kuthun)
#kuthun : 0/1/2
def main():
    try:
        fobj = open("Demo.txt","r")
        print("File gets Opened") #Creation of file

        fobj.seek(10,0)

        Data = fobj.read()

        print(Data)
        fobj.close()
        
    except FileNotFoundError as fobj :
        print("File is not present in current directory")

if __name__ == "__main__":
    main()