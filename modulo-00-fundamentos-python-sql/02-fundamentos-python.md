# 0.2: Fundamentos del lenguaje Python

**Concepto:** escribir programas cortos en Python que usen variables, listas, diccionarios, condicionales, loops y funciones.

> ⬅ [Anterior: 0.1 Instalación y entorno](01-instalacion-y-entorno.md) &nbsp; | &nbsp; ▶ [Siguiente: 0.3 Pandas](03-pandas.md)

---

## Variables y tipos de datos básicos

En Python no declarás el tipo. El tipo se infiere del valor que le asignás.

```python
edad = 25                 # int: número entero
precio = 19.99            # float: número con decimales
nombre = "María"          # str: cadena de texto (comillas dobles o simples)
activo = True             # bool: True o False (con mayúscula inicial)
```

**Conversión entre tipos:**

```python
numero_texto = "42"
numero_real = int(numero_texto)       # 42
texto_desde_numero = str(100)         # "100"
decimal = float("3.14")               # 3.14
```

Cuando imprimís variables con `print()`, combiná texto y valores usando f-strings:

```python
print(f"Hola, {nombre}. Tenés {edad} años.")
```

### Ejemplo

```python
producto = "laptop"
precio_base = 1200
descuento = 0.15
precio_final = precio_base * (1 - descuento)

print(f"Producto: {producto}")
print(f"Precio final: ${precio_final:.2f}")
# Producto: laptop
# Precio final: $1020.00
```

---

## Listas y tuplas

**Lista:** colección ordenada, modificable, con corchetes `[]`.

```python
ventas = [1500, 2300, 1800, 3100, 2700]

print(ventas[0])            # 1500 (el primer índice es 0)
print(ventas[-1])           # 2700 (último elemento)
print(ventas[1:3])          # [2300, 1800] (slice: del índice 1 al 2)

ventas.append(900)          # agrega al final
ventas.remove(2300)         # elimina el valor 2300
print(len(ventas))          # 5 (cantidad de elementos)
```

> Los índices negativos cuentan desde el final: `-1` es el último, `-2` el penúltimo, etc.

**Tupla:** colección ordenada, **inmutable** (no se puede modificar), con paréntesis `()`.

```python
coordenadas = (-34.6, -58.4)   # latitud y longitud
lat, lon = coordenadas          # unpacking: lat=-34.6, lon=-58.4
```

Usá tuplas para datos que no deberían cambiar: coordenadas, configuraciones, claves compuestas.

### Ejemplo

```python
# Procesar una lista de ventas
ventas_diarias = [450, 320, 580, 410, 690, 370]
total = sum(ventas_diarias)
promedio = total / len(ventas_diarias)
mejor_dia = max(ventas_diarias)
peor_dia = min(ventas_diarias)

print(f"Total semanal: ${total}")
print(f"Promedio diario: ${promedio:.2f}")
print(f"Mejor día: ${mejor_dia}, Peor día: ${peor_dia}")
# Total semanal: $2820
# Promedio diario: $470.00
# Mejor día: $690, Peor día: $320
```

---

## Diccionarios

Colección de pares *clave: valor*. Ideal para representar registros o filas de datos.

```python
cliente = {
    "nombre": "Carlos",
    "edad": 34,
    "ciudad": "Asunción",
    "activo": True
}

print(cliente["nombre"])                      # "Carlos"
print(cliente.get("email", "no disponible"))  # "no disponible"

cliente["telefono"] = "0991-123456"   # agregar una clave nueva
del cliente["edad"]                    # eliminar una clave

for clave, valor in cliente.items():
    print(f"{clave} → {valor}")
```

### Ejemplo

```python
# Inventario simple
inventario = {
    "laptop": {"precio": 1200, "stock": 5},
    "mouse": {"precio": 25, "stock": 30},
    "teclado": {"precio": 45, "stock": 15},
}

# Calcular valor total del inventario
valor_total = 0
for producto, info in inventario.items():
    valor = info["precio"] * info["stock"]
    print(f"{producto}: {info['stock']} u × ${info['precio']} = ${valor}")
    valor_total += valor

print(f"\nValor total del inventario: ${valor_total}")
# laptop: 5 u × $1200 = $6000
# mouse: 30 u × $25 = $750
# teclado: 15 u × $45 = $675
# Valor total del inventario: $7425
```

---

## Condicionales: `if`, `elif`, `else`

```python
venta = 8500

if venta > 10000:
    print("Comisión alta")
elif venta > 5000:
    print("Comisión media")
else:
    print("Comisión baja")
```

**Operadores de comparación:** `==`, `!=`, `>`, `<`, `>=`, `<=`  
**Operadores lógicos:** `and`, `or`, `not`

### Ejemplo

```python
# Clasificar clientes según su gasto anual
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

---

## Loops: `for` y `while`

**`for`** recorre elementos de una colección:

```python
productos = ["laptop", "mouse", "teclado", "monitor"]

for producto in productos:
    print(f"Producto: {producto}")
```

Con `range()` generás una secuencia de números:

```python
for i in range(5):              # 0, 1, 2, 3, 4
    print(i)

for i in range(2, 10, 3):       # inicio=2, fin=10 (exclusivo), paso=3 → 2, 5, 8
    print(i)
```

> `range(inicio, fin, paso)`: `fin` es **exclusivo** — no se incluye en la secuencia.

**`while`** repite mientras se cumpla una condición:

```python
intentos = 0
while intentos < 3:
    print(f"Intento {intentos + 1}")
    intentos += 1
```

**`break`** sale del loop; **`continue`** salta a la siguiente iteración.

### Ejemplo

```python
# Procesar pedidos hasta que aparezca un monto negativo (dato erróneo)
pedidos = [45, 120, 300, -5, 80, 200]

for pedido in pedidos:
    if pedido < 0:
        print(f"ALERTA: monto negativo detectado (${pedido}). Proceso detenido.")
        break
    print(f"Procesando pedido de ${pedido}...")
# Procesando pedido de $45...
# Procesando pedido de $120...
# Procesando pedido de $300...
# ALERTA: monto negativo detectado ($-5). Proceso detenido.
```

---

## Funciones

Bloque de código reutilizable que recibe parámetros y devuelve un resultado.

```python
def calcular_iva(monto, tasa=0.1):
    """Calcula el IVA de un monto dado."""
    return monto * tasa

print(calcular_iva(100))          # 10.0  (usa la tasa por defecto)
print(calcular_iva(100, 0.21))    # 21.0  (tasa personalizada)
```

Puntos clave:
- `def nombre(parametros):` define la función.
- `tasa=0.1` es un **parámetro con valor por defecto**.
- La cadena triple `"""..."""` es un **docstring**: documenta qué hace la función.
- `return` devuelve un valor. Sin `return`, la función devuelve `None`.

### Ejemplo

```python
def resumen_ventas(ventas):
    """Calcula total, promedio y cantidad de una lista de ventas."""
    total = sum(ventas)
    promedio = total / len(ventas) if ventas else 0
    return total, promedio, len(ventas)

def categorizar(venta):
    """Clasifica una venta como alta, media o baja."""
    if venta > 3000:
        return "alta"
    elif venta > 1000:
        return "media"
    else:
        return "baja"

# Usar ambas funciones juntas
ventas_mensuales = [1200, 4500, 800, 3200, 1500]
t, p, c = resumen_ventas(ventas_mensuales)

print(f"Total: ${t}, Promedio: ${p:.2f}, Cantidad: {c}")
for i, v in enumerate(ventas_mensuales):
    print(f"  Mes {i+1}: ${v} → {categorizar(v)}")
# Total: $11200, Promedio: $2240.00, Cantidad: 5
#   Mes 1: $1200 → media
#   Mes 2: $4500 → alta
#   Mes 3: $800 → baja
#   Mes 4: $3200 → alta
#   Mes 5: $1500 → media
```

---

## Import de librerías

```python
import pandas as pd                 # alias estándar: pd
import numpy as np                  # alias estándar: np
import matplotlib.pyplot as plt     # alias estándar: plt
import seaborn as sns

from scipy import stats             # importar solo un submódulo
from math import sqrt, pi           # importar funciones específicas
```

La convención de alias (`pd`, `np`, `plt`, `sns`) es universal en la comunidad de datos. Usala siempre así: es lo que espera cualquier tutorial, libro o compañero de equipo.

### Ejemplo

```python
import numpy as np

datos = [12, 18, 14, 20, 16, 22, 19, 15]
mediana_python = sorted(datos)[len(datos) // 2]  # cálculo manual
mediana_numpy = np.median(datos)                  # con numpy

print(f"Mediana calculada a mano: {mediana_python}")
print(f"Mediana con numpy: {mediana_numpy}")
# Mediana calculada a mano: 17.0
# Mediana con numpy: 17.0
```

---

## Verificación

Creá un archivo `prueba_python.py` que:

1. Defina una lista de 5 números (ventas mensuales).
2. Calcule e imprima: total, promedio, máximo y mínimo.
3. Defina una función `categorizar(venta)` que devuelva `"alta"` si > 3000, `"media"` si > 1000, y `"baja"` en otro caso.
4. Aplique la función a cada elemento de la lista con un `for` y muestre el resultado.
5. Importe `numpy` como `np` y calcule la mediana de la lista con `np.median()`.

Si corre sin errores, **pasá a la sección 0.3**.

---

⬅ [Anterior: 0.1 Instalación y entorno](01-instalacion-y-entorno.md) &nbsp; | &nbsp; ▶ [Siguiente: 0.3 Pandas](03-pandas.md)
