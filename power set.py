import math;

def printPowerSet(set, Setsize):
    Powersetsize = (int) (math.pow(2, Setsize))
    outer = 0
    inner = 0
    for outer in range (0,Powersetsize):
        for inner in range (0, Setsize):
            if((outer & (1 << inner)) > 0):
                print(set[inner], end = "")
        print("")
        
size = int(input("Insert array size: "))
set = []
for i in range(0,size):
    n = int(input("Write array number here: "))
    set.append(n)

printPowerSet(set, len(set))
