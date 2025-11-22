# La "w" significa Write (Escribir). Si usas "a" es Append (Agregar al final)
with open("archivo.txt", "a") as f:
    f.write("Hola! Esto lo escribió Python")

print("¡Archivo creado!")