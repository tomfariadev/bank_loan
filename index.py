from dash import html, dcc, Input, Output
from dash_bootstrap_templates import ThemeSwitchAIO
import dash_bootstrap_components as dbc
import plotly.express as px
import pandas as pd
from app import *
from extract_data import load_csv
from transform import transform_data

# ================== DATA ==================
df = load_csv("./data/Bank_Personal_Loan_Modelling.csv", ",")
df = transform_data(df)

# ================== DROPDOWN ==================
age_range_dct = [{"label": value, "value": value} 
                 for value in sorted(df["age_range"].unique())]

# ================== THEMES ==================
theme_light = dbc.themes.FLATLY
template_theme_light = "flatly"

theme_dark =  dbc.themes.CYBORG
template_theme_dark =  "cyborg"

# ================== LAYOUT ==================
app.layout = dbc.Container([
    # Header
    dbc.Row([
        html.H2("Dashboard de Análise de Crédito e Propensão a Empréstimo"),
        ThemeSwitchAIO(aio_id="theme", themes=[theme_dark,theme_light]),
    ]),
    html.Hr(),
    
    # Filters
    dbc.Col([
        html.H5("Filtros"),
        html.P("Faixa Etária"),
        dcc.Dropdown(
            id="drop_age_range",
            value=[age["value"] for age in age_range_dct],
            multi=True,
            options=age_range_dct
        ),
    ], width=2),    
    html.Hr(),
    
    # KPIs
    dbc.Row([
        dbc.Col([
            html.P("Total de Clientes"),
            html.H5(id="kpi_total")
        ]),
        dbc.Col([
            html.P("Taxa de Conversão"),
            html.H5(id="kpi_loan")
        ]),
        dbc.Col([
            html.P("Ticket Médio Estimado"),
            html.H5(id="kpi_ticket")
        ]),
        dbc.Col([
            html.P("Score Médio"),
            html.H5(id="kpi_score")
        ]),
    ]),
    html.Hr(),
  
    # 1. Graphics
    dbc.Row([
        dbc.Col([
            dcc.Graph(id="conversion_graph1")
        ]),
        dbc.Col([
            dcc.Graph(id="conversion_graph2")
        ])
    ]),
    html.Hr(),
    
    # 2. Graphics
    dbc.Row([
        dbc.Col([
            dcc.Graph(id="income_graph")
        ]),
        dbc.Col([
            dcc.Graph(id="scat_graph")
        ]),
        dbc.Col([
            dcc.Graph(id="ticket_graph")
        ])
    ]),
    html.Hr(),
    
    # 3. Graphics
    dbc.Row([
        dbc.Col([
            dcc.Graph(id="score_graph1")
        ]),
        dbc.Col([
            dcc.Graph(id="score_graph2")
        ])
    ]),
])

# ================== CALLBACK ==================
@app.callback(
    [
        Output("kpi_total", "children"),
        Output("kpi_loan", "children"),
        Output("kpi_ticket", "children"),
        Output("kpi_score", "children"),
        Output("conversion_graph1", "figure"),
        Output("conversion_graph2", "figure"),
        Output("income_graph", "figure"),
        Output("scat_graph", "figure"),
        Output("ticket_graph", "figure"),
        Output("score_graph1", "figure"),
        Output("score_graph2", "figure")
    ],
    Input("drop_age_range", "value"),
    Input(ThemeSwitchAIO.ids.switch("theme"), "value")
)
def update_dashboard(ages, toggle):
    template = template_theme_dark if toggle else template_theme_light
    df_data = df.copy(deep=True)
    df_filtered = df_data[df_data["age_range"].isin(ages)]

    # ===== KPIs =====
    total_clients = len(df_filtered)
    loan_rate = df_filtered["Personal Loan"].mean() * 100
    ticket = df[df["Personal Loan"] == 1]["Income_Monthly"].mean()
    score = df_filtered["Score_Credito"].mean()

    # ===== GRÁFICO =====
    df_group = df_filtered.groupby("age_range")["Personal Loan"].mean().reset_index()

    # Taxa de conversão
    fig_conver1 = px.bar(
        df_group,
        x="age_range",
        y="Personal Loan",
        color="age_range",
        labels={
            "age_range":"Faixa de Idade",
            "Personal Loan":"Taxa de Conversão (%)"
        },
        title="1. Taxa de adesão de empréstimo por faixa etária",
        template=template
    )

    # Qual faixa de renda mais pega empréstimo?
    df_conv = df_filtered.groupby("Income_Level")["Personal Loan"].mean().reset_index()
    fig_conver2 = px.bar(
        df_conv, 
        x="Income_Level", 
        y="Personal Loan",
        labels={
            "Income_Level":"Faixa de Renda",
            "Personal Loan":"Taxa de Conversão (%)"
        },
        title="2. Qual público converte mais?",
        template=template
    )
    
    # Perfil do cliente: Qual idade converte mais?
    fig_income = px.histogram(
        df_filtered,
        x="age_range",
        color="Has_Loan",
        barmode="group",
        labels={
            "age_range":"Idade",
            "Has_Loan":"Tem Empréstimo",
            "count":"Total"
        },
        title="3. Idade X decisão de crédito",
        template=template
    )
    
    # Quem usa mais cartão pega mais empréstimo?
    fig_scat = px.scatter(
        df_filtered,
        x="Income_Monthly",
        y="CCAvg",
        color="Has_Loan",
        labels={
            "Income_Monthly":"Renda Mensal",
            "CCAvg":"Média Cartão",
            "Has_Loan":"Tem Empréstimo"
        },
        title="4. Comportamento financeiro",
        template=template
    )
    
    # Relação renda mensal x faixa de renda
    fig_ticket = px.box(
        df_filtered,
        x="Income_Level", 
        y="Income_Monthly",
        labels={
            "Income_Level":"Nivel Renda",
            "Income_Monthly":"Renda Mensal" 
        },
        title="5. Renda Mensal X Faixa de Renda",
        template=template
    )

    # Score alto realmente pega mais empréstimo?
    fig_score1 = px.histogram(
        df_filtered, 
        x="Score_Credito", 
        color="Has_Loan",
        nbins=30,
        labels={
            "Score_Credito":"Score",
            "Has_Loan":"Tem Empréstimo"
        },
        title="6. Score X Empréstimo",
        template=template
    )

    # Score X Nivel de Renda
    fig_score2 = px.box(
        df_filtered, 
        x="Income_Level", 
        y="Score_Credito",
        labels={
            "Income_Level":"Nivel Renda",
            "Score_Credito":"Score"
        },
        title="7. Score X Nivel de Renda",
        template=template
    )

    return (
        f"{total_clients}",
        f"{loan_rate:.2f}%",
        f"R$ {ticket:.2f}",
        f"{score:.0f}",
        fig_conver1,
        fig_conver2,
        fig_income,
        fig_scat,
        fig_ticket,
        fig_score1,
        fig_score2
    )


if __name__ == "__main__":
    app.run(debug=True, port=8051)