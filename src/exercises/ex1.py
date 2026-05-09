import pandas as pd
import matplotlib.pyplot as plt
import config   # Importem el nostre fitxer de variables globals

def load_and_eda(file_path: str) -> pd.DataFrame:
    """Carrega el dataset i elimina columnes innecessàries."""
    df = pd.read_csv(file_path)
    columnes_a_eliminar = ["HTHG", "HTAG", "HTR"]
    df = df.drop(columns=columnes_a_eliminar, errors='ignore')
    return df

def plot_home_away_goals(data: pd.DataFrame) -> None:
    """Genera un boxplot per comparar els gols de l'equip local vs visitant."""
    fig, axes = plt.subplots(1, 2, figsize=(12, 6))
    axes[0].boxplot(data['FTHG'].dropna())
    axes[0].set_title('Gols Equip Local (FTHG)')
    axes[0].set_ylabel('Nombre de gols')
    axes[1].boxplot(data['FTAG'].dropna())
    axes[1].set_title('Gols Equip Visitant (FTAG)')
    axes[1].set_ylabel('Nombre de gols')
    
    plt.suptitle('Distribució de Gols: Local vs Visitant (La Liga)')
    plt.tight_layout()
    
    nom_arxiu = f"img/grafica_ex1_{config.nom_alumne}_{config.date_time}.png"
    plt.savefig(nom_arxiu)
    plt.show()