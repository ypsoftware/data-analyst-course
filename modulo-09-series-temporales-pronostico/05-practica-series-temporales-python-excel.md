# 9.5: Práctica — series temporales en Python y Excel

Esta sección es 100% práctica. Vas a aplicar todo lo que aprendiste en las secciones anteriores sobre un dataset real. El objetivo es que al terminar puedas tomar cualquier serie temporal de negocio, limpiarla, descomponerla y construir un pronóstico básico, tanto en Python como en Excel.

> ⬅ [Anterior: 9.4 Introducción a datos de panel](04-introduccion-a-datos-de-panel.md)

---

## El dataset de práctica

Vamos a trabajar con el dataset de ventas mensuales de autos en Quebec (1960-1968), el mismo que usamos a lo largo del módulo. Son 108 meses de datos.

Para empezar, creá un DataFrame simulado con datos razonables (en un entorno real cargarías el CSV):

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import math
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error
from statsmodels.tsa.seasonal import seasonal_decompose

# Crear datos sintéticos que simulan el dataset real
np.random.seed(42)
fechas = pd.date_range(start="1960-01-01", periods=108, freq="MS")
periodo = np.arange(108)

# Tendencia lineal + estacionalidad + ruido
tendencia = 10250 + 81 * periodo
estacionalidad = 2400 * np.sin(2 * np.pi * periodo / 12 - 1.5)
ruido = np.random.normal(0, 1500, 108)
ventas = tendencia + estacionalidad + ruido
ventas = ventas.astype(int)

df = pd.DataFrame({"periodo": periodo, "ventas": ventas}, index=fechas)
df.index.name = "mes"

print(f"Filas: {len(df)}")
print(f"Desde: {df.index.min().date()}")
print(f"Hasta: {df.index.max().date()}")
print(df.head())
```

---

## Parte A — Python

### Ejercicio A.1: Exploración y limpieza

**Tareas:**

1. Verificá que el índice sea de tipo `datetime64` y que la frecuencia esté definida. Si no lo está, asignásela con `df.index.freq = "MS"` o recreá el índice con `pd.date_range`.
2. Detectá si hay meses faltantes en el rango completo.
3. Creá la variable `periodo` con valores 0, 1, 2, ..., N−1.
4. Generá un primer gráfico de línea con título, etiquetas y grid.

**Código guía:**

```python
# 1. Verificar y arreglar frecuencia
print(f"Tipo de índice: {type(df.index)}")
print(f"Frecuencia: {df.index.freq}")

# Si freq es None, forzala
df = df.asfreq("MS")

# 2. Verificar meses faltantes
rango_completo = pd.date_range(start=df.index.min(), end=df.index.max(), freq="MS")
faltantes = rango_completo.difference(df.index)
print(f"Meses faltantes: {len(faltantes)}")

# 3. Crear periodo (si no existe)
if "periodo" not in df.columns:
    df["periodo"] = range(len(df))

# 4. Gráfico exploratorio
plt.figure(figsize=(12, 4))
plt.plot(df.index, df["ventas"], color="steelblue", linewidth=0.8)
plt.title("Ventas mensuales de autos — Quebec, 1960-1968")
plt.xlabel("Fecha")
plt.ylabel("Ventas")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()
```

**Verificación:** ¿El gráfico muestra una tendencia clara? ¿Hay ~9 picos visibles (uno por año)? ¿Algún valor parece extraño?

---

### Ejercicio A.2: Descomposición de la serie

**Tareas:**

1. Aplicá `seasonal_decompose` con modelo aditivo y período 12.
2. Graficá los cuatro paneles (original, tendencia, estacionalidad, residuo).
3. Interpretá cada panel escribiendo un comentario de una línea sobre lo que ves.

**Código guía:**

```python
# 1. Descomposición
resultado = seasonal_decompose(df["ventas"], model="additive", period=12)

# 2. Gráfico de cuatro paneles
fig, axes = plt.subplots(4, 1, figsize=(12, 8), sharex=True)

axes[0].plot(df.index, df["ventas"], color="steelblue", linewidth=0.8)
axes[0].set_title("Serie original")
axes[0].grid(True, alpha=0.3)

axes[1].plot(df.index, resultado.trend, color="darkorange", linewidth=1)
axes[1].set_title("Tendencia")
axes[1].grid(True, alpha=0.3)

axes[2].plot(df.index, resultado.seasonal, color="green", linewidth=0.8)
axes[2].set_title("Estacionalidad")
axes[2].grid(True, alpha=0.3)

axes[3].plot(df.index, resultado.resid, color="gray", linewidth=0.5)
axes[3].set_title("Residuo")
axes[3].grid(True, alpha=0.3)
axes[3].set_xlabel("Fecha")

plt.tight_layout()
plt.show()
```

**Verificación:** La tendencia debería ser suave y creciente. La estacionalidad debería mostrar un patrón repetitivo claro. El residuo debería oscilar alrededor de cero sin un patrón evidente.

---

### Ejercicio A.3: Modelo de solo tendencia

**Tareas:**

1. Entrená una regresión lineal usando solo `periodo` como predictor.
2. Obtené los coeficientes (intercepto y pendiente) y escribí la ecuación.
3. Calculá MAE y RMSE sobre todos los datos (entrenamiento).
4. Graficá la serie real y la línea de tendencia superpuestas.

**Código guía:**

```python
# 1. Entrenar modelo de solo tendencia
X_simple = df[["periodo"]]
y = df["ventas"]

modelo_simple = LinearRegression()
modelo_simple.fit(X_simple, y)

intercept = modelo_simple.intercept_
pendiente = modelo_simple.coef_[0]

print(f"Ventas = {intercept:.0f} + {pendiente:.0f} × periodo")

# 2. Métricas
predichos = modelo_simple.predict(X_simple)
mae = mean_absolute_error(y, predichos)
rmse = np.sqrt(mean_squared_error(y, predichos))

print(f"MAE:  {mae:.0f} autos")
print(f"RMSE: {rmse:.0f} autos")

# 3. Gráfico comparativo
plt.figure(figsize=(12, 4))
plt.plot(df.index, df["ventas"], color="steelblue", linewidth=0.8, label="Ventas reales")
plt.plot(df.index, predichos, color="darkorange", linewidth=1.5, label=f"Tendencia ({pendiente:.0f} autos/mes)")
plt.title("Modelo de solo tendencia")
plt.xlabel("Fecha")
plt.ylabel("Ventas")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()
```

**Verificación:** El MAE en este dataset simulado debería andar alrededor de 3,000-3,500 autos. La recta cruza por el medio de la nube de puntos pero ignora los picos estacionales.

---

### Ejercicio A.4: Modelo con términos trigonométricos

**Tareas:**

1. Creá las columnas `sin_mes` y `cos_mes` usando `periodo` y la fórmula con `2π/12`.
2. Entrená un modelo con tres predictores: `periodo`, `sin_mes` y `cos_mes`.
3. Calculá MAE y RMSE y comparalos con los del modelo simple. ¿Mejoraron?
4. Graficá los valores reales, la predicción del modelo simple y la predicción del modelo trigonométrico, todas juntas.

**Código guía:**

```python
# 1. Crear términos trigonométricos
df["sin_mes"] = df["periodo"].apply(lambda x: math.sin(x * 2 * math.pi / 12))
df["cos_mes"] = df["periodo"].apply(lambda x: math.cos(x * 2 * math.pi / 12))

# 2. Entrenar modelo
X_trig = df[["periodo", "sin_mes", "cos_mes"]]
y = df["ventas"]

modelo_trig = LinearRegression()
modelo_trig.fit(X_trig, y)

print(f"Intercepto:  {modelo_trig.intercept_:.0f}")
print(f"Periodo:     {modelo_trig.coef_[0]:.0f}")
print(f"Sin(mes):    {modelo_trig.coef_[1]:.0f}")
print(f"Cos(mes):    {modelo_trig.coef_[2]:.0f}")

# 3. Métricas
pred_trig = modelo_trig.predict(X_trig)
mae_trig = mean_absolute_error(y, pred_trig)
rmse_trig = np.sqrt(mean_squared_error(y, pred_trig))

print(f"\n--- Comparación ---")
print(f"Modelo simple:      MAE={mae:.0f}  RMSE={rmse:.0f}")
print(f"Modelo trigonométrico: MAE={mae_trig:.0f}  RMSE={rmse_trig:.0f}")
print(f"Mejora en RMSE:     {(1 - rmse_trig/rmse)*100:.1f}%")

# 4. Gráfico comparativo
pred_simple = modelo_simple.predict(X_simple)

plt.figure(figsize=(14, 5))
plt.plot(df.index, df["ventas"], color="gray", linewidth=0.5, alpha=0.7, label="Ventas reales")
plt.plot(df.index, pred_simple, color="steelblue", linewidth=1.2, label="Solo tendencia")
plt.plot(df.index, pred_trig, color="darkorange", linewidth=1.2, label="Tendencia + estacionalidad")
plt.title("Comparación de modelos de pronóstico")
plt.xlabel("Fecha")
plt.ylabel("Ventas")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()
```

**Verificación:** El modelo trigonométrico debería reducir el RMSE en un 25-35% comparado con el modelo simple. Visualmente, la línea naranja debería ondular persiguiendo los picos y valles de los datos reales.

---

### Ejercicio A.5: División entrenamiento/prueba y selección de modelo

**Tareas:**

1. Dividí el dataset en entrenamiento (primeros 81 meses) y prueba (últimos 27 meses). **No uses división aleatoria.**
2. Entrená tres modelos en entrenamiento: simple (1 var), trigonométrico (3 vars) y complejo (5+ vars con términos cuadráticos y más).
3. Evaluá los tres modelos en prueba. ¿Cuál tiene menor RMSE?
4. Reentrená el mejor modelo con todos los datos.
5. Pronosticá los próximos 12 meses y graficá la serie histórica + pronóstico con una banda de incertidumbre (± RMSE).

**Código guía:**

```python
# 1. División temporal
corte = 81
train = df.iloc[:corte]
test = df.iloc[corte:]

X_train_simple = train[["periodo"]]
X_train_trig = train[["periodo", "sin_mes", "cos_mes"]]

# Modelo complejo: agregamos periodo^2, log(periodo) y extras
train_c = train.copy()
train_c["periodo2"] = train_c["periodo"] ** 2
train_c["periodo3"] = train_c["periodo"] ** 3
train_c["sqrt_periodo"] = np.sqrt(train_c["periodo"] + 1)
X_train_complejo = train_c[["periodo", "sin_mes", "cos_mes", "periodo2", "periodo3", "sqrt_periodo"]]

y_train = train["ventas"]

# 2. Entrenar los tres modelos
modelo_s = LinearRegression().fit(X_train_simple, y_train)
modelo_t = LinearRegression().fit(X_train_trig, y_train)
modelo_c = LinearRegression().fit(X_train_complejo, y_train)

# 3. Evaluar en prueba
X_test_simple = test[["periodo"]]
X_test_trig = test[["periodo", "sin_mes", "cos_mes"]]

test_c = test.copy()
test_c["periodo2"] = test_c["periodo"] ** 2
test_c["periodo3"] = test_c["periodo"] ** 3
test_c["sqrt_periodo"] = np.sqrt(test_c["periodo"] + 1)
X_test_complejo = test_c[["periodo", "sin_mes", "cos_mes", "periodo2", "periodo3", "sqrt_periodo"]]

y_test = test["ventas"]

rmse_s = np.sqrt(mean_squared_error(y_test, modelo_s.predict(X_test_simple)))
rmse_t = np.sqrt(mean_squared_error(y_test, modelo_t.predict(X_test_trig)))
rmse_c = np.sqrt(mean_squared_error(y_test, modelo_c.predict(X_test_complejo)))

print(f"RMSE en prueba — Modelo simple:         {rmse_s:.0f}")
print(f"RMSE en prueba — Modelo trigonométrico: {rmse_t:.0f}")
print(f"RMSE en prueba — Modelo complejo:        {rmse_c:.0f}")

mejor_rmse = min(rmse_s, rmse_t, rmse_c)
if mejor_rmse == rmse_t:
    print("\n>>> El modelo trigonométrico es el mejor.")
    modelo_final = LinearRegression()
    X_full = df[["periodo", "sin_mes", "cos_mes"]]
    modelo_final.fit(X_full, df["ventas"])
    rmse_final = rmse_t
elif mejor_rmse == rmse_s:
    print("\n>>> El modelo simple es el mejor.")
    modelo_final = LinearRegression()
    X_full = df[["periodo"]]
    modelo_final.fit(X_full, df["ventas"])
    rmse_final = rmse_s
else:
    print("\n>>> El modelo complejo es el mejor (poco probable).")
    modelo_final = modelo_c
    rmse_final = rmse_c

# 4. Pronosticar 12 meses a futuro
ultimo = df["periodo"].iloc[-1]
futuros = np.arange(ultimo + 1, ultimo + 13)
fechas_futuras = pd.date_range(start=df.index[-1] + pd.DateOffset(months=1), periods=12, freq="MS")

X_futuro = pd.DataFrame({
    "periodo": futuros,
    "sin_mes": [math.sin(p * 2 * math.pi / 12) for p in futuros],
    "cos_mes": [math.cos(p * 2 * math.pi / 12) for p in futuros]
})

pronostico = modelo_final.predict(X_futuro)

# 5. Gráfico final con banda de incertidumbre
plt.figure(figsize=(14, 5))

plt.plot(df.index, df["ventas"], color="steelblue", linewidth=0.8, label="Histórico")
plt.plot(fechas_futuras, pronostico, color="darkorange", linewidth=1.5, label="Pronóstico")
plt.fill_between(
    fechas_futuras,
    pronostico - rmse_final,
    pronostico + rmse_final,
    color="darkorange", alpha=0.15, label=f"± RMSE (±{rmse_final:.0f})"
)

plt.axvline(x=df.index[corte], color="gray", linestyle="--", alpha=0.5, label="Inicio de prueba")

plt.title(f"Pronóstico de ventas — próximos 12 meses (RMSE: {rmse_final:.0f} autos)")
plt.xlabel("Fecha")
plt.ylabel("Ventas")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

# 6. Imprimir la tabla de pronóstico
print("\n--- Pronóstico a 12 meses ---")
for fecha, valor in zip(fechas_futuras, pronostico):
    print(f"{fecha.strftime('%Y-%m')}: {valor:.0f} autos ± {rmse_final:.0f}")
```

**Verificación:**
- El RMSE de prueba del modelo trigonométrico debería ser menor que el del simple.
- El RMSE de prueba del modelo complejo probablemente sea mayor que ambos (sobreajuste).
- La banda de incertidumbre en el gráfico muestra el rango donde esperamos que caigan ~68% de los valores reales.

---

### Ejercicio A.6: Trabajar con datos de panel

**Tareas:**

1. Creá un dataset de panel sintético con 3 cohortes de clientes SaaS, cada una observada durante 6 meses.
2. Calculá la retención mensual de cada cohorte.
3. Graficá las curvas de retención de las tres cohortes en un mismo gráfico para compararlas.

**Código guía:**

```python
# 1. Crear panel sintético
np.random.seed(42)
meses = 6
clientes_por_cohorte = 100

datos = []
for cohorte in ["Ene 2024", "Feb 2024", "Mar 2024"]:
    # Cada cohorte arranca con un MRR base distinto
    if cohorte == "Ene 2024":
        mrr_inicial = 50000
    elif cohorte == "Feb 2024":
        mrr_inicial = 43000
    else:
        mrr_inicial = 60000

    # Cada mes perdemos un % aleatorio de clientes
    perdida_mensual = np.random.uniform(0.03, 0.08)
    for mes in range(meses):
        if mes == 0:
            mrr = mrr_inicial
        else:
            mrr = mrr * (1 - perdida_mensual + np.random.uniform(-0.02, 0.02))

        retencion = mrr / mrr_inicial * 100
        datos.append({"cohorte": cohorte, "mes": mes, "mrr": round(mrr, 0), "retencion": round(retencion, 1)})

df_panel = pd.DataFrame(datos)

# Mostrar la estructura del panel
print("Muestra de datos de panel:")
print(df_panel.head(12))

# 2. Calcular retención por cohorte
retencion_cohorte = df_panel.pivot(index="mes", columns="cohorte", values="retencion")
print("\nRetención (%) por cohorte y mes desde registro:")
print(retencion_cohorte)

# 3. Gráfico comparativo de retención
plt.figure(figsize=(10, 5))
for cohorte in df_panel["cohorte"].unique():
    datos_cohorte = df_panel[df_panel["cohorte"] == cohorte]
    plt.plot(datos_cohorte["mes"], datos_cohorte["retencion"],
             marker="o", linewidth=1.5, label=cohorte)

plt.title("Retención de MRR por cohorte de adquisición")
plt.xlabel("Meses desde el registro")
plt.ylabel("MRR retenido (%)")
plt.ylim(50, 105)
plt.legend()
plt.grid(True, alpha=0.3)
plt.axhline(y=80, color="red", linestyle="--", alpha=0.5, label="Límite saludable (80%)")
plt.tight_layout()
plt.show()
```

**Verificación:** Las tres curvas deberían mostrar un descenso gradual. La pendiente de cada curva te dice qué tan rápido se está perdiendo MRR en esa cohorte. Compará visualmente las cohortes: ¿cuál retiene mejor? ¿Hay una tendencia de mejora entre cohortes?

---

## Parte B — Excel

Ahora vas a hacer lo mismo pero en Excel. Este ejercicio te prepara para situaciones donde Python no está disponible o donde tu audiencia espera un entregable en Excel.

---

### Ejercicio B.1: Gráfico de línea temporal y línea de tendencia

**Tareas:**

1. Abrí Excel y creá tres columnas: `Periodo` (0, 1, 2, ..., 107), `Fecha` (enero 1960 a diciembre 1968) y `Ventas` (los valores simulados del ejercicio A.1).

   Para simular los datos en Excel, podés usar esta fórmula para la columna Ventas (suponiendo que el periodo está en A2):
   ```
   =10250 + 81*A2 + 2400*SENO(2*PI()*A2/12 - 1.5) + ALEATORIO.ENTRE(-1500, 1500)
   ```

2. Creá un gráfico de líneas con `Fecha` en el eje X y `Ventas` en el eje Y.

3. Agregá una **línea de tendencia lineal** al gráfico:
   - Clic derecho sobre la serie de datos → **Agregar línea de tendencia**.
   - Elegí **Lineal**.
   - Marcá la casilla **Presentar ecuación en el gráfico**.
   - Marcá la casilla **Presentar el valor R cuadrado en el gráfico**.

4. La ecuación que muestra Excel debería ser similar a: `y = 81x + 10250`, donde la pendiente es la tendencia mensual.

---

### Ejercicio B.2: Descomposición manual con medias móviles

**Tareas:**

1. En una nueva columna, calculá la **media móvil de 12 meses** para estimar la tendencia. La fórmula para la fila 13 (que corresponde a enero de 1961) es:
   ```
   =PROMEDIO(C2:C13)
   ```
   Arrastrá esta fórmula hasta el final. Los primeros 5 y últimos 6 valores van a quedar parciales; los finales los descartamos.

2. Para centrar la media móvil (ya que 12 es par), calculá el promedio de cada par consecutivo de medias móviles en otra columna:
   ```
   =PROMEDIO(D13:D14)
   ```
   Esto centra el valor entre junio y julio.

3. En una columna aparte, calculá el componente estacional + residuo restando la tendencia centrada de las ventas originales:
   ```
   =C14 - E14
   ```

4. Para obtener la estacionalidad pura, creá una tabla auxiliar que promedie los desvíos para cada mes del año (todos los eneros juntos, todos los febreros juntos, etc.).

---

### Ejercicio B.3: Modelo de pronóstico con regresión en Excel

**Tareas:**

1. Creá las columnas auxiliares `sin_mes` y `cos_mes` con las fórmulas:
   ```
   =SENO(2*PI()*A2/12)    [para sin_mes]
   =COS(2*PI()*A2/12)     [para cos_mes]
   ```

2. Usá la herramienta de **Regresión** del Analysis ToolPak:
   - Si no la tenés habilitada: Archivo → Opciones → Complementos → Ir → Analysis ToolPak.
   - En la pestaña **Datos** → **Análisis de datos** → **Regresión**.
   - **Rango Y de entrada:** columna de Ventas.
   - **Rango X de entrada:** columnas de Periodo, sin_mes y cos_mes (las tres juntas).
   - Marcá **En una hoja nueva** y aceptá.

3. Interpretá la salida:
   - **Coeficientes:** son β₀ (intercepto), β₁ (periodo), β₂ (sin_mes), β₃ (cos_mes).
   - **R cuadrado ajustado:** qué proporción de la varianza explica el modelo.
   - **Valor p:** si cada coeficiente es estadísticamente significativo (deberían serlo todos con 108 datos).

4. En una nueva columna, calculá los valores predichos usando los coeficientes de la regresión:
   ```
   = INTERCEPTO + B1*Periodo + B2*sin_mes + B3*cos_mes
   ```
   (reemplazá INTERCEPTO, B1, B2, B3 con los valores numéricos de la tabla de coeficientes).

5. Calculá el RMSE en Excel:
   ```
   =RAIZ(SUMA.CUADRADOS(Rango_Ventas - Rango_Predichos) / CONTAR(Rango_Ventas))
   ```

---

### Ejercicio B.4: Pronóstico a futuro con el modelo

**Tareas:**

1. Extendé la columna `Periodo` 12 filas más (108 a 119) con sus fechas correspondientes (enero a diciembre de 1969).

2. Extendé las columnas `sin_mes` y `cos_mes` con las mismas fórmulas.

3. Calculá los valores predichos para esos 12 meses futuros usando los coeficientes de la regresión.

4. Creá un gráfico final que muestre:
   - **Ventas históricas** (azul, línea fina).
   - **Predicción del modelo sobre datos históricos** (naranja, línea fina).
   - **Pronóstico a futuro** (rojo, línea más gruesa).
   - Una línea vertical punteada separando el pasado del futuro.

---

### Ejercicio B.5: Interpretación para la gerencia

Escribí en la misma hoja de Excel un cuadro de texto con el siguiente análisis:

1. **Tendencia detectada:** ¿las ventas están subiendo o bajando? ¿A qué ritmo mensual?
2. **Estacionalidad detectada:** ¿en qué meses se vende más? ¿En cuáles menos?
3. **Calidad del modelo:** ¿cuál es el RMSE? ¿Qué significa en términos de negocio?
4. **Pronóstico puntual:** ¿cuánto se espera vender en enero y en julio de 1969?
5. **Riesgo del pronóstico:** ¿qué factores externos podrían hacer que el pronóstico falle?

---

## Verificación final de la práctica

Al completar esta sección deberías poder:

- [ ] Cargar una serie temporal en Python con `parse_dates` e `index_col`, verificando la frecuencia.
- [ ] Descomponer una serie con `seasonal_decompose` e interpretar los cuatro paneles.
- [ ] Crear las columnas `sin_mes` y `cos_mes` para modelar estacionalidad.
- [ ] Entrenar, evaluar y comparar modelos de pronóstico con división temporal (no aleatoria).
- [ ] Pronosticar valores futuros y visualizarlos con banda de incertidumbre.
- [ ] Crear un gráfico de línea temporal en Excel con línea de tendencia.
- [ ] Ejecutar una regresión con términos trigonométricos en Excel usando Analysis ToolPak.
- [ ] Interpretar los resultados de un pronóstico para traducirlos a recomendaciones de negocio.
- [ ] Construir y graficar curvas de retención de cohortes a partir de datos de panel.

Si podés marcar todos estos casilleros, estás listo para el test de autoevaluación.

---
⬅ [Anterior: 9.4 Introducción a datos de panel](04-introduccion-a-datos-de-panel.md)

