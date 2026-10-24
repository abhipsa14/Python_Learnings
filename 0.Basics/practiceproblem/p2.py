# import tkinter as tk
# root=tk.Tk()
# root.title("ith value finding.")


class ValueNotExcepted(Exception):
   pass

try:
    n=int(input("Enter a number:"))
    i=int(input("Enter the ith:"))
    if(len(bin(n))<len(bin(i))):
        raise ValueNotExcepted("The ith entered is out of bound")
    else:
        if(n&(1<<i)):
           print("The ith position is set.")
        else:
            print("The ith position is not set.")
except ValueNotExcepted:
    print("ith position is not applicable.")
except ValueError:
    print("Alphabet and special characters not allowed.")

