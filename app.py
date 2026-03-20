# ===============================
# app.py
# Simulación y análisis M/M/1
# Listo para desplegar en Streamlit Cloud
# ===============================

import streamlit as st
import math

st.set_page_config(page_title="Simulación M/M/1 - Soporte Técnico", layout="wide")

st.title("📊 Simulación de Sistemas - Modelo M/M/1")
st.markdown("### Centro de Soporte Técnico Universitario")

st.markdown("""
Esta aplicación calcula métricas clave de un sistema de colas M/M/1:
- Utilización
- Probabilidades
- Longitudes de cola
- Tiempos de espera
""")

# ===============================
# INPUTS
# ===============================

st.sidebar.header("⚙️ Parámetros del sistema")

lambda_rate = st.sidebar.number_input("Tasa de llegada λ (solicitudes/hora)", value=18.0)
mu_rate = st.sidebar.number_input("Tasa de servicio μ (solicitudes/hora)", value=24.0)

# ===============================
# VALIDACIÓN
# ===============================

if lambda_rate >= mu_rate:
    st.error("⚠️ El sistema NO es estable (λ >= μ). Ajusta los valores.")
    st.stop()

# ===============================
# CÁLCULOS
# ===============================

rho = lambda_rate / mu_rate
P0 = 1 - rho
Lq = (lambda_rate**2) / (mu_rate * (mu_rate - lambda_rate))
L = lambda_rate / (mu_rate - lambda_rate)
Wq = Lq / lambda_rate
W = 1 / (mu_rate - lambda_rate)
P_ge_4 = rho**4

# ===============================
# RESULTADOS
# ===============================

st.header("📈 Resultados del Sistema")

col1, col2 = st.columns(2)

with col1:
    st.metric("Utilización (ρ)", f"{rho:.2f} ({rho*100:.1f}%)")
    st.metric("Probabilidad sistema vacío (P₀)", f"{P0:.2f}")
    st.metric("Solicitudes en cola (Lq)", f"{Lq:.2f}")
    st.metric("Solicitudes en sistema (L)", f"{L:.2f}")

with col2:
    st.metric("Tiempo en cola (Wq)", f"{Wq*60:.2f} minutos")
    st.metric("Tiempo total (W)", f"{W*60:.2f} minutos")
    st.metric("P(N ≥ 4)", f"{P_ge_4:.4f}")

# ===============================
# INTERPRETACIÓN
# ===============================

st.header("🧠 Interpretación del sistema")

if rho < 0.5:
    estado = "🟢 Sistema saludable"
elif rho < 0.8:
    estado = "🟡 Sistema con carga moderada"
else:
    estado = "🔴 Sistema en zona peligrosa"

st.subheader(estado)

st.markdown(f"""
- El sistema está ocupado el **{rho*100:.1f}% del tiempo**.
- En promedio hay **{Lq:.2f} solicitudes esperando**.
- Los usuarios esperan **{Wq*60:.2f} minutos** antes de ser atendidos.
- Existe una probabilidad de **{P_ge_4*100:.2f}%** de congestión (≥4 solicitudes).
""")

# ===============================
# GRÁFICA SIMPLE
# ===============================

st.header("📊 Visualización de Probabilidades")

import matplotlib.pyplot as plt

n_values = list(range(10))
probabilities = [(1 - rho) * (rho**n) for n in n_values]

fig, ax = plt.subplots()
ax.bar(n_values, probabilities)
ax.set_xlabel("Número de solicitudes en el sistema")
ax.set_ylabel("Probabilidad")
ax.set_title("Distribución de Probabilidad (M/M/1)")

st.pyplot(fig)

# ===============================
# FOOTER
# ===============================

st.markdown("---")
st.markdown("Desarrollado para Simulación de Sistemas - Nivel Ingeniería (Grandes Ligas)")


# ===============================
# requirements.txt
# ===============================
# (guardar como archivo separado)
# ===============================

# streamlit
# matplotlib
