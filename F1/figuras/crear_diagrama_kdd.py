"""Genera F1/figuras/diagrama_kdd.png.

Diagrama de flujo del proceso KDD aplicado al proyecto de rotación
laboral (IBM HR Analytics), con la función del modelo de Machine
Learning en cada etapa. Aporte de Lenin Morales Salas (rama f1-lenin).

Uso, desde la raíz del repositorio:
    python F1/figuras/crear_diagrama_kdd.py
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch


DESTINO = Path(__file__).resolve().parent / "diagrama_kdd.png"

AZUL = "#1f4e79"
AZUL_CLARO = "#dbe7f3"
NARANJO = "#c55a11"
NARANJO_CLARO = "#fbe5d6"
GRIS = "#595959"

ETAPAS = [
    {
        "nombre": "1. Selección",
        "fase": "F1",
        "proyecto": "IBM HR Analytics:\n1.470 trabajadores\n× 35 variables.\nObjetivo: Attrition.",
        "modelo": "Define qué datos se\nnecesitan: una etiqueta\ny predictores conocidos\nantes del egreso.",
    },
    {
        "nombre": "2. Preprocesamiento",
        "fase": "F1–F2",
        "proyecto": "0 nulos, 0 duplicados.\nIdentificar el ID y\n3 columnas constantes.\nDepuración en F2.",
        "modelo": "Exige datos completos\ny consistentes;\nlas columnas sin\nvariación no aportan.",
    },
    {
        "nombre": "3. Transformación",
        "fase": "F2",
        "proyecto": "Partición estratificada.\nCodificar variables y\nescalar si corresponde.\nAjustar en entrenamiento.",
        "modelo": "Adapta las variables\na lo que cada algoritmo\nadmite, sin aprender\nde los datos de prueba.",
    },
    {
        "nombre": "4. Minería de datos",
        "fase": "F3",
        "proyecto": "Entrenar y comparar\nclasificadores binarios.\nSelección de algoritmos\nen fases posteriores.",
        "modelo": "Aprende patrones con\nejemplos etiquetados.\nEstima probabilidades\ncuando corresponde.",
    },
    {
        "nombre": "5. Interpretación\ny evaluación",
        "fase": "F3–F4",
        "proyecto": "Recall, precisión, F1,\nROC-AUC y PR-AUC.\nClase minoritaria:\n16,12 %.",
        "modelo": "Errores y factores del\nmodelo se traducen en\nconocimiento útil para\ngestión de personas.",
    },
]


def caja(ax, x, y, w, h, fondo, borde, lw=1.4):
    ax.add_patch(
        FancyBboxPatch(
            (x, y), w, h,
            boxstyle="round,pad=0,rounding_size=0.012",
            facecolor=fondo, edgecolor=borde, linewidth=lw
        )
    )


def flecha(ax, inicio, fin, color, estilo="-|>", conexion="arc3", lw=1.6, ls="-"):
    ax.add_patch(
        FancyArrowPatch(
            inicio, fin,
            arrowstyle=estilo, mutation_scale=14,
            color=color, linewidth=lw, linestyle=ls,
            connectionstyle=conexion
        )
    )


def main():
    fig, ax = plt.subplots(figsize=(13, 6.4), dpi=200)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    ax.text(
        0.5, 0.965,
        "Proceso KDD aplicado a la predicción de la rotación laboral",
        ha="center", va="center", fontsize=15, fontweight="bold", color=AZUL
    )
    ax.text(
        0.5, 0.92,
        "Datos → conocimiento: cada etapa indica qué se hace en el proyecto "
        "y qué función cumple el modelo de Machine Learning supervisado",
        ha="center", va="center", fontsize=9.5, color=GRIS
    )

    n = len(ETAPAS)
    margen, separacion = 0.05, 0.03
    ancho = (1 - margen - 0.01 - (n - 1) * separacion) / n

    y_titulo, h_titulo = 0.75, 0.1
    y_proy, h_proy = 0.5, 0.22
    y_mod, h_mod = 0.24, 0.22

    ax.text(0.022, y_proy + h_proy / 2, "En el\nproyecto", rotation=90,
            ha="center", va="center", fontsize=8, color=AZUL, fontweight="bold")
    ax.text(0.022, y_mod + h_mod / 2, "Función del\nmodelo", rotation=90,
            ha="center", va="center", fontsize=8, color=NARANJO, fontweight="bold")

    for i, etapa in enumerate(ETAPAS):
        x = margen + i * (ancho + separacion)
        cx = x + ancho / 2

        caja(ax, x, y_titulo, ancho, h_titulo, AZUL, AZUL)
        ax.text(cx, y_titulo + h_titulo / 2, etapa["nombre"], ha="center",
                va="center", fontsize=9.6, fontweight="bold", color="white")
        ax.text(x + ancho - 0.008, y_titulo + h_titulo + 0.012, etapa["fase"],
                ha="right", va="bottom", fontsize=8, color=GRIS)

        caja(ax, x, y_proy, ancho, h_proy, AZUL_CLARO, AZUL, lw=1)
        ax.text(cx, y_proy + h_proy / 2, etapa["proyecto"], ha="center",
                va="center", fontsize=8, color="#1a1a1a", linespacing=1.4)

        caja(ax, x, y_mod, ancho, h_mod, NARANJO_CLARO, NARANJO, lw=1)
        ax.text(cx, y_mod + h_mod / 2, etapa["modelo"], ha="center",
                va="center", fontsize=8, color="#1a1a1a", linespacing=1.4)

        if i < n - 1:
            flecha(ax, (x + ancho + 0.002, y_titulo + h_titulo / 2),
                   (x + ancho + separacion - 0.002, y_titulo + h_titulo / 2), AZUL)

    x_ini = margen + ancho / 2
    x_fin = margen + (n - 1) * (ancho + separacion) + ancho / 2
    flecha(ax, (x_fin, y_mod - 0.01), (x_ini, y_mod - 0.01), NARANJO,
           conexion="arc3,rad=-0.12", ls="--", lw=1.4)
    ax.text(
        0.5, 0.07,
        "Retroalimentación: si la evaluación no es satisfactoria, se vuelve a "
        "seleccionar, preparar o transformar los datos (proceso iterativo).",
        ha="center", va="center", fontsize=9, color=NARANJO, style="italic"
    )

    ax.text(
        0.99, 0.008,
        "Fuente: elaboración propia a partir de Fayyad et al. (1996) y del dataset "
        "IBM HR Analytics. F1–F4: fase del proyecto en que se aborda cada etapa.",
        ha="right", va="bottom", fontsize=7, color=GRIS
    )

    fig.savefig(DESTINO, dpi=200, bbox_inches="tight", facecolor="white")
    print("Diagrama generado:", DESTINO)


if __name__ == "__main__":
    main()
