import pandas as pd
from typing import Tuple


def add_points(data: pd.DataFrame) -> pd.DataFrame:
    """
    Afegeix les columnes 'points_home' i 'points_away' basant-se en el resultat FTR.
    Victòria = 3, Empat = 1, Derrota = 0.
    """
    # Treballem amb una còpia per no alterar el dataframe original sense voler
    df_result = data.copy()
    # Creem "diccionaris de traducció" per als punts
    dic_home = {'H': 3, 'D': 1, 'A': 0}
    dic_away = {'H': 0, 'D': 1, 'A': 3}
    # La funció .map() llegeix la columna FTR i substitueix la lletra pel número del diccionari
    df_result['points_home'] = df_result['FTR'].map(dic_home)
    df_result['points_away'] = df_result['FTR'].map(dic_away)
    return df_result


def fun_total_points(data: pd.DataFrame) -> Tuple[pd.Series, pd.DataFrame]:
    """
    Calcula els punts totals històrics de cada equip (casa + fora).
    Retorna les dades tant en format Series com en format DataFrame.
    """
    # Agrupem per equip i sumem tots els punts que han aconseguit
    punts_casa = data.groupby('HomeTeam')['points_home'].sum()
    punts_fora = data.groupby('AwayTeam')['points_away'].sum()
    # Sumem els punts de casa i fora i ordenem de més a menys
    series_totals = punts_casa.add(punts_fora, fill_value=0).sort_values(ascending=False)
    # Convertim aquesta Series en un DataFrame
    df_totals = series_totals.reset_index()
    df_totals.columns = ['Team', 'Total_Points']
    return series_totals, df_totals


def guanyador_historic(df_total_points: pd.DataFrame) -> str:
    """
    Busca quin és l'equip amb la màxima puntuació al DataFrame i retorna el seu nom.
    """
    # .idxmax() ens diu a quina fila (índex) hi ha el valor més alt de punts
    fila_guanyadora = df_total_points['Total_Points'].idxmax()
    # Extraiem el nom de l'equip que està en aquella fila
    nom_equip = df_total_points.loc[fila_guanyadora, 'Team']
    return str(nom_equip)
