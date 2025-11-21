# estas son las variables con las que trabaja el codigo.
nombre = ""
precio = 0.0
cantidad = 0

# con la siguinte linea se controla que el nombre sea un string.
nombre = str(input("Ingrese el nombre del producto: "))

# en las siguiente se garantiza que el numero ingresado sea un float
# no menor ni igual a 0 ademas que no reciba letras.
while True:
    try:
        precio = float(input("Ingrese el precio unitario del producto: "))
        if precio > 0:
            break
        else:
            print("Error: el precio no puede ser 0 o negativo, intenta de nuevo.")
    except ValueError as e:
        print(f"Error {e}: la entrada no es un numero valido, intenta de nuevo.")

# en las siguiente se garantiza que el numero ingresado sea un int
# no menor ni igual a 0 ademas que no reciba letras.

while True:
    try:
        cantidad = int(input("Ingrese la cantidad del producto: "))
        if cantidad > 0:
            break
        else:
            print("Error: la cantidad no puede ser 0 o negativo, intenta de nuevo.")
    except ValueError as e:
        print(f"Error {e}: la entrada no es un numero valido, intenta de nuevo.")

# la siguiente linea de codigo calcula el costo o precio total del producto.
costo_total = precio * cantidad

# con las ultimas dos lineas mostramos la informacion almacenada en las variables
print(f"- El nombre del producto es: {nombre}\n - El precio del articulo por unidad es: {precio}\n - La cantidad del articulo es: {cantidad}")
print(f"- El costo total del producto es: {costo_total}")

# este programa recibe datos ingresados por el usuario de tipo: nombre de tipo str, precio de tipo float, cantidad de tipo int,
# controla errores en los inputs de cantidad y precio, se hace el calculo del costo total en la variable costo_total,
# por ultimo se muestra la informacion alamcenada en las variables por medio de print.