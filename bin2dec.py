# Type of Conversion

print("[1]Binary to Decimal\n[2]Decimal to Binary")
x = int(input("Select: "))

# Functions

def bin2dec():
    binr = (input("Enter Binary Number: "))
    dec = int(binr, 2)
    print("Decimal:", dec)

def dec2bin():
    dec = (input("Enter Decimal Number: "))
    binr = bin(int(dec))
    binr = binr.replace("0b","")
    print("Binary:", binr)

# Output

if x == 1:
    bin2dec()

elif x == 2:
    dec2bin()

else:
    print("Please select a valid option")

