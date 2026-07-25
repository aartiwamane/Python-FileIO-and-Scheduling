import sys

def count_freq(file_name,element):

    print("-"*50)
    print(f"Program for displaying occurance of a word in a file")
    print("-"*50)

    try:

        fobj = open(file_name,"r")

        data = fobj.read()

        word = data.split()

        count = 0
        for occur in word:
            if (occur == element):
                count = count+1
        return count

        fobj.close()

    except FileNotFoundError:
        print(f"Erro : file not found")
    
def main():
    filename = sys.argv[1]

    word = sys.argv[2]

    ret = count_freq(filename,word)

    print(f"Frequency of {word} is a {filename} is : {ret}")

if __name__ == "__main__":
    main()