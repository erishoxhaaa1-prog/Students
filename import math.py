import math
print("Po zgjedhim ekuacionin kuadratik x=(-b+-sqrt(b*b-4*a*c))/2*a")
a = eval(input("Ju lutem shenoni vleren e numrit a: "))
b = eval(input("Ju lutem shenoni vleren e numrit b: "))
c = eval(input("Ju lutem shenoni vleren e numrit c: "))
rrenja = b*b-4*a*c
if rrenja >=0:
    rez1 = (-b+math.sqrt(rrenja))/(2*a)
    rez2 = (-b-math.sqrt(rrenja))/(2*a)
    print("Rezultati eshte: ", rez1 , rez2)
else:
    print("Nuk mund te llogaritet rrenja negative")