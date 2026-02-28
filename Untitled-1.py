print("Kalkulator i thjeshte")
print("Zgjedh nje veprim:")
print("1.Mbledhje  (+)")
print("2. Zbritje (-)")
print("3. Shumzime (*)")
print("4. Pjestime (/)")

# Merr zgjedhjen nga perdoruesi 
zgjedhja = input("Shkruaj numrin :")

# Merr dy numra
num1 = float(input("Shkruaj numrin e pare:  "))
num2 = float(input("Shkruaj numrin e dyte:  "))

# Kontrollo veprimin
if zgjedhja =="1":
    print("Rezultati eshte:", num1 + num2)
elif zgjedhja == "2":
    print("Rezultati eshte:", num1 - num2) 
elif zgjedhja == "3":       
    print("Rezultati eshte:", num1 * num2) 
elif zgjedhja == "4":
    if num2 !=0:
        print("Rezultati eshte:", num1 / num2)
    else:
        print("Nuk mund te pjestosh me zero!")
else:
     print("Zgjedhje e pavlefshme!") 