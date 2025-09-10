print("asignacion:")
mensaje = "hello"
mensaje += " "
mensaje += "santiago"
print(mensaje)


print("cooncatenacion:")
mensaje = "hola"
espacio = " "
nombre = "santiago"
print(mensaje+espacio+nombre)


print("Busqueda:")
mensaje = "hello Santiago"
buscar_subcadena = mensaje.find("Santiago")
print(buscar_subcadena)


print("extraccion:")
mensaje = "hola santiago"
extraer_subcadena = mensaje[1:8]
print(extraer_subcadena)


print("comparacion:")
mensaje1 = "santiago"
mensaje2 = "agredo"
print(mensaje1 == mensaje2)