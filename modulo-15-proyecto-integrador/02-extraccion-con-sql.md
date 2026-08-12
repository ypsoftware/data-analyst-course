# 15.2: Extracción con SQL

**Concepto:** generar la base de datos sintética, escribir las consultas SQL que extraen los subconjuntos de datos necesarios para cada pregunta de negocio, y exportarlos a CSV para el análisis en Python.

> ⬅ [Anterior: 15.1 El caso de negocio](01-el-caso-de-negocio.md) &nbsp; | &nbsp; ▶ [Siguiente: 15.3 Limpieza y transformación](03-limpieza-y-transformacion-en-python.md)

---

## Paso 0: Generar los datos

Antes de escribir una sola consulta, necesitás datos. El script de abajo genera una base de datos SQLite (`lumina_store.db`) con datos sintéticos pero realistas. Los datos incluyen:

- **3 años y medio de operación:** enero 2022 a junio 2025.
- **~12.000 clientes** registrados en ese período.
- **~8.000 productos** en tres categorías con precios y costos realistas.
- **~95.000 órdenes** con sus detalles (cada orden tiene entre 1 y 5 productos).
- **~6.000 devoluciones** (aproximadamente 6-7% de las órdenes, con variación por categoría).
- **42 meses de gastos de marketing** por canal.

El script también introduce intencionalmente algunos problemas de calidad de datos que vas a tener que detectar y tratar en la sección 15.3:

- **Valores nulos:** aproximadamente 3% de las fechas de nacimiento son NULL. Un 1% de los `precio_unitario` en detalle_ordenes son NULL (representan un error de carga del sistema).
- **Duplicados:** hay ~50 órdenes duplicadas (error del sistema de facturación que generó dos registros para la misma compra).
- **Outliers:** algunas órdenes tienen `monto_total` exageradamente alto por un bug en el cálculo de impuestos. Unos pocos productos tienen `precio_costo` = 0 por un error de carga.
- **Clientes con datos inconsistentes:** unos pocos clientes tienen `fecha_registro` posterior a su primera orden (error de migración de datos).

Creá un archivo `generar_datos.py` en tu carpeta de trabajo con el siguiente contenido:

```python
"""
Genera la base de datos sintetica de Lumina Store.
Ejecutar una sola vez: python generar_datos.py
Produce: lumina_store.db (SQLite)
"""

import sqlite3
import random
import datetime
import numpy as np
import pandas as pd

random.seed(42)
np.random.seed(42)

DB = "lumina_store.db"

# ── Parámetros ──────────────────────────────────────────────

FECHA_INICIO = datetime.date(2022, 1, 1)
FECHA_FIN = datetime.date(2025, 6, 30)
MESES = []
cursor = datetime.date(2022, 1, 1)
while cursor <= datetime.date(2025, 6, 1):
    MESES.append(cursor)
    # siguiente mes
    if cursor.month == 12:
        cursor = datetime.date(cursor.year + 1, 1, 1)
    else:
        cursor = datetime.date(cursor.year, cursor.month + 1, 1)

N_CLIENTES = 12_000
N_PRODUCTOS = 8_000
N_ORDENES = 95_000

# ── Categorías / subcategorías / canales ───────────────────

CATEGORIAS = {
    "tecnologia": {
        "subcategorias": ["auriculares", "parlantes", "cargadores", "teclados",
                          "mouse", "webcams", "cables_hdmi", "pendrives",
                          "fundas_tablet", "soportes_celular", "power_banks",
                          "adaptadores", "hub_usb", "microfonos", "stream_decks"],
        "precio_base": (15, 250),
        "costo_pct": (0.40, 0.65),
    },
    "hogar": {
        "subcategorias": ["lamparas", "organizadores", "utensilios_cocina",
                          "decoracion", "textiles", "banio", "jardin",
                          "velas", "espejos", "cuadros", "alfombras",
                          "cortinas", "estanterias", "escritorios", "sillas"],
        "precio_base": (8, 180),
        "costo_pct": (0.30, 0.55),
    },
    "moda": {
        "subcategorias": ["remeras", "mochilas", "gorras", "accesorios",
                          "billeteras", "cinturones", "anteojos_sol",
                          "bufandas", "guantes", "bolsos", "riñoneras",
                          "lentes", "relojes", "carteras", "panuelos"],
        "precio_base": (10, 120),
        "costo_pct": (0.25, 0.50),
    },
}

CANALES = ["google_ads", "facebook_ads", "email", "organico", "referido"]
PESOS_CANAL = [0.32, 0.24, 0.14, 0.20, 0.10]

PROVINCIAS_CIUDADES = {
    "Buenos Aires": ["La Plata", "Mar del Plata", "Bahia Blanca", "Tandil", "San Nicolas"],
    "CABA": ["Palermo", "Belgrano", "Caballito", "Villa Urquiza", "San Telmo"],
    "Cordoba": ["Cordoba Capital", "Villa Carlos Paz", "Rio Cuarto", "Villa Maria", "Alta Gracia"],
    "Santa Fe": ["Rosario", "Santa Fe Capital", "Rafaela", "Venado Tuerto", "Reconquista"],
    "Mendoza": ["Mendoza Capital", "San Rafael", "Godoy Cruz", "Maipu", "Lujan de Cuyo"],
    "Tucuman": ["San Miguel de Tucuman", "Tafi Viejo", "Yerba Buena", "Concepcion", "Monteros"],
    "Neuquen": ["Neuquen Capital", "Cutral Co", "Zapala", "San Martin de los Andes", "Plottier"],
    "Chubut": ["Comodoro Rivadavia", "Trelew", "Puerto Madryn", "Esquel", "Rawson"],
}

METODOS_PAGO = ["tarjeta_credito", "tarjeta_debito", "transferencia", "billetera"]
PESOS_PAGO = [0.45, 0.25, 0.18, 0.12]
COSTO_ENVIO_BASE = 350.0

MOTIVOS_DEVOLUCION = ["defectuoso", "no_era_lo_esperado", "talle_erroneo",
                      "llego_tarde", "otro"]
PESOS_MOTIVO = [0.28, 0.32, 0.18, 0.12, 0.10]


def random_date(start, end):
    delta = (end - start).days
    return start + datetime.timedelta(days=random.randint(0, delta))


def main():
    conn = sqlite3.connect(DB)
    cur = conn.cursor()

    # ── Crear tablas ────────────────────────────────────────

    cur.executescript("""
    DROP TABLE IF EXISTS detalle_ordenes;
    DROP TABLE IF EXISTS devoluciones;
    DROP TABLE IF EXISTS ordenes;
    DROP TABLE IF EXISTS productos;
    DROP TABLE IF EXISTS clientes;
    DROP TABLE IF EXISTS gastos_marketing;
    DROP TABLE IF EXISTS proveedores;

    CREATE TABLE proveedores (
        proveedor_id INTEGER PRIMARY KEY,
        nombre VARCHAR(200),
        pais VARCHAR(50),
        tiempo_entrega_dias INTEGER
    );

    CREATE TABLE clientes (
        cliente_id INTEGER PRIMARY KEY,
        fecha_registro DATE,
        ciudad VARCHAR(100),
        provincia VARCHAR(100),
        canal_adquisicion VARCHAR(50),
        fecha_nacimiento DATE
    );

    CREATE TABLE productos (
        producto_id INTEGER PRIMARY KEY,
        nombre VARCHAR(200),
        categoria VARCHAR(50),
        subcategoria VARCHAR(100),
        precio_costo DECIMAL(10,2),
        precio_venta DECIMAL(10,2),
        proveedor_id INTEGER,
        activo BOOLEAN DEFAULT 1,
        FOREIGN KEY (proveedor_id) REFERENCES proveedores(proveedor_id)
    );

    CREATE TABLE ordenes (
        orden_id INTEGER PRIMARY KEY,
        cliente_id INTEGER,
        fecha_orden TIMESTAMP,
        estado VARCHAR(30) DEFAULT 'completada',
        monto_total DECIMAL(10,2),
        metodo_pago VARCHAR(30),
        envio_costo DECIMAL(10,2),
        FOREIGN KEY (cliente_id) REFERENCES clientes(cliente_id)
    );

    CREATE TABLE detalle_ordenes (
        detalle_id INTEGER PRIMARY KEY,
        orden_id INTEGER,
        producto_id INTEGER,
        cantidad INTEGER DEFAULT 1,
        precio_unitario DECIMAL(10,2),
        descuento DECIMAL(5,2) DEFAULT 0,
        FOREIGN KEY (orden_id) REFERENCES ordenes(orden_id),
        FOREIGN KEY (producto_id) REFERENCES productos(producto_id)
    );

    CREATE TABLE devoluciones (
        devolucion_id INTEGER PRIMARY KEY,
        orden_id INTEGER,
        producto_id INTEGER,
        fecha_devolucion DATE,
        cantidad INTEGER DEFAULT 1,
        motivo VARCHAR(100),
        monto_reembolsado DECIMAL(10,2),
        FOREIGN KEY (orden_id) REFERENCES ordenes(orden_id),
        FOREIGN KEY (producto_id) REFERENCES productos(producto_id)
    );

    CREATE TABLE gastos_marketing (
        gasto_id INTEGER PRIMARY KEY,
        canal VARCHAR(50),
        mes DATE,
        monto DECIMAL(10,2),
        impresiones INTEGER,
        clicks INTEGER
    );
    """)

    # ── Proveedores ────────────────────────────────────────

    proveedores = []
    paises = ["Argentina", "Argentina", "Argentina", "Brasil", "China", "China", "EEUU"]
    for i in range(1, 41):
        proveedores.append((
            i,
            f"Proveedor {i:02d}",
            random.choice(paises),
            random.randint(2, 45)
        ))
    cur.executemany(
        "INSERT INTO proveedores VALUES (?, ?, ?, ?)", proveedores
    )

    # ── Productos ──────────────────────────────────────────

    productos = []
    prod_id = 0
    for cat, info in CATEGORIAS.items():
        n_sub = len(info["subcategorias"])
        # Distribuir productos entre subcategorías
        productos_por_cat = N_PRODUCTOS // 3
        if cat == "tecnologia":
            productos_por_cat += N_PRODUCTOS % 3
        for sub in info["subcategorias"]:
            n_prod_sub = max(2, productos_por_cat // n_sub)
            for _ in range(n_prod_sub):
                prod_id += 1
                precio_venta = round(random.uniform(*info["precio_base"]), 2)
                pct_costo = random.uniform(*info["costo_pct"])
                precio_costo = round(precio_venta * pct_costo, 2)

                # Introducir algunos errores de carga (<1% con costo 0)
                if random.random() < 0.008:
                    precio_costo = 0.0

                activo = random.random() > 0.12
                proveedor_id = random.randint(1, 40)

                productos.append((
                    prod_id,
                    f"{sub.replace('_', ' ').title()} {random.choice(['Pro','Plus','Max','Lite','Standard'])}",
                    cat,
                    sub,
                    precio_costo,
                    precio_venta,
                    proveedor_id,
                    activo
                ))

    # Rellenar hasta N_PRODUCTOS
    while len(productos) < N_PRODUCTOS:
        prod_id += 1
        cat = random.choice(list(CATEGORIAS.keys()))
        info = CATEGORIAS[cat]
        sub = random.choice(info["subcategorias"])
        precio_venta = round(random.uniform(*info["precio_base"]), 2)
        pct_costo = random.uniform(*info["costo_pct"])
        precio_costo = round(precio_venta * pct_costo, 2)
        if random.random() < 0.008:
            precio_costo = 0.0
        activo = random.random() > 0.12
        proveedor_id = random.randint(1, 40)
        productos.append((
            prod_id,
            f"{sub.replace('_', ' ').title()} {random.choice(['Pro','Plus','Max','Lite','Standard'])}",
            cat, sub, precio_costo, precio_venta, proveedor_id, activo
        ))

    cur.executemany(
        "INSERT INTO productos VALUES (?, ?, ?, ?, ?, ?, ?, ?)", productos
    )
    print(f"  {len(productos)} productos insertados")

    # ── Clientes ───────────────────────────────────────────

    clientes_rows = []
    # Para simular crecimiento, mas clientes se registran en meses recientes
    for i in range(1, N_CLIENTES + 1):
        # El 70% de clientes en la segunda mitad del periodo
        if random.random() < 0.7:
            fecha_reg = random_date(
                datetime.date(2023, 7, 1),
                datetime.date(2025, 6, 1)
            )
        else:
            fecha_reg = random_date(FECHA_INICIO, datetime.date(2023, 6, 30))

        provincia = random.choice(list(PROVINCIAS_CIUDADES.keys()))
        ciudad = random.choice(PROVINCIAS_CIUDADES[provincia])
        canal = random.choices(CANALES, weights=PESOS_CANAL, k=1)[0]

        # ~3% sin fecha de nacimiento
        if random.random() < 0.03:
            fecha_nac = None
        else:
            fecha_nac = random_date(
                datetime.date(1960, 1, 1),
                datetime.date(2004, 12, 31)
            )

        clientes_rows.append((i, fecha_reg, ciudad, provincia, canal, fecha_nac))

    cur.executemany(
        "INSERT INTO clientes VALUES (?, ?, ?, ?, ?, ?)", clientes_rows
    )
    print(f"  {len(clientes_rows)} clientes insertados")

    # ── Ganancias por canal a lo largo del tiempo (para sesgar ordenes) ──

    # google_ads tiende a traer clientes de menor ticket promedio
    # email tiende a traer clientes que repiten mas
    # organico es variado
    canal_ticket_bias = {
        "google_ads": 0.85,
        "facebook_ads": 0.95,
        "email": 1.10,
        "organico": 1.0,
        "referido": 1.05,
    }

    # ── Ordenes y detalle_ordenes ──────────────────────────

    ordenes_rows = []
    detalle_rows = []
    detalle_pk = 0

    # IDs de clientes activos para asignar ordenes
    clientes_ids = list(range(1, N_CLIENTES + 1))

    # Estacionalidad: multiplicador mensual (pico en dic, valle en feb)
    def factor_estacional(mes):
        """Retorna multiplicador de volumen de ventas para un mes dado."""
        factores = {
            1: 1.05, 2: 0.80, 3: 1.00, 4: 0.95,
            5: 1.10, 6: 1.05, 7: 1.00, 8: 0.90,
            9: 0.95, 10: 1.05, 11: 1.15, 12: 1.30
        }
        return factores[mes]

    # Tendencia: mas ordenes hacia el final del periodo
    for mes in MESES:
        base_ordenes_mes = int(N_ORDENES / len(MESES) * factor_estacional(mes.month))
        # Agregar tendencia creciente atenuada
        meses_transcurridos = (mes.year - 2022) * 12 + mes.month
        factor_tendencia = 1.0 + (meses_transcurridos / len(MESES)) * 0.8
        n_ordenes_mes = int(base_ordenes_mes * factor_tendencia)

        for _ in range(n_ordenes_mes):
            if len(ordenes_rows) >= N_ORDENES:
                break

            orden_id = len(ordenes_rows) + 1
            cliente_id = random.choice(clientes_ids)

            # Fecha de la orden dentro del mes
            ultimo_dia = 28
            if mes.month == 2:
                ultimo_dia = 28
            elif mes.month in (4, 6, 9, 11):
                ultimo_dia = 30
            else:
                ultimo_dia = 31
            dia = random.randint(1, ultimo_dia)
            hora = random.randint(8, 23)
            minuto = random.randint(0, 59)
            fecha_orden = datetime.datetime(
                mes.year, mes.month, dia, hora, minuto
            )

            # N productos por orden (distribucion sesgada: la mayoria compra 1 o 2)
            n_productos = random.choices(
                [1, 2, 3, 4, 5], weights=[0.40, 0.30, 0.15, 0.10, 0.05], k=1
            )[0]

            estado = random.choices(
                ["completada", "cancelada", "reembolsada"],
                weights=[0.92, 0.05, 0.03], k=1
            )[0]

            metodo_pago = random.choices(
                METODOS_PAGO, weights=PESOS_PAGO, k=1
            )[0]

            envio_costo = round(COSTO_ENVIO_BASE * random.uniform(0.5, 1.5), 2)

            # Calcular monto_total sumando los detalles
            monto_total = 0.0
            for _ in range(n_productos):
                detalle_pk += 1
                prod = random.choice(productos)
                prod_id_real = prod[0]
                precio_unitario = prod[5]  # precio_venta

                # A veces hay descuento
                descuento = 0.0
                if random.random() < 0.25:
                    descuento = round(random.uniform(5, 30), 2)
                    precio_unitario = round(precio_unitario * (1 - descuento / 100), 2)

                cantidad = random.choices([1, 2, 3], weights=[0.80, 0.15, 0.05], k=1)[0]

                # ~1% de registros con precio_unitario NULL (error de carga)
                precio_final = precio_unitario if random.random() > 0.01 else None

                detalle_rows.append((
                    detalle_pk, orden_id, prod_id_real,
                    cantidad, precio_final, descuento
                ))
                if precio_final is not None:
                    monto_total += precio_final * cantidad

            # Agregar envio al total
            monto_total = round(monto_total + envio_costo, 2)

            # ~0.5% de outliers de monto (bug de calculo de impuestos)
            if random.random() < 0.005:
                monto_total = round(monto_total * random.uniform(3, 8), 2)

            # ~0.5% de registros con monto_total NULL
            if random.random() < 0.005:
                monto_total = None

            ordenes_rows.append((
                orden_id, cliente_id, fecha_orden,
                estado, monto_total, metodo_pago, envio_costo
            ))

    # ── Introducir inconsistencias: unos pocos clientes con
    #     fecha_registro > fecha_orden (error de migracion) ──
    for i in range(1, 31):
        idx = random.randint(0, len(ordenes_rows) - 1)
        oid, cid, f_orden, est, monto, mpago, envio = ordenes_rows[idx]
        cliente_row = clientes_rows[cid - 1]
        nueva_fecha_reg = f_orden.date() + datetime.timedelta(days=random.randint(5, 30))
        clientes_rows[cid - 1] = (
            cid, nueva_fecha_reg, cliente_row[2],
            cliente_row[3], cliente_row[4], cliente_row[5]
        )

    # ── Introducir ~50 ordenes duplicadas ──────────────────
    duplicadas = []
    for _ in range(50):
        idx = random.randint(0, len(ordenes_rows) - 1)
        oid, cid, f_orden, est, monto, mpago, envio = ordenes_rows[idx]
        nuevo_id = len(ordenes_rows) + len(duplicadas) + 1
        duplicadas.append((nuevo_id, cid, f_orden, est, monto, mpago, envio))
        # Duplicar detalles tambien
        for d in detalle_rows:
            if d[1] == oid:
                detalle_pk += 1
                detalle_rows.append((
                    detalle_pk, nuevo_id, d[2], d[3], d[4], d[5]
                ))
    ordenes_rows.extend(duplicadas)

    # ── Insertar ordenes ───────────────────────────────────

    cur.executemany(
        "INSERT INTO ordenes VALUES (?, ?, ?, ?, ?, ?, ?)", ordenes_rows
    )
    print(f"  {len(ordenes_rows)} ordenes insertadas")

    # ── Insertar detalles ──────────────────────────────────

    cur.executemany(
        "INSERT INTO detalle_ordenes VALUES (?, ?, ?, ?, ?, ?)", detalle_rows
    )
    print(f"  {detalle_pk} detalles de orden insertados")

    # ── Devoluciones ───────────────────────────────────────
    # Las devoluciones dependen de categoria:
    #   moda: ~10% de devolucion (talle, no era lo esperado)
    #   tecnologia: ~5% (defectuoso)
    #   hogar: ~4%

    devolucion_pk = 0
    devoluciones_rows = []

    # Mapa producto_id -> categoria (para sesgar)
    prod_cat = {p[0]: p[2] for p in productos}

    tasa_devolucion = {
        "tecnologia": 0.05,
        "hogar": 0.04,
        "moda": 0.10,
    }
    motivos_por_cat = {
        "tecnologia": [0.40, 0.25, 0.05, 0.15, 0.15],
        "hogar": [0.20, 0.40, 0.00, 0.20, 0.20],
        "moda": [0.10, 0.25, 0.45, 0.10, 0.10],
    }

    for det in detalle_rows:
        det_id, ord_id, prod_id, cant, precio, desc = det
        cat = prod_cat.get(prod_id, "hogar")
        if random.random() < tasa_devolucion[cat]:
            devolucion_pk += 1
            orden_row = ordenes_rows[ord_id - 1] if ord_id <= len(ordenes_rows) else None
            if orden_row:
                fecha_ord = orden_row[2]
                if isinstance(fecha_ord, str):
                    fecha_ord = datetime.datetime.fromisoformat(fecha_ord)
                fecha_dev = fecha_ord + datetime.timedelta(days=random.randint(2, 25))
                if isinstance(fecha_dev, datetime.datetime):
                    fecha_dev = fecha_dev.date()
            else:
                fecha_dev = datetime.date(2025, 1, 15)

            cant_dev = min(cant, random.choices([1, cant], weights=[0.85, 0.15], k=1)[0])

            pesos_mot = motivos_por_cat.get(cat, PESOS_MOTIVO)
            motivo = random.choices(MOTIVOS_DEVOLUCION, weights=pesos_mot, k=1)[0]

            monto_reemb = round((precio if precio else 50.0) * cant_dev, 2)

            devoluciones_rows.append((
                devolucion_pk, ord_id, prod_id,
                fecha_dev, cant_dev, motivo, monto_reemb
            ))

    cur.executemany(
        "INSERT INTO devoluciones VALUES (?, ?, ?, ?, ?, ?, ?)", devoluciones_rows
    )
    print(f"  {devolucion_pk} devoluciones insertadas")

    # ── Gastos de marketing ────────────────────────────────

    gastos_pk = 0
    gastos_rows = []
    # Creciente: a mas reciente, mas gasto
    for mes in MESES:
        meses_transcurridos = (mes.year - 2022) * 12 + mes.month
        factor_vol = 1.0 + (meses_transcurridos / len(MESES)) * 2.0
        for canal, gasto_base in [
            ("google_ads", 80000), ("facebook_ads", 55000),
            ("email", 15000), ("influencers", 25000)
        ]:
            gastos_pk += 1
            # Agregar ruido aleatorio y pico estacional en Nov/Dic
            factor_est = 1.5 if mes.month in (11, 12) else 1.0
            monto = round(gasto_base * factor_vol * factor_est * random.uniform(0.85, 1.15), 2)
            impresiones = int(monto * random.uniform(0.8, 1.5))
            clicks = int(impresiones * random.uniform(0.01, 0.05)) if canal != "influencers" else 0
            gastos_rows.append((gastos_pk, canal, mes, monto, impresiones, clicks))

    cur.executemany(
        "INSERT INTO gastos_marketing VALUES (?, ?, ?, ?, ?, ?)", gastos_rows
    )
    print(f"  {gastos_pk} registros de gastos de marketing insertados")

    # ── Guardar ────────────────────────────────────────────

    conn.commit()
    conn.close()
    print(f"\nBase de datos '{DB}' generada exitosamente.")


if __name__ == "__main__":
    main()
```

Ejecutalo:

```bash
python generar_datos.py
```

Esto crea el archivo `lumina_store.db` en tu carpeta de trabajo.

---

## Paso 1: Conectarse y explorar

Abrí una notebook de Jupyter o un script de Python. Conectate a la base y explorá las tablas:

```python
import sqlite3
import pandas as pd

conn = sqlite3.connect("lumina_store.db")

# Ver las tablas
tablas = pd.read_sql_query(
    "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name",
    conn
)
print("Tablas en la base:", tablas["name"].tolist())

# Ver estructura de cada tabla
for tabla in ["clientes", "productos", "ordenes", "detalle_ordenes",
              "devoluciones", "gastos_marketing"]:
    print(f"\n─── {tabla} ───")
    info = pd.read_sql_query(f"PRAGMA table_info('{tabla}')", conn)
    print(info[["name", "type"]].to_string(index=False))
    count = pd.read_sql_query(f"SELECT COUNT(*) AS n FROM {tabla}", conn)
    print(f"  → {count['n'].iloc[0]} filas")

# Primeras 3 filas de cada tabla
for tabla in ["clientes", "productos", "ordenes", "detalle_ordenes",
              "devoluciones", "gastos_marketing"]:
    df = pd.read_sql_query(f"SELECT * FROM {tabla} LIMIT 3", conn)
    print(f"\n─── Primeras 3 filas de {tabla} ───")
    print(df.to_string())
```

---

## Paso 2: Las consultas para cada pregunta de negocio

Ahora vas a escribir las consultas SQL que extraen los datos necesarios para responder cada una de las cinco preguntas de la CEO. Cada consulta se explica en tres partes: **qué necesitamos**, **por qué lo necesitamos** y **la consulta**.

---

### Pregunta 1: Evolución de ingresos y ventas mes a mes

**Qué necesitamos:** una serie temporal con los ingresos totales (suma de `monto_total`) y la cantidad de órdenes por mes, para órdenes completadas (excluyendo canceladas). También queremos el ticket promedio mensual para ver si los clientes están gastando más o menos por compra.

**Por qué:** responder si la desaceleración que percibe la CEO es real y si hay estacionalidad. La tendencia la vamos a analizar en la sección 15.3 con Python; acá solo extraemos los datos.

**Consulta:**

```sql
SELECT
    strftime('%Y-%m', fecha_orden) AS mes,
    COUNT(orden_id) AS cantidad_ordenes,
    ROUND(SUM(monto_total), 2) AS ingresos_totales,
    ROUND(AVG(monto_total), 2) AS ticket_promedio,
    COUNT(DISTINCT cliente_id) AS clientes_activos
FROM ordenes
WHERE estado = 'completada'
  AND monto_total IS NOT NULL
GROUP BY mes
ORDER BY mes;
```

> **Nota sobre la función `strftime('%Y-%m', ...)`:** en SQLite usamos `strftime` para extraer año-mes. En PostgreSQL sería `TO_CHAR(fecha_orden, 'YYYY-MM')`. Si estás usando PostgreSQL, adaptá la sintaxis.

Guardá este resultado en un CSV:

```python
df_p1 = pd.read_sql_query("""
    SELECT
        strftime('%Y-%m', fecha_orden) AS mes,
        COUNT(orden_id) AS cantidad_ordenes,
        ROUND(SUM(monto_total), 2) AS ingresos_totales,
        ROUND(AVG(monto_total), 2) AS ticket_promedio,
        COUNT(DISTINCT cliente_id) AS clientes_activos
    FROM ordenes
    WHERE estado = 'completada'
      AND monto_total IS NOT NULL
    GROUP BY mes
    ORDER BY mes
""", conn)
df_p1.to_csv("p1_ingresos_mensuales.csv", index=False)
```

---

### Pregunta 2: Categorías de producto — crecimiento y margen

**Qué necesitamos:** para cada mes y categoría, necesitamos los ingresos por ventas, el costo de los productos vendidos, el margen bruto (ingresos − costo) y la cantidad de unidades vendidas. También necesitamos el gasto de marketing por mes para relacionarlo después.

**Por qué:** la CEO quiere saber si las categorías que más crecen son también las que más margen dejan. El margen por categoría es ingresos − costo de los productos vendidos en esa categoría. Si una categoría vende mucho pero no deja margen, capaz estamos invirtiendo mal el marketing.

**Consulta — ingresos y margen por categoría y mes:**

```sql
SELECT
    strftime('%Y-%m', o.fecha_orden) AS mes,
    p.categoria,
    COUNT(DISTINCT o.orden_id) AS cantidad_ordenes,
    SUM(d.cantidad) AS unidades_vendidas,
    ROUND(SUM(d.precio_unitario * d.cantidad), 2) AS ingresos,
    ROUND(SUM(p.precio_costo * d.cantidad), 2) AS costo_total,
    ROUND(SUM((d.precio_unitario - p.precio_costo) * d.cantidad), 2) AS margen_bruto,
    ROUND(
        CASE WHEN SUM(d.precio_unitario * d.cantidad) > 0
             THEN SUM((d.precio_unitario - p.precio_costo) * d.cantidad)
                  / SUM(d.precio_unitario * d.cantidad) * 100
             ELSE 0
        END, 2
    ) AS margen_pct
FROM ordenes o
JOIN detalle_ordenes d ON o.orden_id = d.orden_id
JOIN productos p ON d.producto_id = p.producto_id
WHERE o.estado = 'completada'
  AND d.precio_unitario IS NOT NULL
  AND p.precio_costo > 0
GROUP BY mes, p.categoria
ORDER BY mes, p.categoria;
```

> **Cuidado con `precio_costo = 0`:** el script generador introdujo algunos productos con costo 0 (error de carga). Los excluimos con `p.precio_costo > 0` para no distorsionar el margen. En la sección 15.3 vamos a imputar esos costos.

**Consulta — top 10 subcategorías por ingresos (todo el período):**

```sql
SELECT
    p.categoria,
    p.subcategoria,
    SUM(d.cantidad) AS unidades_vendidas,
    ROUND(SUM(d.precio_unitario * d.cantidad), 2) AS ingresos,
    ROUND(SUM((d.precio_unitario - p.precio_costo) * d.cantidad), 2) AS margen_bruto
FROM ordenes o
JOIN detalle_ordenes d ON o.orden_id = d.orden_id
JOIN productos p ON d.producto_id = p.producto_id
WHERE o.estado = 'completada'
  AND d.precio_unitario IS NOT NULL
  AND p.precio_costo > 0
GROUP BY p.categoria, p.subcategoria
ORDER BY ingresos DESC
LIMIT 10;
```

**Consulta — gastos de marketing mensuales:**

```sql
SELECT
    strftime('%Y-%m', mes) AS mes,
    canal,
    monto,
    impresiones,
    clicks
FROM gastos_marketing
ORDER BY mes, canal;
```

Guardá estos resultados:

```python
df_p2_cat = pd.read_sql_query("""...""", conn)
df_p2_cat.to_csv("p2_ingresos_categoria_mes.csv", index=False)

df_p2_sub = pd.read_sql_query("""...""", conn)
df_p2_sub.to_csv("p2_top_subcategorias.csv", index=False)

df_p2_mkt = pd.read_sql_query("""...""", conn)
df_p2_mkt.to_csv("p2_gastos_marketing.csv", index=False)
```

---

### Pregunta 3: Retención de clientes

**Qué necesitamos:** para cada cliente, necesitamos la fecha de su primera orden, la fecha de su última orden y la cantidad total de órdenes que hizo. Con eso podemos calcular cuántos clientes compraron una sola vez vs. cuántos repitieron, y cuánto tiempo pasa entre compras.

**Por qué:** la retención es una de las métricas más importantes de cualquier negocio. Si los clientes compran una vez y no vuelven, el costo de adquisición se come todo el margen. La pregunta del gerente de marketing es si los clientes nuevos están repitiendo o no.

**Consulta — comportamiento de compra por cliente:**

```sql
SELECT
    c.cliente_id,
    c.fecha_registro,
    c.canal_adquisicion,
    COUNT(DISTINCT o.orden_id) AS total_ordenes,
    MIN(o.fecha_orden) AS primera_orden,
    MAX(o.fecha_orden) AS ultima_orden,
    ROUND(SUM(o.monto_total), 2) AS gasto_total,
    ROUND(AVG(o.monto_total), 2) AS ticket_promedio
FROM clientes c
LEFT JOIN ordenes o ON c.cliente_id = o.cliente_id
    AND o.estado = 'completada'
    AND o.monto_total IS NOT NULL
GROUP BY c.cliente_id
ORDER BY c.cliente_id;
```

**Consulta — distribución de frecuencia de compra:**

```sql
SELECT
    total_ordenes,
    COUNT(*) AS cantidad_clientes,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 2) AS porcentaje
FROM (
    SELECT
        c.cliente_id,
        COUNT(DISTINCT o.orden_id) AS total_ordenes
    FROM clientes c
    LEFT JOIN ordenes o ON c.cliente_id = o.cliente_id
        AND o.estado = 'completada'
    GROUP BY c.cliente_id
)
GROUP BY total_ordenes
ORDER BY total_ordenes;
```

**Consulta — tasa de repetición por cohorte de registro (cada 6 meses):**

```sql
SELECT
    CASE
        WHEN c.fecha_registro < '2022-07-01' THEN '2022-H1'
        WHEN c.fecha_registro < '2023-01-01' THEN '2022-H2'
        WHEN c.fecha_registro < '2023-07-01' THEN '2023-H1'
        WHEN c.fecha_registro < '2024-01-01' THEN '2023-H2'
        WHEN c.fecha_registro < '2024-07-01' THEN '2024-H1'
        WHEN c.fecha_registro < '2025-01-01' THEN '2024-H2'
        ELSE '2025-H1'
    END AS cohorte,
    COUNT(DISTINCT c.cliente_id) AS total_clientes,
    COUNT(DISTINCT CASE WHEN n_ordenes > 1 THEN c.cliente_id END) AS clientes_recurrentes,
    ROUND(
        COUNT(DISTINCT CASE WHEN n_ordenes > 1 THEN c.cliente_id END) * 100.0
        / COUNT(DISTINCT c.cliente_id), 2
    ) AS tasa_recurrencia_pct
FROM clientes c
LEFT JOIN (
    SELECT cliente_id, COUNT(DISTINCT orden_id) AS n_ordenes
    FROM ordenes
    WHERE estado = 'completada'
    GROUP BY cliente_id
) o ON c.cliente_id = o.cliente_id
GROUP BY cohorte
ORDER BY cohorte;
```

Guardá:

```python
df_p3_clientes = pd.read_sql_query("""...""", conn)
df_p3_clientes.to_csv("p3_comportamiento_clientes.csv", index=False)

df_p3_frecuencia = pd.read_sql_query("""...""", conn)
df_p3_frecuencia.to_csv("p3_frecuencia_compra.csv", index=False)

df_p3_cohorte = pd.read_sql_query("""...""", conn)
df_p3_cohorte.to_csv("p3_recurrencia_cohorte.csv", index=False)
```

---

### Pregunta 4: Diferencias por canal de adquisición

**Qué necesitamos:** para cada cliente, necesitamos saber su canal de adquisición, su gasto total, su frecuencia de compra y su tasa de devolución (monto devuelto / monto comprado). Con eso podemos comparar si los canales traen clientes de distinta calidad.

**Por qué:** el gerente de marketing quiere saber si la inversión en Google Ads está rindiendo. Si los clientes de Google Ads gastan menos, compran menos veces o devuelven más que los de otros canales, hay que revisar la estrategia.

**Consulta — métricas de cliente por canal de adquisición:**

```sql
SELECT
    c.cliente_id,
    c.canal_adquisicion,
    COUNT(DISTINCT o.orden_id) AS total_ordenes,
    ROUND(COALESCE(SUM(o.monto_total), 0), 2) AS gasto_total,
    ROUND(COALESCE(AVG(o.monto_total), 0), 2) AS ticket_promedio,
    ROUND(COALESCE(SUM(dv.monto_reembolsado), 0), 2) AS total_devuelto,
    ROUND(
        CASE WHEN SUM(o.monto_total) > 0
             THEN SUM(COALESCE(dv.monto_reembolsado, 0)) / SUM(o.monto_total) * 100
             ELSE 0
        END, 2
    ) AS tasa_devolucion_pct,
    ROUND(
        CASE WHEN COUNT(DISTINCT o.orden_id) > 0
             THEN COALESCE(SUM(o.monto_total), 0) / COUNT(DISTINCT o.orden_id)
             ELSE 0
        END, 2
    ) AS valor_medio_orden
FROM clientes c
LEFT JOIN ordenes o ON c.cliente_id = o.cliente_id
    AND o.estado = 'completada'
    AND o.monto_total IS NOT NULL
LEFT JOIN devoluciones dv ON o.orden_id = dv.orden_id
GROUP BY c.cliente_id, c.canal_adquisicion
ORDER BY c.cliente_id;
```

**Consulta — resumen agregado por canal:**

```sql
SELECT
    c.canal_adquisicion,
    COUNT(DISTINCT c.cliente_id) AS total_clientes,
    ROUND(COALESCE(AVG(COALESCE(ord_agg.total_ordenes, 0)), 0), 2) AS promedio_ordenes,
    ROUND(COALESCE(AVG(COALESCE(ord_agg.gasto_total, 0)), 0), 2) AS gasto_promedio,
    ROUND(COALESCE(SUM(COALESCE(ord_agg.gasto_total, 0)), 0), 2) AS gasto_total,
    ROUND(
        CASE WHEN COUNT(DISTINCT c.cliente_id) > 0
             THEN COUNT(DISTINCT CASE WHEN COALESCE(ord_agg.total_ordenes, 0) > 1
                                THEN c.cliente_id END) * 100.0
                  / COUNT(DISTINCT c.cliente_id)
             ELSE 0
        END, 2
    ) AS tasa_recurrencia_pct
FROM clientes c
LEFT JOIN (
    SELECT
        cliente_id,
        COUNT(DISTINCT orden_id) AS total_ordenes,
        SUM(monto_total) AS gasto_total
    FROM ordenes
    WHERE estado = 'completada' AND monto_total IS NOT NULL
    GROUP BY cliente_id
) ord_agg ON c.cliente_id = ord_agg.cliente_id
GROUP BY c.canal_adquisicion
ORDER BY gasto_total DESC;
```

Guardá:

```python
df_p4_clientes = pd.read_sql_query("""...""", conn)
df_p4_clientes.to_csv("p4_metricas_cliente_canal.csv", index=False)

df_p4_canal = pd.read_sql_query("""...""", conn)
df_p4_canal.to_csv("p4_resumen_canal.csv", index=False)
```

---

### Pregunta 5: Factores asociados con devoluciones altas

**Qué necesitamos:** identificar si hay productos, subcategorías o categorías con tasas de devolución anormalmente altas. También necesitamos ver si hay clientes que devuelven sistemáticamente más que el resto, y si algún motivo de devolución predomina en ciertas categorías.

**Por qué:** las devoluciones son un costo oculto enorme. Si una categoría tiene 10% de devolución y otra 3%, capaz hay un problema de calidad del producto, de descripción en el sitio, o de proveedor. La CEO necesita saber dónde concentrar los esfuerzos.

**Consulta — tasa de devolución por subcategoría:**

```sql
SELECT
    p.categoria,
    p.subcategoria,
    SUM(d.cantidad) AS unidades_vendidas,
    COUNT(DISTINCT o.orden_id) AS ordenes_con_venta,
    COUNT(DISTINCT dv.devolucion_id) AS cantidad_devoluciones,
    ROUND(COALESCE(SUM(dv.cantidad), 0), 0) AS unidades_devueltas,
    ROUND(
        CASE WHEN SUM(d.cantidad) > 0
             THEN COALESCE(SUM(dv.cantidad), 0) * 100.0 / SUM(d.cantidad)
             ELSE 0
        END, 2
    ) AS tasa_devolucion_pct,
    ROUND(COALESCE(SUM(dv.monto_reembolsado), 0), 2) AS monto_total_devuelto
FROM ordenes o
JOIN detalle_ordenes d ON o.orden_id = d.orden_id
JOIN productos p ON d.producto_id = p.producto_id
LEFT JOIN devoluciones dv ON o.orden_id = dv.orden_id
    AND d.producto_id = dv.producto_id
WHERE o.estado = 'completada'
  AND d.precio_unitario IS NOT NULL
GROUP BY p.categoria, p.subcategoria
HAVING SUM(d.cantidad) >= 50
ORDER BY tasa_devolucion_pct DESC;
```

**Consulta — motivo de devolución por categoría:**

```sql
SELECT
    p.categoria,
    dv.motivo,
    COUNT(*) AS cantidad,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (
        PARTITION BY p.categoria
    ), 2) AS porcentaje
FROM devoluciones dv
JOIN productos p ON dv.producto_id = p.producto_id
GROUP BY p.categoria, dv.motivo
ORDER BY p.categoria, cantidad DESC;
```

**Consulta — top 20 clientes por tasa de devolución:**

```sql
SELECT
    c.cliente_id,
    c.canal_adquisicion,
    COUNT(DISTINCT o.orden_id) AS total_ordenes,
    ROUND(COALESCE(SUM(o.monto_total), 0), 2) AS gasto_total,
    COUNT(DISTINCT dv.devolucion_id) AS total_devoluciones,
    ROUND(COALESCE(SUM(dv.monto_reembolsado), 0), 2) AS monto_devuelto,
    ROUND(
        CASE WHEN COALESCE(SUM(o.monto_total), 0) > 0
             THEN COALESCE(SUM(dv.monto_reembolsado), 0) / SUM(o.monto_total) * 100
             ELSE 0
        END, 2
    ) AS tasa_devolucion_pct
FROM clientes c
LEFT JOIN ordenes o ON c.cliente_id = o.cliente_id
    AND o.estado = 'completada'
    AND o.monto_total IS NOT NULL
LEFT JOIN devoluciones dv ON o.orden_id = dv.orden_id
WHERE o.orden_id IS NOT NULL
GROUP BY c.cliente_id
HAVING COUNT(DISTINCT o.orden_id) >= 3
ORDER BY tasa_devolucion_pct DESC
LIMIT 20;
```

Guardá:

```python
df_p5_subcat = pd.read_sql_query("""...""", conn)
df_p5_subcat.to_csv("p5_devoluciones_subcategoria.csv", index=False)

df_p5_motivo = pd.read_sql_query("""...""", conn)
df_p5_motivo.to_csv("p5_motivo_devolucion.csv", index=False)

df_p5_clientes_dev = pd.read_sql_query("""...""", conn)
df_p5_clientes_dev.to_csv("p5_clientes_alta_devolucion.csv", index=False)
```

---

## Paso 3: Verificar que los CSVs se generaron correctamente

Después de correr todas las consultas, verificá que los archivos existen y tienen datos:

```python
import os

archivos_esperados = [
    "p1_ingresos_mensuales.csv",
    "p2_ingresos_categoria_mes.csv",
    "p2_top_subcategorias.csv",
    "p2_gastos_marketing.csv",
    "p3_comportamiento_clientes.csv",
    "p3_frecuencia_compra.csv",
    "p3_recurrencia_cohorte.csv",
    "p4_metricas_cliente_canal.csv",
    "p4_resumen_canal.csv",
    "p5_devoluciones_subcategoria.csv",
    "p5_motivo_devolucion.csv",
    "p5_clientes_alta_devolucion.csv",
]

for archivo in archivos_esperados:
    if os.path.exists(archivo):
        df = pd.read_csv(archivo)
        print(f"✓ {archivo}: {len(df)} filas")
    else:
        print(f"✗ {archivo}: NO ENCONTRADO")

conn.close()
```

---

## Qué hace un buen trabajo en esta sección

- Las consultas devuelven exactamente los datos necesarios para cada pregunta, sin columnas irrelevantes que ensucien el CSV.
- Los JOINs son correctos: no se pierden filas por usar `INNER JOIN` donde debía ser `LEFT JOIN`, ni se duplican por una condición de JOIN ambigua.
- Los filtros (`WHERE estado = 'completada'`, exclusión de nulos, etc.) son adecuados al contexto de cada pregunta.
- Las agregaciones están bien: `COUNT(DISTINCT ...)` vs. `COUNT(*)` según si querés contar órdenes o productos.
- Entendés por qué escribiste cada consulta y podrías explicárselo a un compañero.

---

## Opcional: Usar PostgreSQL en vez de SQLite

Si preferís practicar con PostgreSQL, el script de generación se puede adaptar. La diferencia principal es:

1. Instalá `psycopg2` o `sqlalchemy` + `psycopg2`.
2. Cambiá la conexión a PostgreSQL.
3. Las funciones de fecha cambian: `strftime('%Y-%m', fecha)` → `TO_CHAR(fecha, 'YYYY-MM')` en PostgreSQL.

Creá una base de datos `lumina_store` en PostgreSQL y reemplazá la conexión en el script. El resto de las consultas es SQL estándar y funciona en ambos motores.

---

## Verificación de la sección

Antes de avanzar a la sección 15.3, confirmá que:

- [ ] Ejecutaste `generar_datos.py` y tenés el archivo `lumina_store.db`.
- [ ] Corriste las consultas de exploración y entendés la estructura de las tablas.
- [ ] Escribiste y ejecutaste las consultas para las 5 preguntas de negocio.
- [ ] Exportaste los 12 archivos CSV listados arriba.
- [ ] Verificaste que cada CSV tiene la cantidad de filas esperada y las columnas correctas.
- [ ] Podrías explicarle a alguien por qué usaste `LEFT JOIN` en algunas consultas y `INNER JOIN` en otras.

Si todo está en orden, pasá a la [Sección 15.3: Limpieza y transformación en Python](03-limpieza-y-transformacion-en-python.md).

---

> ⬅ [Anterior: 15.1 El caso de negocio](01-el-caso-de-negocio.md) &nbsp; | &nbsp; ▶ [Siguiente: 15.3 Limpieza y transformación](03-limpieza-y-transformacion-en-python.md)
