TR = int(input("Enter any number of your choice as the top right of your matrix: "))
TM = int(input("Enter any number of your choice as the top middle of your matrix: "))
TL = int(input("Enter any number of your choice as the top left of your matrix: "))
MR = int(input("Enter any number of your choice as the middle right of your matrix: "))
C = int(input("Enter any number of your choice as the centre of your matrix: "))
ML = int(input("Enter any number of your choice as the middle left of your matrix: "))
BR = int(input("Enter any number of your choice as the bottom right of your matrix: "))
BM = int(input("Enter any number of your choice as the bottom middle of your matrix: "))
BL = int(input("Enter any number of your choice as the bottom left of your matrix: "))
matrix = [[TR,TM,TL],[MR,C,ML],[BR,BM,BL]]
largest = max(TR, TM, TL, MR, C, ML, BR, BM, BL)
print("Largest element in the matrix is:", largest)
if largest == TR:
    print("Position: (0,0)")
elif largest == TM:
    print("Position: (0,1)")
elif largest == TL:
    print("Position: (0,2)")
elif largest == MR:
    print("Position: (1,0)")
elif largest == C:
    print("Position: (1,1)")
elif largest == ML:
    print("Position: (1,2)")
elif largest == BR:
    print("Position: (2,0)")
elif largest == BM:
    print("Position: (2,1)")
else:
    print("Position: (2,2)")