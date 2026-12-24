import plotly.graph_objects as go

# 1. Definimos las pruebas clave extraídas de tu documento
labels = [
    'Recepción de Video (Multi-Threading)',
    'Detección IA (Estacionario y Nublado)',
    'Alertas HMI (Visual y Sonora)',
    'Seguimiento (Tracking Dinámico)',
    'Bitácora y Base de Datos'
]

# 2. Asignamos un peso equitativo (100% dividido en las 5 áreas de éxito)
values = [20, 20, 20, 20, 20]

# 3. Paleta de colores institucionales (Gama Guinda IPN)
colores_ipn = ['#5e1529', '#7a1c36', '#962342', '#b22a4f', '#cf315c']

# 4. Crear la figura tipo "Dona" con separaciones modernas
fig = go.Figure(data=[go.Pie(
    labels=labels,
    values=values,
    hole=0.65, # Grosor de la dona
    marker_colors=colores_ipn,
    textinfo='label', # Coloca el texto de las pruebas por fuera
    textposition='outside',
    textfont=dict(size=14, color='black'),
    pull=[0.03, 0.03, 0.03, 0.03, 0.03], # Separación sutil de los bloques
    hovertemplate="<b>%{label}</b><br>Estado: APROBADO<extra></extra>"
)])

# 5. Diseño central y título
fig.update_layout(
    title_text="<b>Resultados de Verificación: Software y Visión</b>",
    title_font=dict(size=22, color='#333333'),
    title_x=0.5, # Centrar el título
    showlegend=False, # Ocultar leyenda para maximizar el tamaño del gráfico
    annotations=[
        dict(
            text='<span style="color:#28a745; font-size:48px"><b>100%</b></span><br><span style="color:#555; font-size:18px"><b>Pruebas<br>Aprobadas</b></span>',
            x=0.5, y=0.5,
            showarrow=False
        )
    ],
    margin=dict(t=80, b=40, l=40, r=40)
)

# 6. Mostrar la gráfica
fig.show()