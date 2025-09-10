print("=========")
print("Conversor")
print("=========\n")
print('Para convertir de numero a palabra selecciona "1"')
print('Para convertir de palabra a numero selecciona "2"\n')

opcion = int(input("Cual es tu opcion deseada? : "))

if opcion == 1 :
    print("\nPerfecto , ahora convertiremos de numero a palabra\n")
    opcion1 = int(input("Escoge el numero que quieres convertir: "))
    if opcion1 == 1:
       print("El numero seleccionado es 'UNO'")
    elif opcion1 == 2:
       print("El numero seleccionado es 'DOS'")
    elif opcion1 == 3:
       print("El numero seleccionado es 'TRES'")
    else: 
       print("opcion no disponible.")  

#En caso de que el usuario coloque otra letra que no este registrada como mayusculas y 
# minusculas juntas se puede colocar la siguiente formula que nos ayudara a completar esto
# "variable.lower() PALABRA " y esto ayudara a que el programa convierta a minuscula todos los str 
# ejemplo : "variable.lower() cuatro " cada forma posible de escribir cuatro el programa lo leera 
elif opcion == 2:
    print("\nperfecto ahora convertiremos de numero a palabra  ")
    opcion2 = str(input("Escoge la palabra que quieras convertir a numero: "))
    if opcion2 == "UNO" or opcion2 == "uno":
       print("El numero seleccionado es '1'")
    elif opcion2 == "DOS" or opcion2 == "dos":
        print("el numero seleccionado es '2'")
    elif opcion2 == "TRES" or opcion2 == "tres":
       print("El numero seleccionado es '3'")
    else:
       print("opcion no disponible.")
   

else:
    print ("\nOpcion no disponible.")