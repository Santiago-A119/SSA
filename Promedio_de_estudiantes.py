print("Sistema para calcular el promedio de un estudiante")

name = input("Coloca tu nombre: ")
mate = float(input("Cual fue tu promedio en matematicas? : "))
info = float(input("Cual fue tu promedio en informatica? : "))
sociales = float(input("Cual fue tu nota en Sociales? : "))

resultado = (mate + info + sociales) / 3
resultado = int(resultado)
        
if resultado >= 6:
        print('Felicidades ' + name + ' "aprobaste" con un promedio de ', resultado)
else:
        print('mala suerte ,' + name + '"no aprobaste" el semestre', resultado)

#if resultado <= 6:
#        print('mala suerte ,' + name + '"no aprobaste" el semestre', resultado)
