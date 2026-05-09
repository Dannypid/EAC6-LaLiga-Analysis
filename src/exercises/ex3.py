
import pandas as pd
import matplotlib.pyplot as plt
import config
from typing import Tuple

def goal_distribution(data: pd.DataFrame) -> Tuple[pd.DataFrame, pd.DataFrame]:
    """
    Calcula la freqüència de cada nombre de gols (0, 1, 2...) marcats
    per equips locals i visitants. Retorna dos DataFrames.
    """
    # Gols Locals (FTHG)
    distr_gols_locals = data['FTHG'].value_counts().sort_index().to_frame(name='Num_Partits')
    distr_gols_locals.index.name = 'FTHG'
    # Gols Visitants (FTAG)
    distr_gols_visitants = data['FTAG'].value_counts().sort_index().to_frame(name='Num_Partits')
    distr_gols_visitants.index.name = 'FTAG'
    return distr_gols_locals, distr_gols_visitants

def plot_goal_distribution(distr_gols_locals: pd.DataFrame, distr_gols_visitants: pd.DataFrame) -> None:
    """
    Dibuixa dos gràfics de barres (subplots) comparant la distribució
    de gols locals i visitants.
    """
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    # Plot 1: Locals
    axes[0].bar(distr_gols_locals.index, distr_gols_locals['Num_Partits'], color='skyblue', edgecolor='black')
    axes[0].set_title('Distribució de Gols (Equips Locals)')
    axes[0].set_xlabel('Gols marcats (FTHG)')
    axes[0].set_ylabel('Número de partits')

    # l'eix X mostra tots els números
    axes[0].set_xticks(distr_gols_locals.index)
    # Plot 2: Visitants
    axes[1].bar(distr_gols_visitants.index, distr_gols_visitants['Num_Partits'], color='lightgreen', edgecolor='black')
    axes[1].set_title('Distribució de Gols (Equips Visitants)')
    axes[1].set_xlabel('Gols marcats (FTAG)')
    axes[1].set_ylabel('Número de partits')
    axes[1].set_xticks(distr_gols_visitants.index)
    plt.suptitle('Freqüència de Gols a La Liga (1995 - 2020)')
    plt.tight_layout()
    # Guardem la imatge
    nom_arxiu = f"img/grafica_ex3_{config.nom_alumne}_{config.date_time}.png"
    plt.savefig(nom_arxiu)
    # Mostrem per pantalla
    plt.show()
