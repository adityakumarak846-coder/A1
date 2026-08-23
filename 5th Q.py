def Triangle_Check(A, B, C):
    if A < 90 and B < 90 and C < 90:
        return "Acute"
    elif A > 90 or B > 90 or C > 90:
        return "Obtuse"


A = int(input("enter a number"))
B = int(input("enter a number"))
C = int(input("enter a number")) 
if A < 90 and B < 90 and C < 90:
    print("Acute")
elif A > 90 or B > 90 or C > 90:
    print("Obtuse")    