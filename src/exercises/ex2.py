import pandas as pd
import matplotlib.pyplot as plt
import config  # Importem el nostre fitxer de variables globals

def total_matches(data: pd.DataFrame) -> pd.DataFrame:
    """
    Calcula el total de partits jugats per cada equip (local + visitant).
    Retorna un DataFrame ordenat de major a menor nombre de partits.
    """
    # Comptem quantes vegades apareix cada equip a la columna HomeTeam i AwayTeam
    # (El dataset de Kaggle anomena aquestes columnes 'HomeTeam' i 'AwayTeam')
    home_matches = data['HomeTeam'].value_counts()
    away_matches = data['AwayTeam'].value_counts()
    # Sumem els partits. Utilitzem add() amb fill_value=0 per evitar errors si falten dades
    total = home_matches.add(away_matches, fill_value=0).astype(int)
    # Convertim la Sèrie resultant en un DataFrame
    matches_team_total = total.reset_index()
    matches_team_total.columns = ['Team', 'Total_Matches']
    
    # Ordenem de més partits a menys partits
    matches_team_total = matches_team_total.sort_values(by='Total_Matches', ascending=False).reset_index(drop=True)
    return matches_team_total

def plot_matches_team_total(matches_team_total: pd.DataFrame) -> None:
    """
    Genera i guarda un gràfic de barres amb els partits totals per equip.
    """
    plt.figure(figsize=(16, 6)) # Fem la figura ampla perquè hi ha molts equips
    
    # Dibuixem el gràfic de barres
    plt.bar(matches_team_total['Team'], matches_team_total['Total_Matches'], color='coral')
    # Girem els noms dels equips 90 graus perquè no es solapin
    plt.xticks(rotation=90, fontsize=8)
    plt.title('Total de Partits Jugats per Equip')
    plt.xlabel('Equips')
    plt.ylabel('Número de partits total')
    plt.tight_layout()
    
    # Guardem la imatge
    nom_arxiu = f"img/grafica_ex2_{config.nom_alumne}_{config.date_time}.png"
    plt.savefig(nom_arxiu)
    
    # No posem print() a dins de la funció seguint la normativa!
    plt.show()