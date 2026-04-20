from dash import Dash, dcc, html, Input, Output
import plotly.express as px
from data_prep import (
    load_data, get_summary, get_top_countries,
    get_daily_global, get_continent_summary
)

# ── Load data ────────────────────────────────────────────
df = load_data()
summary = get_summary(df)
countries = sorted(df['location'].unique())

app = Dash(__name__)


# ── Helper functions (HARUS di atas layout) ──────────────
def metric_card(label, value, color):
    return html.Div([
        html.P(label, style={'margin': '0', 'fontSize': '13px', 'color': '#666'}),
        html.H2(value, style={'margin': '4px 0 0', 'color': color, 'fontSize': '28px'})
    ], style={
        'background': 'white', 'padding': '16px 20px',
        'borderRadius': '10px', 'boxShadow': '0 2px 8px rgba(0,0,0,0.08)',
        'borderLeft': f'4px solid {color}'
    })


def make_daily_trend(df):
    daily = get_daily_global(df)
    fig = px.area(daily, x='date', y='new_cases',
                  color_discrete_sequence=['#3498db'])
    fig.update_layout(
        plot_bgcolor='white', paper_bgcolor='white',
        yaxis_title='Kasus Baru', xaxis_title='',
        margin=dict(t=10, b=10)
    )
    return fig


def make_continent_pie(df):
    cont = get_continent_summary(df)
    fig = px.pie(cont, names='continent', values='total_cases',
                 color_discrete_sequence=px.colors.qualitative.Set2)
    fig.update_layout(margin=dict(t=10, b=10))
    return fig


# ── Layout ───────────────────────────────────────────────
app.layout = html.Div([

    # Header
    html.Div([
        html.H1("🏥 COVID-19 Global Health Dashboard",
                style={'color': 'white', 'margin': '0', 'fontSize': '24px'}),
        html.P("Data source: Our World in Data",
               style={'color': '#aaa', 'margin': '4px 0 0'})
    ], style={'background': '#1a1a2e', 'padding': '20px 30px'}),

    # Metric cards
    html.Div([
        metric_card("Total Countries", f"{summary['total_countries']:,}", "#3498db"),
        metric_card("Total Cases", f"{summary['total_cases']/1e6:.1f}M", "#e74c3c"),
        metric_card("Total Deaths", f"{summary['total_deaths']/1e6:.1f}M", "#e67e22"),
        metric_card("Vaccinations", f"{summary['total_vaccinations']/1e9:.1f}B", "#2ecc71"),
    ], style={
        'display': 'grid', 'gridTemplateColumns': 'repeat(4, 1fr)',
        'gap': '16px', 'padding': '24px 30px'
    }),

    # Tren harian global
    html.Div([
        html.H3("Tren Kasus Harian Global", style={'marginBottom': '12px'}),
        dcc.Graph(id='daily-trend', figure=make_daily_trend(df))
    ], style={'padding': '0 30px 24px'}),

    # Top countries + pie chart
    html.Div([
        html.Div([
            html.H3("Perbandingan Antar Negara"),
            html.Label("Pilih metrik:"),
            dcc.Dropdown(
                id='metric-dropdown',
                options=[
                    {'label': 'Total Kasus', 'value': 'total_cases'},
                    {'label': 'Total Kematian', 'value': 'total_deaths'},
                    {'label': 'Total Vaksinasi', 'value': 'total_vaccinations'},
                ],
                value='total_cases',
                clearable=False,
                style={'marginBottom': '12px'}
            ),
            dcc.Graph(id='top-countries-chart')
        ], style={'flex': '1'}),

        html.Div([
            html.H3("Distribusi Kasus per Benua"),
            dcc.Graph(id='continent-pie', figure=make_continent_pie(df))
        ], style={'flex': '1'})

    ], style={'display': 'flex', 'gap': '24px', 'padding': '0 30px 24px'}),

    # Tren per negara
    html.Div([
        html.H3("Tren Kasus per Negara"),
        html.Label("Pilih negara (bisa lebih dari satu):"),
        dcc.Dropdown(
            id='country-dropdown',
            options=[{'label': c, 'value': c} for c in countries],
            value=['Indonesia', 'United States', 'India'],
            multi=True,
            style={'marginBottom': '12px'}
        ),
        dcc.Graph(id='country-trend')
    ], style={'padding': '0 30px 40px'})

], style={'fontFamily': 'sans-serif', 'background': '#f5f6fa', 'minHeight': '100vh'})


# ── Callbacks ────────────────────────────────────────────
@app.callback(
    Output('top-countries-chart', 'figure'),
    Input('metric-dropdown', 'value')
)
def update_top_countries(metric):
    top = get_top_countries(df, metric=metric)
    fig = px.bar(top, x=metric, y='location', orientation='h',
                 color_discrete_sequence=['#e74c3c'])
    fig.update_layout(
        plot_bgcolor='white', paper_bgcolor='white',
        yaxis_title='', margin=dict(t=10, b=10)
    )
    fig.update_yaxes(autorange='reversed')
    return fig


@app.callback(
    Output('country-trend', 'figure'),
    Input('country-dropdown', 'value')
)
def update_country_trend(selected_countries):
    filtered = df[df['location'].isin(selected_countries)]
    fig = px.line(filtered, x='date', y='new_cases',
                  color='location',
                  color_discrete_sequence=px.colors.qualitative.Set1)
    fig.update_layout(
        plot_bgcolor='white', paper_bgcolor='white',
        yaxis_title='Kasus Baru', xaxis_title='',
        margin=dict(t=10, b=10)
    )
    return fig


# ── Run ──────────────────────────────────────────────────
if __name__ == '__main__':
    app.run(debug=True)