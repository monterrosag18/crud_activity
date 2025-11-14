# Investigación - Estructuras de Datos en Python

## 1. Listas

### ¿Qué son?
Las listas son colecciones ordenadas de elementos que pueden ser de diferentes tipos. Se escriben entre corchetes [].

### ¿Por qué son mutables?
Son mutables porque podemos cambiar, agregar o eliminar sus elementos después de haberlas creado.

### Situaciones donde son útiles
- Guardar una lista de nombres de estudiantes
- Almacenar calificaciones que pueden cambiar
- Registrar compras en un carrito de compras
- Cualquier colección de datos que necesite modificarse

### Ejemplo
```python
# Creación
frutas = ["manzana", "pera", "uva"]

# Lectura
print(frutas[0])  # manzana

# Modificación
frutas[1] = "banano"

# Eliminación
frutas.remove("uva")
```

---

## 2. Tuplas

### ¿Qué son?
Las tuplas son colecciones ordenadas de elementos, similares a las listas, pero se escriben entre paréntesis ().

### ¿Por qué son inmutables?
Son inmutables porque una vez creadas no se pueden modificar. No podemos cambiar, agregar o eliminar elementos.

### Situaciones donde son útiles
- Coordenadas geográficas (latitud, longitud)
- Fechas (día, mes, año)
- Datos que no deben cambiar como DNI o código de producto
- Información que queremos proteger de modificaciones accidentales

### Ejemplo
```python
# Creación
coordenadas = (10.5, 20.3)

# Acceso
print(coordenadas[0])  # 10.5

# Recorrido
for valor in coordenadas:
    print(valor)
```

---

## 3. Diccionarios

### ¿Qué son y cómo almacenan la información?
Los diccionarios almacenan información en pares de clave-valor. Cada clave es única y nos permite acceder a su valor correspondiente. Se escriben entre llaves {}.

### Diferencias clave frente a listas y tuplas
- Las listas y tuplas usan índices numéricos, los diccionarios usan claves (pueden ser texto)
- Los diccionarios no mantienen un orden específico (aunque en Python 3.7+ sí mantienen el orden de inserción)
- En diccionarios buscamos por clave, en listas por posición

### Ejemplo
```python
# Creación
persona = {"nombre": "Juan", "edad": 25}

# Agregar
persona["ciudad"] = "Bogotá"

# Consultar
print(persona["nombre"])  # Juan

# Modificar
persona["edad"] = 26

# Eliminar
del persona["ciudad"]
```

---

## 4. Match-case

### ¿Qué es y desde qué versión existe?
Es una estructura de control que permite comparar un valor con varios patrones. Existe desde Python 3.10.

### ¿Para qué se usa?
Se usa para tomar decisiones basadas en el valor de una variable, ejecutando diferentes bloques de código según el caso que coincida.

### Diferencias frente a if y elif
- Match-case es más claro cuando hay muchas opciones
- If-elif puede evaluar condiciones complejas, match-case compara valores directos
- Match-case puede usar patrones más avanzados

### Situaciones donde usarlo puede ser más claro
- Menús con varias opciones
- Clasificar tipos de datos
- Responder a comandos específicos
- Cuando tenemos muchas comparaciones de igualdad

### Ejemplo sencillo
```python
opcion = input("Elige una opción (1-3): ")

match opcion:
    case "1":
        print("Elegiste la opción 1")
    case "2":
        print("Elegiste la opción 2")
    case "3":
        print("Elegiste la opción 3")
    case _:
        print("Opción no válida")
```
