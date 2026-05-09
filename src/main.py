"""
Mòdul principal de l'EAC6.
Aquest script executa totes les anàlisis i models de Machine Learning
sobre el dataset de La Liga de manera seqüencial.
"""
import pandas as pd
import os
import config

# Importem els nostres mòduls fets a mida
from exercises import ex1
from exercises import ex2
from exercises import ex3
from exercises import ex4
from exercises import ex5
from exercises import ex6
from exercises import ex7


def main():
    """
    Funció principal que orquestra l'execució de tot l'EAC6.
    S'encarrega de crear les carpetes necessàries, carregar les dades
    i cridar de manera seqüencial els diferents exercicis (EDA, anàlisi
    de gols, clústers i prediccions), mostrant els resultats per consola.
    """
    # --- CONFIGURACIÓN INICIAL ---
    # Creem les carpetes de les imatges una sola vegada per a tot el proyecte
    if not os.path.exists("img"):
        os.makedirs("img")

    print("Iniciant execució de La Liga EAC6...\n")
    print(f"Alumne: {config.nom_alumne} iniciado correctamente.\n")
    # --- EXERCICI 1 ---
    print("="*50)
    print(" EXERCICI 1: EDA")
    print("="*50)
    # Cridem la funció des del mòdul ex1
    df_liga = ex1.load_and_eda("data/LaLiga_Matches.csv")
    print("PRIMERS 5 VALORS:")
    print(df_liga.head())
    print("\nINFO DEL DATASET:")
    df_liga.info()
    # Executem la funció de la gràfica
    ex1.plot_home_away_goals(df_liga)
    # --- EXERCICI 2 ---

    print("\n" + "="*50)
    print(" EXERCICI 2: PARTITS TOTALS JUGATS")
    print("="*50)
    matches_team_total = ex2.total_matches(df_liga)

    print("\nEls 10 equips amb més partits jugats:")
    print(matches_team_total.head(10))

    # Mostrem els equips que sempre han estat a primera
    maxim_partits = matches_team_total['Total_Matches'].max()
    equips_primera = matches_team_total[matches_team_total['Total_Matches'] == maxim_partits]

    print(f"\nEquips que sempre han estat a Primera Divisió ({maxim_partits} partits):")
    # Extraiem només els noms com a llista per mostrar-ho més net
    print(equips_primera['Team'].tolist())

    # Executem la funció de la gràfica
    ex2.plot_matches_team_total(matches_team_total)


    # --- EXERCICI 3 ---

    print("\n" + "="*50)
    print(" EXERCICI 3: DISTRIBUCIÓ DE GOLS")
    print("="*50)

    # Executem la funció per obtenir els dos DataFrames
    locals_df, visitants_df = ex3.goal_distribution(df_liga)

    # Mostrem els DataFrames resultants
    print("\nDataframe Distribució Gols Locals:")
    print(locals_df)

    print("\nDataframe Distribució Gols Visitants:")
    print(visitants_df)

    # Representació gràfica
    ex3.plot_goal_distribution(locals_df, visitants_df)



    # --- EXERCICI 4 ---
    print("\n" + "="*50)
    print(" EXERCICI 4: PARTITS GUANYATS A CASA/FORA")
    print("="*50)

    # Executem la funció
    ftr_df = ex4.FTR(df_liga)

    # Mostrem el dataframe resultant
    print("\nDataframe de Resultats (FTR):")
    print(ftr_df)

    # Representació gràfica
    ex4.plot_FTR(ftr_df)


    # --- EXERCICI 5 ---
    print("\n" + "="*50)
    print(" EXERCICI 5: CLASSIFICACIÓ GLOBAL (PUNTS)")
    print("="*50)

    # Afegim els punts i mostrem
    df_liga = ex5.add_points(df_liga)
    print("\nPrimers 10 valors amb les noves columnes de punts:")
    # Mostrem només les columnes mes rellevantss
    print(df_liga[['HomeTeam', 'AwayTeam', 'FTR', 'points_home', 'points_away']].head(10))

    # Calculem els punts totals
    series_punts, df_punts = ex5.fun_total_points(df_liga)

    print("\nPrimers 10 valors del DataFrame de Punts Totals:")
    print(df_punts.head(10))

    # 3. Descobrim el guanyador
    campio = ex5.guanyador_historic(df_punts)
    print("\n" + "*"*40)
    print(f" EL GUANYADOR HISTÒRIC ÉS: {campio}")
    print("*"*40 + "\n")


    # --- EXERCICI 6 ---
    print("\n" + "="*50)
    print(" EXERCICI 6: DATAFRAME RESUM I CAPACITAT ESTADIS")
    print("="*50)

    # Gols totals a tota la lliga
    h_goals, a_goals, t_goals = ex6.fun_total_goals(df_liga)
    print("\nGols històrics a La Liga:")
    print(f"- Locals: {h_goals}")
    print(f"- Visitants: {a_goals}")
    print(f"- TOTALS: {t_goals}")

    # Gols per equip
    home_goals_df, away_goals_df, total_goals_df = ex6.fun_total_goals_by_team(df_liga)
    print("\nPrimers 10 valors de Total Gols per equip:")
    print(total_goals_df.head(10))

    # Creació del Resum
    resum_1996_2025 = ex6.fun_resum_1996_2025(df_punts, home_goals_df, away_goals_df, total_goals_df)
    print("\nPrimers valors del Dataframe Resum:")
    print(resum_1996_2025.head())
    # Diccionari d'estadis
    stadium_capacity = {
    'Alaves': 19840, 'Albacete': 17524, 'Almeria': 18331, 'Ath Bilbao': 53331,
    'Ath Madrid': 68456, 'Barcelona': 99354, 'Betis': 60270, 'Cadiz': 21094,
    'Celta': 29000, 'Compostela': 16666, 'Cordoba': 20989, 'Eibar': 8164,
    'Elche': 36017, 'Espanol': 40500, 'Extremadura': 11580, 'Getafe': 17393,
    'Gimnastic': 14600, 'Girona': 11810, 'Granada': 19336, 'Hercules': 29500,
    'Huesca': 9100, 'La Coruna': 32490, 'Las Palmas': 32400, 'Leganes': 12454,
    'Levante': 26354, 'Logrones': 16000, 'Malaga': 30044, 'Mallorca': 23142,
    'Merida': 14600, 'Murcia': 31179, 'Numancia': 8261, 'Osasuna': 23576,
    'Oviedo': 30500, 'Real Madrid': 81044, 'Recreativo': 21670, 'Salamanca': 17341,
    'Santander': 22222, 'Sevilla': 43883, 'Sociedad': 39500, 'Sp Gijon': 29029,
    'Tenerife': 22824, 'Valencia': 48600, 'Valladolid': 27618, 'Vallecano': 14505,
    'Villareal': 22500, 'Villarreal': 22500, 'Xerez': 20523, 'Zaragoza': 20000
    }

    resum_amb_estadis = ex6.add_stadium_capacity(resum_1996_2025, stadium_capacity)

    print("\nPrimers valors del Dataframe Resum amb ESTADIS:")
    print(resum_amb_estadis.head())


    # --- EXERCICI 7 ---

    # --- EXERCICI 7.1 ---
    print("\n" + "="*50)
    print(" EXERCICI 7.1: MODEL DE CLÚSTERS (K=3)")
    print("="*50)

    # Entrenem el model amb 3 clústers
    kmeans_3 = ex7.model_clusters(resum_amb_estadis, num_clusters=3)

    print("\nLabels obtinguts pel model (Clúster assignat a cada equip):")
    print(kmeans_3.labels_)

    # Assignem els clústers al dataset
    df_clusters_3 = ex7.assignacio_clusters(resum_amb_estadis, kmeans_3)

    print("\nPrimers valors del dataframe amb els clústers assignats:")
    print(df_clusters_3[['Team', 'Total_Points', 'Stadium_Capacity', 'Cluster']].head())

    # Representació gràfica 1 (Gols vs Punts)
    ex7.plot_clusters(df_clusters_3, 'Total_Goals', 'Total_Points')

    # Representació gràfica 2 (Capacitat Estadi vs Punts)
    ex7.plot_clusters(df_clusters_3, 'Stadium_Capacity', 'Total_Points')


    # --- EXERCICI 7.2 ---
    print("\n" + "="*50)
    print(" EXERCICI 7.2: MODEL DE CLÚSTERS (K=4)")
    print("="*50)

    # Reutilitzem les funcions
    kmeans_4 = ex7.model_clusters(resum_amb_estadis, num_clusters=4)
    df_clusters_4 = ex7.assignacio_clusters(resum_amb_estadis, kmeans_4)

    # Gràfiques
    ex7.plot_clusters(df_clusters_4, 'Total_Goals', 'Total_Points')

    # Lògica d'anàlisi
    mitjanes_per_cluster = df_clusters_4.groupby('Cluster')['Total_Points'].mean()
    cluster_elit_id = mitjanes_per_cluster.idxmax()

    equips_elit = df_clusters_4[df_clusters_4['Cluster'] == cluster_elit_id]
    llista_equips_elit = equips_elit['Team'].tolist()

    print(f"El clúster dels millors és el número: {cluster_elit_id}")
    print(f"1. Quants equips hi ha en el clúster dels millors? Hi ha {len(llista_equips_elit)} equips")
    print(f"2. Quins són? {', '.join(llista_equips_elit)}")


    # --- EXERCICI 7.3 ---
    print("\n" + "="*50)
    print(" EXERCICI 7.3: PREDICCIÓ D'UN NOU VALOR")
    print("="*50)

    # Cridem la funció i "atrapem" les dues coses que ens retorna
    nom_equip, cluster_predit = ex7.prediccio_nou_equip()

    # Fem el print exactament com el tenies tu originalment, però des del main
    print(f"\nL'equip '{nom_equip}' ha estat assignat al Clúster número: {cluster_predit}")
    print("="*50 + "\n")


if __name__ == "__main__":
    main()