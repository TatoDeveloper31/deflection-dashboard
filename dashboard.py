import json
import sys
import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

st.set_page_config(page_title="Análisis de Deflexión", layout="wide")


def load_data(source: str | None) -> dict:
    """Load beam analysis data from a JSON file path or use sample data."""
    if source:
        with open(source) as f:
            return json.load(f)
    with open("sample_data.json") as f:
        return json.load(f)


# Streamlit query param ?data=path/to/file.json, or fall back to sample_data.json
params = st.query_params
data = load_data(params.get("data"))

distances   = data["distances_mm"]
deflections = data["deflections_mm"]
H1          = data["H1_mm"]
H2          = data["H2_mm"]
E_layers    = data["elastic_moduli"]   # list of {"label": "E1", "value_mpa": 200000}

st.title("Análisis de Deflexión de Viga")
st.markdown("---")

col1, col2 = st.columns([3, 2])

# --- Deflection curve ---
with col1:
    st.subheader("Deflexión a Distancias")

    fig, ax = plt.subplots(figsize=(7, 4))
    x_smooth = np.linspace(min(distances), max(distances), 300)
    coeffs   = np.polyfit(distances, deflections, 3)
    y_smooth = np.polyval(coeffs, x_smooth)

    ax.plot(x_smooth, y_smooth, color="#1f77b4", linewidth=2, label="Curva deflexión")
    ax.scatter(distances, deflections, color="#d62728", zorder=5, s=50, label="Puntos medidos")
    ax.axhline(0, color="black", linewidth=0.8, linestyle="--", alpha=0.5)
    ax.set_xlabel("Distancia (mm)", fontsize=11)
    ax.set_ylabel("Deflexión (mm)", fontsize=11)
    ax.set_title("Deflexión vs Distancia", fontsize=13, fontweight="bold")
    ax.set_xticks(distances)
    ax.legend(fontsize=9)
    ax.grid(True, alpha=0.3)
    ax.invert_yaxis()

    st.pyplot(fig)
    plt.close(fig)

    st.markdown("#### Parámetros de altura")
    m1, m2 = st.columns(2)
    m1.metric("H1", f"{H1:.2f} mm")
    m2.metric("H2", f"{H2:.2f} mm")

# --- Histogram ---
with col2:
    st.subheader("Histograma de Deflexiones")

    fig2, ax2 = plt.subplots(figsize=(5, 4))
    abs_deflections = [abs(d) for d in deflections]

    ax2.bar(
        [str(d) for d in distances],
        abs_deflections,
        color="#1f77b4",
        edgecolor="black",
        alpha=0.8,
    )
    ax2.set_xlabel("Distancia (mm)", fontsize=11)
    ax2.set_ylabel("Deflexión absoluta (mm)", fontsize=11)
    ax2.set_title("Deflexión por punto de medición", fontsize=12, fontweight="bold")
    ax2.grid(axis="y", alpha=0.3)

    for i, v in enumerate(abs_deflections):
        ax2.text(i, v + 0.15, f"{v}", ha="center", va="bottom", fontsize=8)

    st.pyplot(fig2)
    plt.close(fig2)

    st.markdown("#### Módulos Elásticos")
    st.table({
        "Capa":                  [e["label"] for e in E_layers],
        "Módulo Elástico (MPa)": [f"{e['value_mpa']:,}" for e in E_layers],
    })

st.markdown("---")
st.caption("Dashboard generado a partir del esquema de análisis estructural.")
