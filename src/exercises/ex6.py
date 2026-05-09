import pandas as pd
from typing import Tuple


def fun_total_goals(data: pd.DataFrame) -> Tuple[int, int, int]:
    """
    Calcula el total de gols marcats a tota la lliga (locals, visitants i suma total).
    Retorna els tres valors com a números enters (Tuple).
    """
    # Sumem tota la columna i ho convertim a enter
    home_goals = int(data['FTHG'].sum())
    away_goals = int(data['FTAG'].sum())
    total_goals = home_goals + away_goals
    return home_goals, away_goals, total_goals


def fun_total_goals_by_team(data: pd.DataFrame) -> Tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """
    Calcula els gols locals, visitants i totals per a cada equip.
    Retorna tres DataFrames.
    """
    # Gols a casa
    home_goals = data.groupby('HomeTeam')['FTHG'].sum().reset_index()
    home_goals.columns = ['Team', 'Home_Goals']
    # Gols a fora
    away_goals = data.groupby('AwayTeam')['FTAG'].sum().reset_index()
    away_goals.columns = ['Team', 'Away_Goals']
    # Gols totals
    total_goals = pd.merge(home_goals, away_goals, on='Team', how='outer')
    # Sumem omplint els buits amb 0
    total_goals['Total_Goals'] = total_goals['Home_Goals'].fillna(0) + total_goals['Away_Goals'].fillna(0)
    # Guardem l'equip i el total, i ordenem
    total_goals_final = total_goals[['Team', 'Total_Goals']].sort_values(by='Total_Goals', ascending=False)
    return home_goals, away_goals, total_goals_final


def fun_resum_1996_2025(pts_df: pd.DataFrame, hg_df: pd.DataFrame, ag_df: pd.DataFrame, tg_df: pd.DataFrame) -> pd.DataFrame:
    """
    Concatena 4 dataframes per crear una taula resum per equip.
    """
    # Fem l'índex sigui el nom de l'equip
    df1 = pts_df.set_index('Team')
    df2 = hg_df.set_index('Team')
    df3 = ag_df.set_index('Team')
    df4 = tg_df.set_index('Team')
    resum = pd.concat([df1, df2, df3, df4], axis=1)
    # Restauren el index
    resum = resum.reset_index()
    # Tornem a renomenar la columna com a 'Team'
    resum = resum.rename(columns={'index': 'Team'})
    # Eliminem posibles NaN i ordenem
    resum = resum.sort_values(by='Total_Points', ascending=False).fillna(0)
    return resum


def add_stadium_capacity(resum_1996_2025: pd.DataFrame, stadium_capacity: dict) -> pd.DataFrame:
    """
    Afegeix la columna 'Capacity' mapejant el diccionari amb el nom de l'equip.
    """
    df = resum_1996_2025.copy()
    df['Stadium_Capacity'] = df['Team'].map(stadium_capacity)
    return df
