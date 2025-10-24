import plotly.express as px
from dash import Dash, dcc, html


app= Dash() #Iniciamos con una app de tipo dash

datos1 = px.data.tips() #Guardamos los datos plotly express

mi_figura = px.pie(datos1,names="day", values="tip") # Guardamos grafico de una variable

datos2 = px.data.gapminder()

mi_figura_2 = px.bar(datos2, x="year", y="pop")

app.layout = html.Div([
    html.H1("Gáfico de propinas por sexo"),
    dcc.Graph(figure=mi_figura),
    html.H2("Gáfico de población por año"),
    dcc.Graph(figure=mi_figura_2)
])

app.run(debug=True, use_reloader=False)