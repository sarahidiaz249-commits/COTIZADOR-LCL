import streamlit as st

# CONFIGURACIÓN
st.set_page_config(page_title="Cotizador LCL", layout="centered")

st.title("🚚 Cotizador de Flete LCL")
st.markdown("Calcula el costo de envío comparando peso real vs volumétrico")

# SIDEBAR
st.sidebar.header("⚙️ Parámetros")
tarifa = st.sidebar.number_input("Tarifa por kg ($):", value=18.0)
factor = st.sidebar.number_input("Factor conversión (kg/m³):", value=250)

# ENTRADA
st.subheader("📦 Datos de la carga")

col1, col2 = st.columns(2)

with col1:
    largo = st.number_input("Largo (m)", value=1.0)
    ancho = st.number_input("Ancho (m)", value=1.0)
    alto = st.number_input("Alto (m)", value=1.0)
    cantidad = st.number_input("Cantidad de bultos", min_value=1, value=1)

with col2:
    peso_unitario = st.number_input("Peso por bulto (kg)", value=25.0)

# CÁLCULOS
peso_real = peso_unitario * cantidad
volumen = largo * ancho * alto * cantidad
peso_volumetrico = volumen * factor

# RESULTADOS
st.subheader("📊 Resultados")

st.write(f"**Peso real:** {peso_real:.2f} kg")
st.write(f"**Peso volumétrico:** {peso_volumetrico:.2f} kg")

# LÓGICA LCL
if peso_volumetrico > peso_real:
    peso_final = peso_volumetrico
    metodo = "Volumétrico"
else:
    peso_final = peso_real
    metodo = "Real"

st.success(f"✅ Se cobra por: {metodo} ({peso_final:.2f} kg)")

# COSTO
costo = peso_final * tarifa

st.subheader("💰 Cotización final")
st.success(f"Total a pagar: ${costo:,.2f}")
