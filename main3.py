#create a function to check a no is even or odd


def evenodd (no):
    if no % 2==0:
        print("no is even ===", no)
    else:
        print("no is odd ====", no)

n=int(input("enter no to check even or odd "))
evenodd(n)