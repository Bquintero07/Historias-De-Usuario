inventories = []

def float_validation(quantity = 0):

    """
    Solicita repetidamente al usuario un valor numérico flotante válido.

    Funcionamiento
    --------------
    - Pide al usuario un valor mediante input().
    - Intenta convertirlo a float.
    - Acepta únicamente valores mayores que 0.
    - Si el usuario ingresa algo inválido (texto, negativo o 0), se vuelve a pedir.

    Parámetros
    ----------
    quantity : float, opcional
        Valor inicial, no afecta la operación; se solicita siempre un valor por input().

    Retorno
    --------
    float
        Un número flotante válido mayor que cero ingresado por el usuario.
    """

    while True:
        try:
            quantity = float(input("Ingrese el precio del producto: "))
            if quantity > 0:
                return quantity
            else:
                print("No se pueden usar 0 o valores negativos.\n")
        except ValueError:
            print("Ingrese un valor numerico flotante.\n")

def int_validation(price = 0):

    """
    Solicita repetidamente al usuario un valor numérico entero válido.

    Funcionamiento
    --------------
    - Pide al usuario un valor mediante input().
    - Intenta convertirlo a int.
    - Acepta únicamente enteros mayores o iguales a 0.
    - Si el usuario ingresa algo inválido (texto o número negativo), se vuelve a pedir.

    Parámetros
    ----------
    price : int, opcional
        Valor inicial, no afecta la operación; se solicita siempre un valor por input().

    Retorno
    --------
    int
        Un número entero válido mayor o igual a cero ingresado por el usuario.
    """

    while True:
        try:
            price = int(input("Ingrese la cantidad del producto: "))
            if price >= 0:
                return price
            else:
                print("No se pueden usar valores negativos.\n")
        except ValueError:
            print("Ingrese un valor numerico sea entero.\n")

def add_product(inventories, name, price, quantity):

    """
    Agrega un nuevo producto al inventario solicitando la información al usuario.

    Funcionamiento
    --------------
    - Solicita al usuario el nombre del producto.
    - Utiliza `float_validation()` para obtener un precio válido.
    - Utiliza `int_validation()` para obtener una cantidad válida.
    - Crea un diccionario con los datos ingresados y lo agrega a la lista `inventories`.
    - Muestra un mensaje confirmando que el producto fue registrado.

    Parámetros
    ----------
    inventories : list[dict]
        Lista de productos existente donde se añadirá el nuevo producto.

    name : str
        Valor inicial del nombre; no se usa directamente porque se vuelve a pedir por input().

    price : float
        Valor inicial del precio; no se usa directamente ya que se valida con `float_validation()`.

    quantity : int
        Valor inicial de la cantidad; no se usa directamente ya que se valida con `int_validation()`.

    Retorno
    --------
    list[dict]
        El inventario actualizado con el nuevo producto agregado.
    """

    print("Registro de producto: \n")
    
    try:
        name = input("\nIngrese el nombre del producto: ").capitalize()
        price = float_validation(price)
        quantity = int_validation(quantity)
    except ValueError:
        print("Error: la entrada no es valida, intenta de nuevo.\n")
    
    product = {"Name" : name, "Price" : price, "Quantity" : quantity}
    inventories.append(product)
    print("Producto guardado con exito.\n")
    return inventories

def show_inventory(inventories):

    """
    Muestra la lista de productos del inventario en formato legible.

    Funcionamiento
    --------------
    - Si el inventario contiene productos, imprime cada uno con su nombre, precio y cantidad.
    - Si está vacío, muestra un mensaje indicando que no hay productos registrados.

    Parámetros
    ----------
    inventories : list[dict]
        Lista de productos a mostrar. Cada elemento debe contener las claves:
        "Name", "Price" y "Quantity".

    Retorno
    --------
    None
        Esta función solo imprime información; no retorna ningún valor.
    """

    if len(inventories) != 0:
        print("\nEstos son los porductos en la lista: \n")
        for inventory in inventories:
            print(f'Nombre: {inventory["Name"]} | Precio: {inventory["Price"]} | Cantidad: {inventory["Quantity"]}')
        print("\n")
    else:
        print("\nNo hay ningun producto en el inventario.\n")

def search_product(inventories, name):

    """
    Busca un producto en el inventario según su nombre e imprime la información encontrada.

    Funcionamiento
    --------------
    - Solicita al usuario el nombre del producto que desea buscar.
    - Recorre la lista `inventories` comparando nombres sin distinguir mayúsculas/minúsculas.
    - Si encuentra el producto, muestra su nombre, precio y cantidad.
    - Si no existe en el inventario, informa al usuario.
    - Si el inventario está vacío, indica que no hay productos registrados.

    Parámetros
    ----------
    inventories : list[dict]
        Lista de productos donde se realizará la búsqueda. Cada diccionario debe contener:
        "Name", "Price" y "Quantity".

    name : str
        Valor inicial del nombre a buscar; no se usa directamente ya que el nombre se solicita
        nuevamente al usuario mediante input().

    Retorno
    --------
    None
        La función solo imprime resultados, no retorna ningún valor.
    """

    if len(inventories) != 0:
        name = input("\nIngrese el nombre del producto que desea buscar: ")
        for inventory in inventories:
            if inventory["Name"].lower() == name.lower():
                print("\nProducto encontrado: \n")
                print(f"Nombre: {inventory["Name"]} | Precio: {inventory["Price"]} | Cantidad: {inventory["Quantity"]}\n")
                break
        else:
            print(f"El producto {name} no existe en el inventario.\n")
    else:
        print("\nNo hay ningun producto en el inventario.\n")

def update_product(inventories, name, new_price = None, new_quantity = None):

    """
    Actualiza el precio y la cantidad de un producto existente en el inventario.

    Funcionamiento
    --------------
    - Solicita al usuario el nombre del producto a actualizar.
    - Busca el producto en el inventario sin distinguir mayúsculas/minúsculas.
    - Si existe:
        * Solicita un nuevo precio validado mediante `float_validation()`.
        * Solicita una nueva cantidad validada mediante `int_validation()`.
        * Actualiza los valores correspondientes.
        * Muestra los datos actualizados del producto.
    - Si no existe, informa al usuario.
    - Si el inventario está vacío, muestra un mensaje indicándolo.

    Parámetros
    ----------
    inventories : list[dict]
        Lista de productos donde se realizará la actualización.

    name : str
        Nombre inicial del producto. No se usa directamente ya que se vuelve a solicitar
        mediante input().

    new_price : float, opcional
        Precio inicial. Se ignora porque siempre se solicita y valida mediante input().

    new_quantity : int, opcional
        Cantidad inicial. También se ignora porque se solicita y valida mediante input().

    Retorno
    --------
    list[dict]
        El inventario actualizado después de modificar el producto.
    """

    if len(inventories) != 0:
        name = input("\nIngrese el nombre del producto que desea actualizar: ")
        for inventory in inventories:
            if inventory["Name"].lower() == name.lower():
                new_price = float_validation(new_price)
                if new_price:
                    inventory["Price"] = new_price
                new_quantity = int_validation(new_quantity)
                if new_quantity:
                    inventory["Quantity"] = new_quantity
                print("\nProducto actualizado: \n")
                print(f"Nombre: {inventory["Name"]} | Precio: {inventory["Price"]} | Cantidad: {inventory["Quantity"]}\n")
                break
        else:
            print(f"El producto {name} no existe en el inventario.\n")
        return inventories
    else:
        print("\nNo hay ningun producto para actulizar.\n")
    return inventories

def delete_product(inventories, name):

    """
    Elimina un producto del inventario después de confirmación del usuario.

    Funcionamiento
    --------------
    - Solicita al usuario el nombre del producto que desea eliminar.
    - Busca el producto sin distinguir mayúsculas/minúsculas.
    - Si existe:
        * Muestra el nombre del producto encontrado.
        * Solicita confirmación del usuario (Sí/No).
        * Si la respuesta es afirmativa, elimina el producto del inventario.
        * Si no, cancela la operación.
    - Si el producto no existe, informa al usuario.
    - Si el inventario está vacío, muestra un mensaje correspondiente.

    Parámetros
    ----------
    inventories : list[dict]
        Lista de productos donde se realizará la eliminación.

    name : str
        Nombre inicial del producto. No se usa directamente ya que se solicita
        nuevamente mediante input().

    Retorno
    --------
    list[dict]
        El inventario resultante después de eliminar (o no eliminar) el producto.
    """

    if len(inventories) != 0:
        name = input("\nIngrese el nombre del producto que desea eliminar: ")
        for inventory in inventories:
            if inventory["Name"].lower() == name.lower():
                print(f"\nvas a eliminar el producto {inventory["Name"]}")
                action = input("Esta seguro que quiere eliminar ese producto (Si o No)")
                if action.lower() == "Si".lower():
                    inventories.remove(inventory)
                    print("\nEl producto ha sido eliminado.\n")
                    break
                else:
                    print("\nEl producto no ha sido eliminado \nVolviendo al menu principal\n")
                    break
        else:
            print(f"El producto {name} no existe en el inventario.\n")
        return inventories
    else:
        print("\nNo hay ningun producto para eliminar.\n")
    return inventories

def calculate_statics(inventories):

    """
    Calcula y muestra estadísticas generales del inventario.

    Funcionamiento
    --------------
    - Si el inventario contiene productos, calcula:
        * Total de unidades en existencia.
        * Valor total del inventario (Precio × Cantidad por producto).
        * Producto más caro (por precio unitario).
        * Producto con mayor cantidad en stock.
    - Muestra los resultados en pantalla.
    - Retorna una tupla con todas las estadísticas.
    - Si el inventario está vacío, indica que no hay datos para calcular.

    Parámetros
    ----------
    inventories : list[dict]
        Lista de productos sobre la cual se calcularán las estadísticas.
        Cada elemento debe contener las claves "Name", "Price" y "Quantity".

    Retorno
    --------
    tuple
        Una tupla con el siguiente orden:
        (total_unidades, valor_total, [nombre_prod_mas_caro, precio],
        [nombre_mayor_stock, cantidad])
        
        Retorna None si el inventario está vacío.
    """

    total_units = 0
    total_value = 0
    if len(inventories) != 0:
        print("\nEstas son las estadisticas del inventario: \n")
        for inventory in inventories: 
            total_units += inventory["Quantity"]
            subtotal = (lambda p: p["Price"] * p["Quantity"])(inventory)
            total_value += subtotal
        expensive_product = max(inventories, key= lambda inventory: inventory["Price"])
        max_quantity = max(inventories, key= lambda inventory: inventory["Quantity"])
        most_expensive_product = [expensive_product["Name"], expensive_product["Price"]]
        max_quantity_product = [max_quantity["Name"], max_quantity["Quantity"]]
        statics = (total_units, total_value, most_expensive_product, max_quantity_product)
        print(f"Unidades totales: {statics[0]}\nValor total: {statics[1]}")
        print(f"Producto mas caro: nombre: {most_expensive_product[0]}, valor: {most_expensive_product[-1]}")
        print(f"Producto mayor stock: nombre: {max_quantity_product[0]}, stock: {max_quantity_product[-1]}")
        print("\n")
        return statics
    else:
        print("\nNo hay ningun producto para calcular las estadisticas.\n")
