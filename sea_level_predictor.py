import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Importar datos
    df = pd.read_csv("epa-sea-level.csv")

    # Crear scatter plot
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.scatter(df['Year'], df['CSIRO Adjusted Sea Level'], alpha=0.7)

    # Línea de mejor ajuste (todos los datos)
    res_all = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    x_all = range(1880, 2051)
    y_all = res_all.slope * pd.Series(x_all) + res_all.intercept
    ax.plot(x_all, y_all, 'r', label="Fit: 1880-2050")

    # Línea de mejor ajuste (desde 2000)
    df_recent = df[df['Year'] >= 2000]
    res_recent = linregress(df_recent['Year'], df_recent['CSIRO Adjusted Sea Level'])
    x_recent = range(2000, 2051)
    y_recent = res_recent.slope * pd.Series(x_recent) + res_recent.intercept
    ax.plot(x_recent, y_recent, 'g', label="Fit: 2000-2050")

    # Etiquetas y título
    ax.set_title("Rise in Sea Level")
    ax.set_xlabel("Year")
    ax.set_ylabel("Sea Level (inches)")
    ax.legend()

    # Guardar y devolver figura
    fig.savefig("sea_level_plot.png")
    return fig
