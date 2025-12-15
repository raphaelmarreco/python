import pandas as pd
import plotly.express as px
from dash import Dash, html, dcc


def cria_graficos(df):
    # 1. HISTOGRAMA – Distribuição de Preços
    fig1 = px.histogram(
        df,
        x='Preço',
        nbins=20,
        title='Histograma do Preço dos Produtos'
    )

    # 2. DISPERSÃO – Preço vs Avaliações
    fig2 = px.scatter(
        df,
        x='Preço',
        y='Nota',
        size='N_Avaliações',
        color='Nota',
        size_max=60,
        title='Dispersão – Preço vs Avaliações',
        labels={
            'Preço': 'Preço (R$)',
            'Nota': 'Nota do Produto'
        }
    )

    # 3. MAPA DE CALOR – Correlação
    df_corr = df[['N_Avaliações', 'Qtd_Vendidos_Cod', 'Preço']].corr()
    fig3 = px.imshow(
        df_corr,
        text_auto='.2f',
        color_continuous_scale='RdBu',
        title='Mapa de Calor das Correlações'
    )

    # 4. GRÁFICO DE BARRAS – Vendas por Gênero
    fig4 = px.bar(
        df,
        x='Gênero',
        y='Qtd_Vendidos_Cod',
        title='Total de Vendas por Gênero',
        labels={
            'Qtd_Vendidos_Cod': 'Quantidade Vendida'
        }
    )

    # 5. GRÁFICO DE PIZZA – Distribuição de Produtos por Nota
    fig5 = px.pie(
        df,
        names='Nota',
        title='Distribuição de Produtos por Nota'
    )

    # 6. GRÁFICO DE DENSIDADE – Distribuição das Notas
    fig6 = px.histogram(
        df,
        x='Nota',
        nbins=30,
        histnorm='density',
        title='Distribuição e Densidade das Notas dos Produtos',
        opacity=0.7
    )

    fig6.update_layout(
        xaxis_title='Nota',
        yaxis_title='Densidade'
    )

    return fig1, fig2, fig3, fig4, fig5, fig6


def cria_app(df):
    app = Dash(__name__)

    fig1, fig2, fig3, fig4, fig5, fig6 = cria_graficos(df)

    app.layout = html.Div(
        children=[
            html.H1("Dashboard de Análise de E-commerce", style={'textAlign': 'center'}),

            dcc.Graph(figure=fig1),
            dcc.Graph(figure=fig2),
            dcc.Graph(figure=fig3),
            dcc.Graph(figure=fig4),
            dcc.Graph(figure=fig5),
            dcc.Graph(figure=fig6),
        ],
        style={'width': '90%', 'margin': 'auto'}
    )

    return app


# ======================
# Execução
# ======================
df = pd.read_csv('ecommerce_estatistica.csv')

if __name__ == '__main__':
    app = cria_app(df)
    app.run(debug=True, port=8050)
