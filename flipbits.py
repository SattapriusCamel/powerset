def bits(x,y):
    flips = 0
    while(x > 0 or y > 0):
        t1 = (x & 1)
        t2 = (y & 1)
        if (t1!=t2):
            flips += 1
        x >>= 1
        y >>= 1
    return flips

x = int(input("Enter x here:"))
y = int(input("Enter y here:"))

print("Number of flips needed: ", bits(x,y))