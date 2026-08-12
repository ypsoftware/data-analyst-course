# 0.2: Fundamentos del lenguaje Python

**Concepto:** escribir programas en Python que usen variables, listas, diccionarios, condicionales, bucles y funciones. Todo orientado a lo que un analista de datos necesita en el día a día.

> ⬅ [Anterior: 0.1 Instalación y entorno](01-instalacion-y-entorno.md) &nbsp; | &nbsp; ▶ [Siguiente: 0.3 Pandas](03-pandas.md)

---

## Variables y tipos de datos básicos

Una variable es un nombre que representa un valor guardado en la memoria. En Python no tenés que declarar el tipo: Python lo deduce del valor que le asignás.

```python
edad = 25                 # int: número entero, sin decimales
precio = 19.99            # float: número con decimales
nombre = "María"          # str: cadena de texto
activo = True             # bool: verdadero o falso
```

### ¿Por qué Python no te pide el tipo?

Python usa *tipado dinámico*. Esto significa que la variable `edad` puede contener un entero ahora y un texto después — aunque no deberías hacer eso. La ventaja real es que escribís menos código y te concentrás en la lógica, no en la burocracia del lenguaje.

```python
x = 42          # Python entiende que es int
x = "hola"      # ahora es str. Es válido, pero mala práctica: confunde.
```

**Los nombres de variables** distinguen mayúsculas de minúsculas: `ventas`, `Ventas` y `VENTAS` son tres variables distintas.

### ¿Cómo sé qué tipo tiene una variable?

```python
type(25)        # <class 'int'>
type(3.14)      # <class 'float'>
type("hola")    # <class 'str'>
type(True)      # <class 'bool'>
```

### Convertir entre tipos

A veces recibís un número como texto ("42" en vez de 42) y necesitás convertirlo para hacer cálculos. O al revés: tenés un número y querés mostrarlo como parte de un texto.

```python
numero_texto = "42"
numero_real = int(numero_texto)          # 42 (int)
texto_desde_numero = str(100)            # "100" (str)
decimal = float("3.14")                  # 3.14 (float)

# Convertir float a int trunca los decimales, no redondea
int(3.9)   # 3, no 4. Usá round() si querés redondear.
round(3.9) # 4
```

### Mostrar valores con `print()` y f-strings

`print()` muestra texto o valores en la pantalla. Los **f-strings** son la forma más cómoda de mezclar texto fijo con valores de variables: escribís `f"..."` y ponés las variables entre llaves `{}`.

```python
nombre = "Carlos"
edad = 34
print(f"Hola, {nombre}. Tenés {edad} años.")
# Hola, Carlos. Tenés 34 años.

# Podés formatear números dentro de las llaves
precio = 19.5
print(f"El precio es ${precio:.2f}")   # $19.50 — dos decimales
print(f"Impuesto: ${precio * 0.1:.2f}")  # $1.95 — podés hacer cálculos adentro
```

> `:.2f` significa "formatear como float con 2 decimales". Lo vas a usar todo el tiempo para mostrar plata, porcentajes y promedios.

### Ejemplo: calcular el precio final de un producto

```python
producto = "laptop"
precio_base = 1200
descuento = 0.15       # 15% en formato decimal
precio_final = precio_base * (1 - descuento)

print(f"Producto: {producto}")
print(f"Precio de lista: ${precio_base}")
print(f"Descuento aplicado: {descuento * 100}%")
print(f"Precio final: ${precio_final:.2f}")

# Producto: laptop
# Precio de lista: $1200
# Descuento aplicado: 15.0%
# Precio final: $1020.00
```

---

## Listas

Una **lista** es una colección ordenada de valores, modificable, que se escribe entre corchetes `[]`. Es la estructura que más vas a usar para guardar secuencias de datos: ventas diarias, nombres de productos, precios, lo que sea.

```python
ventas = [1500, 2300, 1800, 3100, 2700]

# Acceder por posición (el primer elemento está en el índice 0)
print(ventas[0])          # 1500 — primer elemento
print(ventas[2])          # 1800 — tercer elemento
print(ventas[-1])         # 2700 — último elemento
print(ventas[-2])         # 3100 — penúltimo

# Slice: obtener un subconjunto [inicio:fin], fin es exclusivo
print(ventas[1:3])        # [2300, 1800] — elementos en posición 1 y 2
print(ventas[:3])         # [1500, 2300, 1800] — primeros tres
print(ventas[2:])         # [1800, 3100, 2700] — del tercero al final
```

> **Índices negativos:** -1 es el último, -2 el penúltimo, y así. Es muy práctico para no tener que saber cuántos elementos tiene la lista.

### Modificar listas

```python
ventas = [1500, 2300, 1800]

ventas.append(3100)       # agrega al final: [1500, 2300, 1800, 3100]
ventas.insert(1, 999)     # inserta en posición 1: [1500, 999, 2300, 1800, 3100]
ventas.remove(2300)       # elimina la primera ocurrencia del valor 2300
ultimo = ventas.pop()     # saca y devuelve el último elemento (3100)
ventas.pop(0)             # saca el elemento en posición 0
print(len(ventas))        # 2 — cantidad de elementos que quedan
```

### Operaciones comunes con listas

```python
numeros = [3, 1, 4, 1, 5, 9]

len(numeros)          # 6 — cantidad de elementos
sum(numeros)          # 23 — suma de todos los valores
max(numeros)          # 9 — valor máximo
min(numeros)          # 1 — valor mínimo
sorted(numeros)       # [1, 1, 3, 4, 5, 9] — nueva lista ordenada (no modifica la original)
numeros.sort()        # ordena la lista original (no devuelve nada)
3 in numeros          # True — verifica si el valor está en la lista
numeros.count(1)      # 2 — cuántas veces aparece el 1
```

> **`sorted()` vs `.sort()`**: `sorted()` devuelve una lista nueva ordenada y deja la original intacta. `.sort()` modifica la original y no devuelve nada. La diferencia es sutil pero importante: si después necesitás la lista en su orden original, usá `sorted()`.

### Recorrer una lista con `for`

```python
productos = ["laptop", "mouse", "teclado", "monitor"]

for producto in productos:
    print(f"Producto: {producto}")

# Si necesitás el índice además del valor, usá enumerate()
for i, producto in enumerate(productos):
    print(f"{i}: {producto}")
# 0: laptop
# 1: mouse
# 2: teclado
# 3: monitor

# enumerate() también acepta un número de inicio
for i, producto in enumerate(productos, start=1):
    print(f"Producto #{i}: {producto}")
# Producto #1: laptop
# Producto #2: mouse
# ...
```

### Ejemplo: análisis de una lista de ventas

```python
ventas_diarias = [450, 320, 580, 410, 690, 370]

total = sum(ventas_diarias)
promedio = total / len(ventas_diarias)
mejor_dia = max(ventas_diarias)
peor_dia = min(ventas_diarias)

print(f"Ventas de la semana: {ventas_diarias}")
print(f"Total semanal: ${total}")
print(f"Promedio diario: ${promedio:.2f}")
print(f"Mejor día: ${mejor_dia}, Peor día: ${peor_dia}")

# ¿Qué día fue el mejor? Busquemos la posición
posicion_mejor = ventas_diarias.index(mejor_dia)
print(f"El mejor día fue el día {posicion_mejor + 1}")

# Ventas de la semana: [450, 320, 580, 410, 690, 370]
# Total semanal: $2820
# Promedio diario: $470.00
# Mejor día: $690, Peor día: $320
# El mejor día fue el día 5
```

---

## Tuplas

Una **tupla** es como una lista pero **inmutable**: una vez creada, no podés agregar, quitar ni modificar elementos. Se escribe con paréntesis `()`.

```python
coordenadas = (-34.6, -58.4)    # latitud y longitud de Buenos Aires
config = ("localhost", 5432)    # host y puerto de una base de datos

# Acceso igual que las listas
print(coordenadas[0])           # -34.6

# Unpacking: asignar cada elemento a una variable
lat, lon = coordenadas
print(f"Latitud: {lat}, Longitud: {lon}")

# Las tuplas protegen contra modificaciones accidentales
# coordenadas[0] = 0  →  ¡Error! TypeError: 'tuple' object does not support item assignment
```

### ¿Cuándo usar tupla y cuándo lista?

| Usá tupla cuando... | Usá lista cuando... |
|---|---|
| Los datos no deberían cambiar (coordenadas, config) | Vas a agregar/quitar/modificar elementos |
| Representa un registro con significado por posición (nombre, edad) | Es una colección de elementos del mismo tipo |
| La vas a usar como clave de un diccionario | El orden de los elementos puede cambiar |

> Regla práctica: si dudás, empezá con lista. Convertirla a tupla después es trivial (`tuple(mi_lista)`). Lo inverso también (`list(mi_tupla)`).

### Ejemplo: desempaquetado de tuplas

```python
# Una función puede devolver varios valores en una tupla
def estadisticas(numeros):
    return min(numeros), max(numeros), sum(numeros) / len(numeros)

datos = [12, 18, 14, 20, 16]
minimo, maximo, promedio = estadisticas(datos)   # unpacking de 3 valores

print(f"Mínimo: {minimo}, Máximo: {maximo}, Promedio: {promedio:.1f}")
# Mínimo: 12, Máximo: 20, Promedio: 16.0
```

---

## Diccionarios

Un **diccionario** es una colección de pares *clave: valor*. Es la estructura ideal para representar registros individuales: un cliente, un producto, una fila de datos.

```python
cliente = {
    "nombre": "Carlos",
    "edad": 34,
    "ciudad": "Asunción",
    "activo": True
}
```

Las claves deben ser únicas e inmutables (strings, números, tuplas). Los valores pueden ser cualquier cosa: números, texto, listas, otros diccionarios.

### Acceder, agregar y eliminar

```python
# Acceso directo (lanza KeyError si la clave no existe)
print(cliente["nombre"])                        # "Carlos"

# Acceso seguro con .get() — devuelve None o un valor por defecto
print(cliente.get("email"))                     # None (no existe, pero no falla)
print(cliente.get("email", "no disponible"))    # "no disponible"

# Agregar o modificar
cliente["telefono"] = "0991-123456"   # agrega clave nueva
cliente["edad"] = 35                  # modifica clave existente

# Eliminar
del cliente["edad"]          # elimina la clave y su valor
telefono = cliente.pop("telefono")   # elimina y devuelve el valor
```

### Recorrer un diccionario

```python
# Solo las claves
for clave in cliente:
    print(clave)

# Claves y valores juntos (la forma más común)
for clave, valor in cliente.items():
    print(f"{clave} → {valor}")

# Solo valores
for valor in cliente.values():
    print(valor)
```

### Verificar pertenencia

```python
"nombre" in cliente           # True — la clave existe
"email" in cliente            # False — la clave no existe
"Carlos" in cliente.values()  # True — el valor existe en algún lado
```

### Ejemplo: inventario con diccionarios anidados

```python
inventario = {
    "laptop": {"precio": 1200, "stock": 5},
    "mouse":  {"precio": 25,   "stock": 30},
    "teclado": {"precio": 45,  "stock": 15},
}

# Calcular el valor total del inventario
valor_total = 0
for producto, info in inventario.items():
    valor_producto = info["precio"] * info["stock"]
    print(f"{producto}: {info['stock']} u × ${info['precio']} = ${valor_producto}")
    valor_total += valor_producto

print(f"\nValor total del inventario: ${valor_total}")

# laptop: 5 u × $1200 = $6000
# mouse: 30 u × $25 = $750
# teclado: 15 u × $45 = $675
# Valor total del inventario: $7425
```

### Ejemplo: lista de diccionarios (patrón muy común)

En análisis de datos, es frecuente tener una lista donde cada elemento es un diccionario que representa una fila:

```python
empleados = [
    {"nombre": "Ana",     "departamento": "Ventas",   "salario": 4500},
    {"nombre": "Pedro",   "departamento": "Ventas",   "salario": 5200},
    {"nombre": "Laura",   "departamento": "IT",       "salario": 6200},
    {"nombre": "Miguel",  "departamento": "IT",       "salario": 5800},
    {"nombre": "Sofía",   "departamento": "RRHH",     "salario": 4100},
]

# Salario promedio por departamento
from collections import defaultdict

por_depto = defaultdict(list)
for emp in empleados:
    por_depto[emp["departamento"]].append(emp["salario"])

for depto, salarios in por_depto.items():
    promedio = sum(salarios) / len(salarios)
    print(f"{depto}: ${promedio:.2f}")

# Ventas: $4850.00
# IT: $6000.00
# RRHH: $4100.00
```

> `defaultdict` es un diccionario que, cuando le pedís una clave que no existe, la crea automáticamente con un valor por defecto. `defaultdict(list)` crea una lista vacía para cada clave nueva. Es muy práctico para agrupar datos.

---

## Condicionales: `if`, `elif`, `else`

Los condicionales permiten que tu programa tome decisiones: ejecutar un bloque de código solo si se cumple una condición.

```python
venta = 8500

if venta > 10000:
    print("Comisión alta")
elif venta > 5000:
    print("Comisión media")
else:
    print("Comisión baja")
# Comisión media
```

**Estructura:** `if` abre el bloque. `elif` (contracción de "else if") agrega condiciones alternativas. `else` captura todo lo que no entró en ninguna condición anterior. Podés tener tantos `elif` como necesites, pero solo un `if` y un `else` por bloque.

**La indentación no es decorativa**: define qué código pertenece a cada rama. Python usa 4 espacios por nivel. Si no indentás correctamente, el programa no funciona.

### Operadores de comparación y lógicos

| Operador | Significado | Ejemplo |
|---|---|---|
| `==` | Igual a | `venta == 5000` |
| `!=` | Distinto de | `ciudad != "Asunción"` |
| `>` | Mayor que | `edad > 18` |
| `<` | Menor que | `precio < 100` |
| `>=` | Mayor o igual | `stock >= 10` |
| `<=` | Menor o igual | `descuento <= 0.5` |
| `and` | Y lógico (ambas condiciones) | `edad > 18 and activo == True` |
| `or` | O lógico (al menos una) | `ciudad == "Asunción" or ciudad == "CDE"` |
| `not` | Negación | `not activo` (equivale a `activo == False`) |
| `in` | Pertenece a | `"laptop" in productos` |

### Ejemplo: clasificar clientes

```python
gasto_anual = 7500
años_cliente = 3

if gasto_anual > 10000:
    categoria = "Premium"
elif gasto_anual > 5000 and años_cliente >= 2:
    categoria = "Frecuente"
elif gasto_anual > 5000:
    categoria = "Regular"
else:
    categoria = "Nuevo"

print(f"Categoría: {categoria}")
# Categoría: Frecuente
```

### Ejemplo: validar datos antes de procesar

```python
def procesar_pedido(producto, cantidad, stock_disponible):
    if cantidad <= 0:
        return "Error: la cantidad debe ser positiva"
    elif cantidad > stock_disponible:
        return f"Error: solo hay {stock_disponible} unidades de {producto}"
    else:
        nuevo_stock = stock_disponible - cantidad
        return f"Pedido confirmado. Stock restante de {producto}: {nuevo_stock}"

print(procesar_pedido("laptop", 3, 5))    # Pedido confirmado. Stock restante de laptop: 2
print(procesar_pedido("laptop", 10, 5))   # Error: solo hay 5 unidades de laptop
print(procesar_pedido("laptop", -2, 5))   # Error: la cantidad debe ser positiva
```

### Operador ternario (if en una línea)

Para asignaciones simples, podés usar una sintaxis compacta:

```python
edad = 20
categoria = "adulto" if edad >= 18 else "menor"
print(categoria)  # adulto
```

Útil para lógica simple. Si la condición o los valores son complejos, usá `if`/`else` normal: la legibilidad importa más que ahorrar líneas.

---

## Bucles: `for` y `while`

### `for`: recorrer colecciones

El bucle `for` toma cada elemento de una colección (lista, tupla, diccionario, string) y ejecuta un bloque de código con ese elemento.

```python
productos = ["laptop", "mouse", "teclado", "monitor"]

for producto in productos:
    print(f"Procesando: {producto}")
```

### `range()`: generar secuencias de números

```python
# range(fin) → 0, 1, 2, ..., fin-1
for i in range(5):
    print(i)                               # 0, 1, 2, 3, 4

# range(inicio, fin) → inicio, inicio+1, ..., fin-1
for i in range(2, 6):
    print(i)                               # 2, 3, 4, 5

# range(inicio, fin, paso)
for i in range(0, 10, 2):
    print(i)                               # 0, 2, 4, 6, 8

# Para contar regresivamente, paso negativo
for i in range(5, 0, -1):
    print(i)                               # 5, 4, 3, 2, 1
```

> **`range()` no incluye el valor final.** `range(5)` produce 0, 1, 2, 3, 4. Es una de las causas más comunes de errores "off-by-one" en principiantes. Grabátelo: *fin es exclusivo*.

### `while`: repetir mientras se cumpla una condición

A diferencia de `for`, que recorre una colección conocida, `while` repite un bloque mientras una condición sea verdadera. Es para situaciones donde no sabés cuántas iteraciones vas a necesitar.

```python
intentos = 0
while intentos < 3:
    print(f"Intento {intentos + 1}")
    intentos += 1
# Intento 1
# Intento 2
# Intento 3
```

**Cuidado con los bucles infinitos:** si la condición nunca se vuelve falsa, el programa no termina nunca. Asegurate de que algo dentro del bucle modifique lo que estás evaluando — en el ejemplo, `intentos += 1` eventualmente hace que `intentos < 3` sea falso.

### `break` y `continue`

- **`break`** sale inmediatamente del bucle, sin importar si la condición sigue siendo verdadera.
- **`continue`** salta el resto del bloque y pasa a la siguiente iteración.

```python
# break: detenerse al encontrar algo
pedidos = [45, 120, 300, -5, 80, 200]

for pedido in pedidos:
    if pedido < 0:
        print(f"ALERTA: monto negativo (${pedido}). Proceso detenido.")
        break
    print(f"Procesando pedido de ${pedido}...")

# Procesando pedido de $45...
# Procesando pedido de $120...
# Procesando pedido de $300...
# ALERTA: monto negativo ($-5). Proceso detenido.

# continue: saltear valores no deseados sin detenerse
for pedido in pedidos:
    if pedido < 0:
        continue   # ignorar valores negativos, seguir con el siguiente
    print(f"Pedido válido: ${pedido}")
# Pedido válido: $45
# Pedido válido: $120
# Pedido válido: $300
# Pedido válido: $80
# Pedido válido: $200
```

### Ejemplo: calcular total filtrando datos inválidos

```python
montos = [150.00, 0.00, 320.50, -99.00, 200.00, None, 450.00]

total = 0
validos = 0
invalidos = 0

for monto in montos:
    if monto is None:
        print(f"  [ignorado] valor nulo")
        invalidos += 1
        continue
    if monto <= 0:
        print(f"  [ignorado] ${monto} (debe ser positivo)")
        invalidos += 1
        continue
    total += monto
    validos += 1

print(f"\nTotal: ${total:.2f} ({validos} transacciones válidas, {invalidos} ignoradas)")
#   [ignorado] $0.00 (debe ser positivo)
#   [ignorado] $-99.00 (debe ser positivo)
#   [ignorado] valor nulo
# Total: $1120.50 (4 transacciones válidas, 3 ignoradas)
```

---

## Funciones

Una función es un bloque de código con nombre que recibe datos de entrada (parámetros), los procesa, y devuelve un resultado. Su propósito es evitar repetir código.

```python
def calcular_iva(monto, tasa=0.1):
    """Calcula el IVA de un monto dado."""
    return monto * tasa

print(calcular_iva(100))          # 10.0  — usa tasa por defecto (0.1)
print(calcular_iva(100, 0.21))    # 21.0  — tasa personalizada
```

**Anatomía de una función:**

- `def` inicia la definición.
- `calcular_iva` es el nombre. Usá verbos para acciones (`calcular_`, `obtener_`, `filtrar_`).
- `(monto, tasa=0.1)` son los parámetros. `tasa=0.1` es un **valor por defecto**: si no pasás ese argumento, usa 0.1.
- `"""..."""` es el **docstring**: documenta qué hace la función. VS Code lo muestra cuando pasás el mouse sobre el nombre.
- `return` devuelve el resultado. Sin `return`, la función devuelve `None`.

### Parámetros por posición y por nombre

```python
def presentar(nombre, edad, ciudad="No especificada"):
    return f"{nombre}, {edad} años, vive en {ciudad}"

# Por posición (el orden importa)
print(presentar("Ana", 28))                    # Ana, 28 años, vive en No especificada

# Por nombre (el orden ya no importa)
print(presentar(edad=28, nombre="Ana"))        # Ana, 28 años, vive en No especificada

# Mezcla: primero posicionales, después por nombre
print(presentar("Ana", 28, ciudad="Asunción")) # Ana, 28 años, vive en Asunción
```

### Devolver múltiples valores

```python
def resumen_ventas(ventas):
    """Calcula total, promedio y cantidad de una lista de ventas."""
    total = sum(ventas)
    promedio = total / len(ventas) if ventas else 0
    return total, promedio, len(ventas)

# Recibir los tres valores con unpacking
t, p, c = resumen_ventas([1200, 4500, 800])
print(f"Total: ${t}, Promedio: ${p:.2f}, Cantidad: {c}")
# Total: $6500, Promedio: $2166.67, Cantidad: 3

# En realidad, Python devuelve una tupla
resultado = resumen_ventas([1200, 4500, 800])
print(type(resultado))   # <class 'tuple'>
print(resultado)         # (6500, 2166.6666666666665, 3)
```

### Ámbito de variables (scope)

Las variables definidas **dentro** de una función son *locales*: no existen fuera de ella. Las variables definidas **fuera** son *globales* y son accesibles desde cualquier función (para lectura).

```python
descuento_global = 0.10   # variable global

def precio_final(precio):
    iva = 0.21            # variable local — solo existe dentro de esta función
    return precio * (1 - descuento_global) * (1 + iva)

print(precio_final(100))  # 108.9
# print(iva)              # ¡Error! NameError: 'iva' no existe fuera de la función
```

> Como regla general: si una función necesita un valor, pasáselo como parámetro. No uses variables globales dentro de funciones. Hace que el código sea difícil de razonar y de probar.

> **Contraejemplo — el bug clásico de "creí que lo estaba modificando":**
> ```python
> total_ventas = 0
>
> def registrar_venta(monto):
>     total_ventas = total_ventas + monto   # ¡Error!
>     return total_ventas
>
> registrar_venta(500)
> # UnboundLocalError: local variable 'total_ventas' referenced before assignment
> ```
> Esto falla porque, apenas Python ve `total_ventas = ...` **dentro** de la función, decide que `total_ventas` es una variable local en toda la función — incluso en la línea donde la leés antes de asignarla. No es "la variable global de afuera con un cambio adentro": es una variable local nueva y vacía que todavía no existe cuando la función intenta leerla. La forma correcta es no depender de la variable global para nada: recibir el total como parámetro y devolver el nuevo total.
> ```python
> def registrar_venta(total_actual, monto):
>     return total_actual + monto
>
> total_ventas = registrar_venta(0, 500)   # 500
> total_ventas = registrar_venta(total_ventas, 300)   # 800
> ```
> Esta versión es más código, pero es predecible: la función no depende de nada que no le pasaste explícitamente, y no hay sorpresas sobre qué variable es cuál.

### Ejemplo: dos funciones que trabajan juntas

```python
def categorizar_venta(venta):
    """Clasifica una venta como alta, media o baja."""
    if venta > 3000:
        return "alta"
    elif venta > 1000:
        return "media"
    else:
        return "baja"

def analizar_mes(ventas):
    """Recibe una lista de ventas mensuales y devuelve un resumen."""
    total, promedio, cantidad = resumen_ventas(ventas)
    categorias = [categorizar_venta(v) for v in ventas]
    altas = categorias.count("alta")
    medias = categorias.count("media")
    bajas = categorias.count("baja")
    return {
        "total": total,
        "promedio": promedio,
        "cantidad": cantidad,
        "altas": altas,
        "medias": medias,
        "bajas": bajas
    }

ventas_mensuales = [1200, 4500, 800, 3200, 1500]
resultado = analizar_mes(ventas_mensuales)

print(f"Total vendido: ${resultado['total']}")
print(f"Promedio: ${resultado['promedio']:.2f}")
print(f"Ventas altas: {resultado['altas']}, medias: {resultado['medias']}, bajas: {resultado['bajas']}")
# Total vendido: $11200
# Promedio: $2240.00
# Ventas altas: 2, medias: 2, bajas: 1
```

> El código `[categorizar_venta(v) for v in ventas]` es una **comprensión de listas**. Es una forma compacta de aplicar una función a cada elemento de una lista y juntar los resultados. Equivale a:
> ```python
> categorias = []
> for v in ventas:
>     categorias.append(categorizar_venta(v))
> ```

---

## Import de librerías

Python tiene cientos de módulos en su biblioteca estándar (`math`, `datetime`, `os`, `random`, etc.), y miles más instalables con pip. Para usarlos, los importás.

```python
# Importar un módulo completo con alias (la convención en datos)
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Importar un submódulo específico
from scipy import stats

# Importar solo lo que necesitás
from math import sqrt, pi
```

### ¿Qué es un alias y por qué se usa?

Un alias es un nombre corto que reemplaza al nombre completo del módulo. En vez de escribir `pandas.read_csv(...)` escribís `pd.read_csv(...)`. Los alias `pd`, `np`, `plt` y `sns` son **convenciones universales** en la comunidad de datos. Cualquier tutorial, libro o compañero de equipo los usa. No inventes alias propios: confundís a quien lea tu código.

### Ejemplo: imports en acción

```python
import numpy as np
from math import sqrt

datos = [12, 18, 14, 20, 16, 22, 19, 15]

# Con numpy (vectorizado, rápido, muchas funciones)
mediana = np.median(datos)
desviacion = np.std(datos)
print(f"Con numpy → mediana: {mediana}, desviación estándar: {desviacion:.2f}")

# Con math (solo funciones matemáticas básicas)
# sqrt espera un solo número, no una lista
print(f"Raíz cuadrada de 16: {sqrt(16)}")
# Con numpy → mediana: 17.0, desviación estándar: 3.03
# Raíz cuadrada de 16: 4.0
```

---

## Errores comunes y cómo leerlos

Python te habla cuando algo falla. Aprender a leer los mensajes de error es una habilidad tan importante como escribir código.

| Mensaje de error | Causa | Ejemplo |
|---|---|---|
| `NameError: name 'x' is not defined` | Usaste una variable que no existe | Escribiste `venta` en vez de `ventas` |
| `TypeError: can only concatenate str (not "int") to str` | Mezclaste tipos incompatibles | `"edad: " + 25` en vez de `f"edad: {25}"` |
| `IndexError: list index out of range` | Pediste una posición que no existe | `ventas[10]` cuando `ventas` tiene 5 elementos |
| `KeyError: 'columna'` | Pediste una clave que no está en el diccionario | `datos["ventass"]` cuando la clave es `"ventas"` |
| `IndentationError: expected an indented block` | Falta indentación después de `if`, `for` o `def` | `if x > 5:` sin código indentado abajo |
| `SyntaxError: invalid syntax` | Hay un error de escritura | Olvidaste los `:` después de un `if` |
| `AttributeError: 'list' object has no attribute 'keys'` | Usaste un método que no corresponde al tipo | `ventas.keys()` cuando `ventas` es una lista |

**Tip:** leé el error de abajo hacia arriba. La última línea es el tipo de error. La línea anterior suele decir exactamente qué línea de tu código lo causó.

---

## Verificación

Creá un archivo `prueba_python.py` que:

1. Defina una lista `ventas_mensuales` con 5 valores numéricos.
2. Calcule e imprima: total, promedio, máximo y mínimo.
3. Defina una función `categorizar(venta)` que devuelva `"alta"` si > 3000, `"media"` si > 1000, y `"baja"` en otro caso.
4. Aplique la función a cada elemento de la lista con un `for` y muestre el resultado.
5. Defina una segunda función `resumen(ventas)` que devuelva total, promedio y cantidad de elementos.
6. Use `resumen()` y muestre sus tres valores.
7. Importe `numpy` como `np` y calcule la mediana de la lista con `np.median()`.

Si corre sin errores y ves todos los resultados, **pasá a la sección 0.3**.

---

⬅ [Anterior: 0.1 Instalación y entorno](01-instalacion-y-entorno.md) &nbsp; | &nbsp; ▶ [Siguiente: 0.3 Pandas](03-pandas.md)
