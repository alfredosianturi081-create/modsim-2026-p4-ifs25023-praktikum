import streamlit as st
import numpy as np
import plotly.graph_objects as go
import plotly.express as px

st.set_page_config(
    page_title="Water Tank Simulation",
    page_icon="💧",
    layout="wide"
)

st.title("💧 Water Tank Distribution System Simulation")
st.write("Simulasi sistem pengisian dan pengosongan tangki air berbentuk silinder")

# -------------------------------
# SIDEBAR INPUT PARAMETER
# -------------------------------

st.sidebar.header("Parameter Tangki")

radius = st.sidebar.slider("Radius Tangki (m)",0.5,3.0,1.5)
height = st.sidebar.slider("Tinggi Tangki (m)",2.0,10.0,5.0)

Qin = st.sidebar.slider("Debit Inlet (m³/s)",0.01,0.1,0.05)
Qout = st.sidebar.slider("Debit Outlet (m³/s)",0.0,0.1,0.02)

time = st.sidebar.slider("Waktu Simulasi (detik)",100,1000,500)

# -------------------------------
# PERHITUNGAN DASAR
# -------------------------------

A = np.pi * radius**2
volume = A * height

fill_time = volume / Qin if Qin>0 else 0
empty_time = volume / Qout if Qout>0 else 0

# -------------------------------
# SIMULASI TANGKI
# -------------------------------

dt = 1
t = np.arange(0,time,dt)

h = np.zeros(len(t))

for i in range(1,len(t)):

    dh = (Qin - Qout) / A

    h[i] = h[i-1] + dh*dt

    if h[i] > height:
        h[i] = height

    if h[i] < 0:
        h[i] = 0


# -------------------------------
# HASIL PERHITUNGAN
# -------------------------------

col1,col2,col3 = st.columns(3)

col1.metric("Volume Tangki (m³)",round(volume,2))
col2.metric("Waktu Isi Tangki (s)",round(fill_time,2))
col3.metric("Waktu Kosong Tangki (s)",round(empty_time,2))

st.divider()

# -------------------------------
# GRAFIK PROFIL KETINGGIAN AIR
# -------------------------------

st.subheader("Profil Ketinggian Air Terhadap Waktu")

fig = px.line(
    x=t,
    y=h,
    labels={"x":"Waktu (s)","y":"Ketinggian Air (m)"},
)

fig.update_traces(
    line=dict(color="#00D4FF",width=4)
)

fig.update_layout(
    template="plotly_dark"
)

st.plotly_chart(fig,use_container_width=True)


# -------------------------------
# VISUALISASI TANGKI
# -------------------------------

st.subheader("Visualisasi Level Air Tangki")

level = h[-1]

fig2 = go.Figure()

fig2.add_shape(
    type="rect",
    x0=0,
    x1=1,
    y0=0,
    y1=height,
    line=dict(color="white",width=4)
)

fig2.add_shape(
    type="rect",
    x0=0,
    x1=1,
    y0=0,
    y1=level,
    fillcolor="#00D4FF",
    line=dict(width=0)
)

fig2.update_layout(
    height=500,
    template="plotly_dark",
    xaxis=dict(visible=False),
    yaxis=dict(range=[0,height],title="Level Air (m)")
)

st.plotly_chart(fig2,use_container_width=True)


# -------------------------------
# ANALISIS UKURAN TANGKI
# -------------------------------

st.subheader("Analisis Ukuran Tangki Optimal")

radius_range = np.linspace(0.5,3,20)

fill_times = []

for r in radius_range:

    A = np.pi*r**2
    V = A*height

    fill_times.append(V/Qin)

fig3 = px.line(
    x=radius_range,
    y=fill_times,
    labels={
        "x":"Radius Tangki (m)",
        "y":"Waktu Pengisian (s)"
    }
)

fig3.update_traces(
    line=dict(color="#FFA500",width=4)
)

fig3.update_layout(
    template="plotly_dark"
)

st.plotly_chart(fig3,use_container_width=True)

st.success("Simulasi selesai. Ubah parameter di sidebar untuk melihat perubahan sistem.")