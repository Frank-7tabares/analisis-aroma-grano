import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="BizIntelligence Aroma & Grano", layout="wide")
st.title("📊 BI Dashboard: Aroma & Grano")

# --- CARGA PROFESIONAL ---
@st.cache_data
def cargar_inventario():
    return pd.read_csv("ventas_pro.csv")

df = cargar_inventario()

# --- SONDEO INICIAL ---
st.header("🔍 1. Sondeo de Categorías")
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Productos Únicos", df['producto'].nunique())
    
with col2:
    st.write("Tipos de productos encontrados:")
    st.write(df['tipo'].unique())

with col3:
    st.write("Frecuencia de ventas por producto:")
    st.write(df['producto'].value_counts())

st.text_area(
    "Reflexión Paso 1:",
    value="aca cargamos la base de datos para la realizacion de nuestro proyecto para que podamos analizar los datos dentro de ella se guarda en un  archivo.csv con el fin de tener la base de datos organizada para despues poder cargarla y analizarla con python:",
    key="reflexion_paso_1",
    height=150
)    

st.text_area(
    "Reflexión Paso 2:",
    value=" En este paso cargamos las librerías necesarias y se importa el archivo de ventas en formato CSV usando Pandas. Luego se hace un analisis o sondeo inicial de los datos para conocer mejor la información que contiene la base de datos. El sistema muestra cuántos productos diferentes existen, los tipos de productos y la frecuencia de ventas de cada uno. Esto permite entender la estructura del dataset antes de realizar mas análisis.):",
    key="reflexion_paso_2",
    height=180
)

st.divider()
st.header("🛠️ 2. Motor de Limpieza")

# PASO A: Eliminar Duplicados (Vimos el ID 2 y 10 repetidos en el CSV)
df = df.drop_duplicates(subset=['id'])

# PASO B: Corregir Tipos de Datos
# El CSV tiene el ID 12 con cantidad "1" entre comillas (texto). Lo forzamos a número.
df['cantidad'] = pd.to_numeric(df['cantidad'], errors='coerce')

# PASO C: Rellenar Nulos (NaN)
# Si no sabemos la cantidad, asumiremos que se vendió 1 unidad.
df['cantidad'] = df['cantidad'].fillna(1)

st.success("✅ Limpieza automátizada: Duplicados removidos, números corregidos y nulos rellenados.")
st.dataframe(df)
st.text_area(
    "Reflexión Paso 3:",
    value=" En este paso se limpian los datos eliminando duplicados, corrigiendo los tipos de datos y rellenando valores faltantes para preparar el dataset antes de analizarlo.",
    key="reflexion_paso_3",
    height=120
)

st.divider()
st.header("✨ 3. Transformación de Reporte")

# Calculamos el subtotal primero
df['Ingreso_Bruto'] = df['precio'] * df['cantidad']

# CREAMOS UNA VISTA LIMPIA PARA EL REPORTE
# Renombramos y ordenamos de mayor ingreso a menor
reporte_ejecutivo = df.rename(columns={
    'id': 'ID Pedido',
    'producto': 'Producto',
    'Ingreso_Bruto': 'Venta Total ($)'
}).sort_values(by='Venta Total ($)', ascending=False)

st.write("Top de ventas del mes (Ordenado):")
st.dataframe(reporte_ejecutivo[['ID Pedido', 'Producto', 'Venta Total ($)']].head(10))
st.text_area(
    "Reflexión Paso 4:",
    value=" En este paso se calcula el ingreso total de cada venta multiplicando el precio por la cantidad. Después se organizan los datos y se ordenan de mayor a menor para mostrar las ventas que generaron más dinero tambien se renombran algunas columnas para que el reporte sea mas claro se organizan las ventas de mayor a menor y muestran las 10 mejores ventas que tuvieron mas ingresos.",
    key="reflexion_paso_4",
    height=160
)

st.sidebar.header("⚙️ Panel de Auditoría")

# Filtro multi-selección
ciudades_filtro = st.sidebar.multiselect(
    "Filtrar por Tipo:",
    options=df['tipo'].unique(),
    default=df['tipo'].unique()
)

# Filtro Slider
monto_min = st.sidebar.slider("Ver ventas superiores a ($):", 0, 100, 0)

# APLICACIÓN DE LÓGICA FILTRADO (AND)
# Que pertenezca al tipo seleccionado Y supere el monto mínimo
df_final = df[(df['tipo'].isin(ciudades_filtro)) & (df['Ingreso_Bruto'] >= monto_min)]

st.subheader("📋 Pedidos Filtrados")
st.table(df_final)
st.text_area(
    "Reflexión Paso 5:",
    value="En este paso se crea un panel de auditoría para revisar las ventas. El usuario puede filtrar la información seleccionando el tipo de producto y también puede usar un control deslizante para establecer un monto mínimo de venta. Después de aplicar estos filtros, solo se muestran los datos que cumplen con esas condiciones. Finalmente, se presenta una tabla con los pedidos filtrados, lo que ayuda a analizar mejor la información.",
    key="reflexion_paso_5",
    height=180
)

st.divider()
st.header("📈 4. Análisis Agregado")

# Agrupamos por tipo y sumamos ingresos
resumen = df.groupby('tipo')['Ingreso_Bruto'].agg(['sum', 'count', 'mean']).round(2)
st.write(resumen)

st.bar_chart(resumen['sum'])
st.text_area(
    "Reflexión Paso 6:",
    value=" En este paso se hace un análisis general de los datos de ventas. Primero se agrupan las ventas según el tipo de producto, por ejemplo comida o bebida. Después se calculan algunos datos importantes como el total de ingresos, la cantidad de ventas y el promedio de ingresos. Luego se muestra un gráfico de barras que permite ver de forma más clara qué tipo de producto genera más dinero. Esto ayuda a entender mejor cómo se están comportando las ventas y facilita sacar conclusiones.",
    key="reflexion_paso_6",
    height=180
)

# Tabla de ejemplo de proveedores
proveedores = pd.DataFrame({
    'producto': ['Espresso', 'Latte', 'Capuccino', 'Muffin', 'Cold Brew', 'Pastel de Chocolate'],
    'Proveedor': ['Granos del Cauca', 'Lácteos Central', 'Lácteos Central', 'Trigo & Sal', 'Refrescantes S.A.', 'Delicias Doña Ana']
})

# Fusión (Merge)
df_maestro = pd.merge(df, proveedores, on='producto', how='left')

st.header("🏢 Contacto de Proveedores por Pedido")
st.dataframe(df_maestro[['id', 'producto', 'Proveedor']])
st.text_area(
    "Reflexión Paso 7:",
    value=" En este paso se analizan las ventas a lo largo del tiempo. Primero se convierte la columna de fecha al formato de fecha y hora para poder trabajar mejor con los datos. Luego las ventas se agrupan por mes y se calcula el total de ingresos de cada mes. Finalmente se muestra un gráfico de líneas que permite ver cómo han cambiado las ventas con el paso del tiempo y así identificar posibles patrones o temporadas en las que se vende más.",
    key="reflexion_paso_7",
    height=180
)







