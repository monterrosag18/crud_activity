# CrudActivity - Estructuras de Datos en Python
# Ejercicios prácticos sin funciones, sin try/except y sin while True

print("=" * 50)
print("EJERCICIOS DE ESTRUCTURAS DE DATOS")
print("=" * 50)

print("\nMENÚ PRINCIPAL:")
print("1. Listas - Gestión de nombres")
print("2. Diccionarios - Inventario básico")
print("3. Tuplas - Catálogo estático")
print("4. Salir")

ejercicio = input("\n¿Qué ejercicio quieres ejecutar? (1-4): ")

# ============================================
# P1. LISTAS - Gestión de nombres
# ============================================
if ejercicio == "1":
    print("\n" + "=" * 50)
    print("--- P1. LISTAS - Gestión de nombres ---")
    print("=" * 50 + "\n")

    nombres = ["Carlos", "María", "Pedro", "Ana", "Luis"]
    print(f"Lista inicial de nombres: {nombres}")

    print("\nOpciones:")
    print("1. Agregar un nombre")
    print("2. Mostrar todos los nombres")
    print("3. Cambiar un nombre")
    print("4. Eliminar un nombre por posición")

    opcion = input("\nElige una opción (1-4): ")

    match opcion:
        case "1":
            nuevo = input("Ingresa el nuevo nombre: ")
            if nuevo in nombres:
                print("Ese nombre ya existe en la lista")
            else:
                nombres.append(nuevo)
                print(f"Nombre agregado. Lista actual: {nombres}")
        
        case "2":
            print(f"Nombres en la lista: {nombres}")
            print(f"Total de nombres: {len(nombres)}")
        
        case "3":
            viejo = input("¿Qué nombre quieres cambiar? ")
            if viejo in nombres:
                nuevo = input("Ingresa el nuevo nombre: ")
                posicion = nombres.index(viejo)
                nombres[posicion] = nuevo
                print(f"Nombre cambiado. Lista actual: {nombres}")
            else:
                print("Ese nombre no está en la lista")
        
        case "4":
            pos = input("Ingresa la posición a eliminar (0 a " + str(len(nombres)-1) + "): ")
            if pos.isdigit():
                pos = int(pos)
                if pos >= 0 and pos < len(nombres):
                    eliminado = nombres.pop(pos)
                    print(f"Nombre '{eliminado}' eliminado. Lista actual: {nombres}")
                else:
                    print("Posición fuera de rango")
            else:
                print("Debes ingresar un número")
        
        case _:
            print("Opción no válida")

# ============================================
# P2. DICCIONARIOS - Inventario básico
# ============================================
elif ejercicio == "2":
    print("\n" + "=" * 50)
    print("--- P2. DICCIONARIOS - Inventario básico ---")
    print("=" * 50 + "\n")

    inventario = {
        "arroz": 2500,
        "leche": 3200,
        "pan": 1500,
        "huevos": 8000
    }

    print(f"Inventario inicial: {inventario}")

    print("\nOpciones:")
    print("1. Agregar producto")
    print("2. Consultar precio")
    print("3. Modificar precio")
    print("4. Eliminar producto")

    opcion = input("\nElige una opción (1-4): ")

    match opcion:
        case "1":
            producto = input("Nombre del producto: ")
            if producto in inventario:
                print("Ese producto ya existe")
            else:
                precio = input("Precio del producto: ")
                if precio.isdigit():
                    inventario[producto] = int(precio)
                    print(f"Producto agregado")
                else:
                    print("Precio inválido")
        
        case "2":
            producto = input("¿Qué producto quieres consultar? ")
            if producto in inventario:
                print(f"El precio de {producto} es: ${inventario[producto]}")
            else:
                print("Producto no encontrado")
        
        case "3":
            producto = input("¿Qué producto quieres modificar? ")
            if producto in inventario:
                precio = input("Nuevo precio: ")
                if precio.isdigit():
                    inventario[producto] = int(precio)
                    print(f"Precio actualizado")
                else:
                    print("Precio inválido")
            else:
                print("Producto no encontrado")
        
        case "4":
            producto = input("¿Qué producto quieres eliminar? ")
            if producto in inventario:
                del inventario[producto]
                print(f"Producto eliminado")
            else:
                print("Producto no encontrado")
        
        case _:
            print("Opción no válida")

    # Mostrar resumen
    print(f"\nInventario final: {inventario}")
    print(f"Cantidad de productos: {len(inventario)}")

    if len(inventario) > 0:
        total = 0
        for precio in inventario.values():
            total += precio
        promedio = total / len(inventario)
        print(f"Promedio de precios: ${promedio:.2f}")
    else:
        print("No hay productos en el inventario")

# ============================================
# P3. TUPLAS - Catálogo estático
# ============================================
elif ejercicio == "3":
    print("\n" + "=" * 50)
    print("--- P3. TUPLAS - Catálogo estático ---")
    print("=" * 50 + "\n")

    catalogo = (15, 30, 8, 42, 23, 11)
    print(f"Tupla original: {catalogo}")

    print("\n--- Operaciones (sin modificar la tupla) ---")

    # Agregar al final
    nuevo_valor = 50
    tupla_con_nuevo = catalogo + (nuevo_valor,)
    print(f"\n1. Con valor {nuevo_valor} al final: {tupla_con_nuevo}")

    # Reemplazar un valor
    posicion = 2
    valor_nuevo = 99
    lista_temp = list(catalogo)
    lista_temp[posicion] = valor_nuevo
    tupla_modificada = tuple(lista_temp)
    print(f"2. Reemplazando posición {posicion} por {valor_nuevo}: {tupla_modificada}")

    # Eliminar por posición
    pos_eliminar = 3
    lista_temp = list(catalogo)
    lista_temp.pop(pos_eliminar)
    tupla_sin_elemento = tuple(lista_temp)
    print(f"3. Sin el elemento en posición {pos_eliminar}: {tupla_sin_elemento}")

    # Mostrar con posiciones
    print("\n4. Valores con posiciones:")
    for i in range(len(catalogo)):
        print(f"   Posición {i}: {catalogo[i]}")

    # Calcular manualmente mayor, menor, suma
    print("\n--- Cálculos manuales ---")

    mayor = catalogo[0]
    menor = catalogo[0]
    suma = 0
    pos_mayor = 0

    for i in range(len(catalogo)):
        valor = catalogo[i]
        suma += valor
        
        if valor > mayor:
            mayor = valor
            pos_mayor = i
        
        if valor < menor:
            menor = valor

    print(f"Valor mayor: {mayor}")
    print(f"Valor menor: {menor}")
    print(f"Suma total: {suma}")
    print(f"Posición del mayor: {pos_mayor}")

elif ejercicio == "4":
    print("\n¡Hasta luego!")

else:
    print("\nOpción no válida")

print("\n" + "=" * 50)
print("FIN DEL PROGRAMA")
print("=" * 50)
