# 11.8: 🔧 Práctica — gráficos en Excel

En esta práctica vas a crear los mismos tipos de gráficos pero en Excel. El objetivo es que puedas producir visualizaciones profesionales en ambas herramientas y elijas la que corresponda según el contexto.

> ⬅ [Anterior: 11.7 Práctica — gráficos en Python](07-practica-graficos-python.md)

---

## Preparación de datos

Copiá y pega los siguientes datos en una hoja de Excel.

### Dataset 1: Ventas mensuales

| Mes | Ventas_2023 | Ventas_2024 |
|---|---|---|
| Ene | 1200 | 1350 |
| Feb | 1150 | 1400 |
| Mar | 1300 | 1480 |
| Abr | 1250 | 1420 |
| May | 1400 | 1600 |
| Jun | 1550 | 1720 |
| Jul | 1600 | 1800 |
| Ago | 1500 | 1680 |
| Sep | 1450 | 1620 |
| Oct | 1550 | 1750 |
| Nov | 1700 | 1900 |
| Dic | 1800 | 2050 |

### Dataset 2: Productos por categoria

| Producto | Categoria | Unidades_Vendidas | Ingresos |
|---|---|---|---|
| Laptop Pro | Electronica | 450 | 540000 |
| Tablet Basic | Electronica | 620 | 186000 |
| Smartphone X | Electronica | 890 | 623000 |
| Camiseta Casual | Ropa | 1200 | 36000 |
| Jeans Classic | Ropa | 850 | 59500 |
| Zapatillas Run | Ropa | 670 | 80400 |
| Cafetera Plus | Hogar | 340 | 27200 |
| Licuadora Max | Hogar | 280 | 22400 |
| Aspiradora Pro | Hogar | 190 | 34200 |

### Dataset 3: Calificaciones de empleados

Pega estos 50 valores en una columna de Excel:

78, 82, 91, 65, 73, 88, 76, 95, 70, 84, 85, 79, 92, 68, 74, 87, 77, 93, 71, 83, 80, 86, 94, 69, 72, 89, 75, 96, 66, 81, 90, 78, 85, 73, 91, 67, 82, 88, 76, 95, 70, 84, 79, 92, 68, 74, 87, 77, 93, 71

### Dataset 4: Datos geograficos

| Pais | Poblacion_M | PBI_per_capita |
|---|---|---|
| Argentina | 45 | 15000 |
| Brasil | 213 | 8500 |
| Chile | 19 | 15500 |
| Colombia | 51 | 6200 |
| Mexico | 129 | 9800 |
| Peru | 33 | 6700 |
| Uruguay | 3.5 | 17000 |
| Espana | 47 | 30000 |
| Francia | 65 | 42000 |
| Alemania | 83 | 50000 |

---

## Ejercicio 1: Grafico de lineas (serie temporal)

1. Selecciona los datos de Ventas mensuales (incluyendo encabezados).
2. **Insertar > Grafico de lineas > Linea con marcadores.**
3. Personaliza:
   - Titulo del grafico: "Ventas mensuales 2023 vs 2024"
   - Etiqueta del eje horizontal: "Mes"
   - Etiqueta del eje vertical: "Ventas ($)"
   - Cambia los colores de las series para que sean distintos.
   - Agrega etiquetas de datos solo al ultimo punto de cada serie.

**Pregunta de verificacion:** Se ve claramente que 2024 supera a 2023 todos los meses?

---

## Ejercicio 2: Grafico de barras horizontales (cantidades)

1. Selecciona la tabla de productos (columnas Producto y Unidades_Vendidas).
2. **Insertar > Grafico de barras > Barra agrupada** (elige la version horizontal).
3. Personaliza:
   - Ordena los productos de mayor a menor unidades vendidas (ordena la tabla fuente primero).
   - Titulo: "Unidades vendidas por producto"
   - Elimina las lineas de cuadricula verticales.
   - Agrega etiquetas de datos al final de cada barra.

**Pregunta de verificacion:** Cual producto vendio mas unidades? Y menos? Es facil comparar visualmente?

---

## Ejercicio 3: Grafico de torta (proporciones)

1. Crea una **tabla dinamica** con los datos de productos: filas = Categoria, valores = Suma de Ingresos.
2. **Insertar > Grafico de torta > Torta 2D.**
3. Personaliza:
   - Agrega etiquetas de datos con porcentaje.
   - Titulo: "Ingresos por categoria"
   - Cambia los colores de las porciones.
4. Ahora proba la alternativa: un grafico de **barras horizontales** con los mismos datos de la tabla dinamica.

**Pregunta de verificacion:** En cual de los dos graficos es mas facil ver que categoria genera mas ingresos? Y en cual es mas facil ver "que porcion del total"?

---

## Ejercicio 4: Histograma

1. Selecciona los 50 valores de calificaciones.
2. **Insertar > Grafico de estadistica > Histograma.**
3. Personaliza:
   - Clic derecho en el eje horizontal > Formato de eje > Ancho de bin: proba 5, 10 y 15.
   - Titulo: "Distribucion de calificaciones"
   - Elimina el espacio entre barras (Ancho del intervalo = 0%).

**Pregunta de verificacion:** Con que ancho de bin ves mejor la forma de la distribucion? Hay bimodalidad?

---

## Ejercicio 5: Grafico de dispersion (scatterplot)

1. Para este ejercicio necesitas armar una tabla con dos columnas numericas. Usa los datos de productos: columna X = Unidades_Vendidas, columna Y = Ingresos.
2. **Insertar > Grafico de dispersion > Dispersion.**
3. Personaliza:
   - Agrega etiquetas con el nombre de cada producto (clic derecho > Agregar etiquetas de datos > Formato de etiquetas > Nombre de la serie).
   - Titulo: "Ingresos vs. Unidades vendidas"
   - Agrega una linea de tendencia lineal (clic derecho en los puntos > Agregar linea de tendencia).

**Pregunta de verificacion:** Que productos estan por encima de la linea de tendencia? (Es decir, generan mas ingresos de lo esperado para su cantidad de unidades vendidas.)

---

## Ejercicio 6: Grafico combinado (dos escalas)

1. Selecciona los datos de Países (Pais, Poblacion_M, PBI_per_capita).
2. **Insertar > Grafico combinado > Columna agrupada + Linea.**
3. Configura:
   - Poblacion_M como barras en el eje vertical izquierdo.
   - PBI_per_capita como linea en el eje vertical derecho.
4. Personaliza:
   - Titulo: "Poblacion vs. PBI per capita por pais"
   - Colores distintos para barra y linea.

**Pregunta de verificacion:** Hay paises con mucha poblacion y alto PBI per capita? Y con poca poblacion y alto PBI?

---

## Ejercicio 7: Dashboard simple

Combinando todo lo anterior, crea en una misma hoja de Excel un mini-dashboard con:

1. **Grafico de lineas** de ventas mensuales 2023 vs 2024.
2. **Grafico de barras horizontales** de unidades vendidas por producto (top 5).
3. **Grafico de torta** de ingresos por categoria.
4. **Tabla** con los datos de paises, usando **formato condicional** (escala de colores) en la columna de PBI per capita.

Organizalos de manera que cuenten una historia: arriba la tendencia de ventas en el tiempo, abajo a la izquierda los productos estrella, a la derecha la composicion por categoria.

**Verificacion final:** Mostrale el dashboard a alguien que no conozca los datos. ¿Puede entender en menos de 30 segundos cual es el mensaje principal?

---

⬅ [Anterior: 11.7 Práctica — gráficos en Python](07-practica-graficos-python.md) &nbsp; | &nbsp; ▶ [Test de autoevaluación](TEST-PREGUNTAS.md)
