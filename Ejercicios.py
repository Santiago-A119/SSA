print ("Vamos a colocar 3 numeros y veremos cual es el mayor : ")

a = int(input("Pimer numero : "))
b = int(input("Segundo numero: "))
c = int(input("Tercer numero : "))

if a > b and a > c:
    print(a)
elif b > c and b > a: 
    print(b)
else:
    print(c)