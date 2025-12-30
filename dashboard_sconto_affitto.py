
import streamlit as st
import plotly.graph_objects as go
import numpy as np


st.title("Guadagno Netto dall'Affitto")

# Sidebar con i controlli
st.sidebar.header("Parametri")

costo_al_giorno = st.sidebar.number_input(
    "Costo al giorno (€)",
    min_value=50.0,
    max_value=500.0,
    value=135.0,
    step=5.0
)

n_giorni = st.sidebar.number_input(
    "Numero di giorni",
    min_value=1,
    max_value=30,
    value=6,
    step=1
)

# costo_al_giorno = 135
# n_giorni = 6
costo_lenzuola = 80
perc_tasse = 0.26
perc_booking = 0.2

# Calcolo del totale lordo (senza sconto)
totale_lordo = costo_al_giorno * n_giorni + costo_lenzuola

# Calcolo del netto con tasse e booking (senza sconto) - per la linea orizzontale rossa
netto_con_tutto = totale_lordo * (1 - perc_tasse - perc_booking)

# Array di percentuali di sconto con scatti del 5% (da 0% a 50%)
percentuali_sconto = np.arange(0, 0.55, 0.05)  # 0%, 5%, 10%, ..., 50%

# Calcolo delle curve
netto_solo_tasse = []  # Curva 1: senza booking ma con tasse
netto_senza_niente = []  # Curva 2: senza tasse e senza booking
valori_lordi = []  # Valori lordi da chiedere agli ospiti

for sconto in percentuali_sconto:
    # Totale dopo lo sconto (valore lordo da chiedere)
    totale_scontato = totale_lordo * (1 - sconto)
    valori_lordi.append(totale_scontato)

    # Curva 1: pagando tasse ma non booking
    netto_con_tasse = totale_scontato * (1 - perc_tasse)
    netto_solo_tasse.append(netto_con_tasse)

    # Curva 2: senza pagare né tasse né booking
    netto_senza_niente.append(totale_scontato)

# Creazione del grafico
fig = go.Figure()

# Linea orizzontale rossa: valore con tasse e booking, senza sconto
fig.add_trace(go.Scatter(
    x=[0, 50],
    y=[netto_con_tutto, netto_con_tutto],
    mode='lines',
    name=f"""SI booking, SI tasse (€{netto_con_tutto:.2f})""",
    line=dict(color='red', width=2, dash='dash'),
    hovertemplate=f'<b>Con tasse e booking</b><br>Guadagno  Netto (noi): €%{{y:.2f}}<br>Spesa totale cliente: €{totale_lordo:.2f}<extra></extra>'
))

# Curva 1: Netto con tasse ma senza booking
fig.add_trace(go.Scatter(
    x=percentuali_sconto * 100,  # Converti in percentuale
    y=netto_solo_tasse,
    mode='lines+markers',
    name='NO Booking, SI Tasse',
    line=dict(color='blue', width=2),
    marker=dict(size=8),
    customdata=valori_lordi,
    hovertemplate='<b>Sconto rispetto a prezzo booking: %{x}%</b><br>Guadagno  Netto (noi): €%{y:.2f}<br>Spesa totale cliente: €%{customdata:.2f}<extra></extra>'
))

# Curva 2: Netto senza tasse e senza booking
fig.add_trace(go.Scatter(
    x=percentuali_sconto * 100,
    y=netto_senza_niente,
    mode='lines+markers',
    name='NO booking, NO tasse',
    line=dict(color='green', width=2),
    marker=dict(size=8),
    customdata=valori_lordi,
    hovertemplate='<b>Sconto rispetto a prezzo booking: %{x}%</b><br>Guadagno  Netto (noi): €%{y:.2f}<br>Spesa totale cliente: €%{customdata:.2f}<extra></extra>'
))

# Configurazione del layout
fig.update_layout(
    title=f'Guadagno Netto dall\'Affitto ({n_giorni} giorni) vs Sconto al Cliente',
    xaxis=dict(
        title='Percentuale di Sconto al cliente (%)',
        dtick=5,  # Tick ogni 5%
    ),
    yaxis_title='Guadagno Netto (€)',
    legend=dict(x=0.65, y=0.95),
    hovermode='closest',
    template='plotly_white',
    width=1000,
    height=600
)

st.plotly_chart(fig, use_container_width=True)


# Informazioni riepilogative
st.subheader("Informazioni")
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Totale speso dal cliente su booking ", f"€{totale_lordo:.2f}")

with col2:
    st.metric("Guadagno Netto (dopo tasse e booking)", f"€{netto_con_tutto:.2f}")

with col3:
    st.metric("Trattenuta totale", f"{(perc_tasse + perc_booking) * 100}%")

# # Salva il grafico come file HTML
# output_path = f'/Users/giorgiovisani/Desktop/Utils/GRAFICO_AFFITTO_AURONZO_{n_giorni}gg.html'
# fig.write_html(output_path)
# print(f"Grafico salvato in: {output_path}")
#
# # Mostra il grafico
# fig.show()
#
# # Stampa informazioni utili
# print(f"\nInformazioni:")
# print(f"Totale lordo (senza sconto): €{totale_lordo:.2f}")
# print(f"Netto con tasse e booking (senza sconto): €{netto_con_tutto:.2f}")
# print(f"Percentuale totale trattenuta (tasse + booking): {(perc_tasse + perc_booking) * 100}%")
