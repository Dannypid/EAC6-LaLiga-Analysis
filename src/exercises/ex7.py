# Llibreries estàndard de Python
import pickle
from typing import Tuple

# Llibreries de tercers (instal·lades)
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# Els teus propis mòduls locals
import config

def model_clusters(df: pd.DataFrame, num_clusters: int):
    """
    Entrena un model KMeans per agrupar equips.
    Escala les dades i guarda el model en un arxiu .pkl.
    """
    # Definim les columnes numèriques
    columnes_x = ['Total_Points', 'Home_Goals', 'Away_Goals', 'Total_Goals', 'Stadium_Capacity']
    # Omplim possibles NaN amb 0
    X = df[columnes_x].fillna(0)
    # Escalem els valors (Imprescindible per a KMeans)
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    # Entrenament del model
    kmeans = KMeans(n_clusters=num_clusters, random_state=42, n_init=10)
    kmeans.fit(X_scaled)
    # Guardem el model en un diccionari per no perdre el scaler
    diccionari_model = {
        'scaler': scaler,
        'num_clusters': num_clusters,
        'kmeans': kmeans
    }
    # Ruta de guardat
    ruta_model = f"model/model_{num_clusters}.pkl"
    with open(ruta_model, "wb") as f:
        pickle.dump(diccionari_model, f)
    return kmeans

def assignacio_clusters(df: pd.DataFrame, kmeans: KMeans) -> pd.DataFrame:
    """
    Crea una còpia del dataset i li afegeix la columna 'Cluster'.
    """
    df_result = df.copy()
    df_result['Cluster'] = kmeans.labels_
    return df_result

def plot_clusters(df: pd.DataFrame, attr1: str, attr2: str) -> None:
    """
    Dibuixa un gràfic de dispersió per veure els clústers.
    """
    plt.figure(figsize=(10, 6))
    scatter = plt.scatter(df[attr1], df[attr2], c=df['Cluster'], cmap='viridis',
                        s=100, edgecolor='black', alpha=0.8)
    plt.title(f'Clústers d\'equips: {attr1} vs {attr2}')
    plt.xlabel(attr1)
    plt.ylabel(attr2)
    plt.legend(*scatter.legend_elements(), title="Clúster")
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.tight_layout()

    # Calculem quants clústers diferents hi ha K
    k = df['Cluster'].nunique()
    # Guardem la imatge
    nom_arxiu = f"img/grafica_ex7_k{k}_{attr1}_{attr2}_{config.nom_alumne}_{config.date_time}.png"
    plt.savefig(nom_arxiu)
    plt.show()


# EXERCICI 7.3
def prediccio_nou_equip() -> Tuple[str, int]:
    """
    Carrega el model de 4 clústers guardat al disc, escala les dades
    d'un nou equip i prediu a quin clúster pertany.
    """
    # Dades
    data = {
        "team_name": ["Europa"],
        "points": [1150],
        "home_goals": [650],
        "away_goals": [440],
        "total_goals": [1090],
        "stadium_capacity": [28000]
    }
    df_nou = pd.DataFrame(data)
    # Carrega del model des de l'arxiu .pkl
    ruta_model = "model/model_4.pkl"

    # import pickle
    with open(ruta_model, "rb") as f:
        model_guardat = pickle.load(f)
    scaler_entrenat = model_guardat['scaler']
    kmeans_entrenat = model_guardat['kmeans']
    # Preparem les dades X
    X_nou = pd.DataFrame({
        'Total_Points': df_nou['points'],
        'Home_Goals': df_nou['home_goals'],
        'Away_Goals': df_nou['away_goals'],
        'Total_Goals': df_nou['total_goals'],
        'Stadium_Capacity': df_nou['stadium_capacity']
    })
    # Escalem les dades
    X_nou_scaled = scaler_entrenat.transform(X_nou)
    # Predicció
    cluster_predit = kmeans_entrenat.predict(X_nou_scaled)[0]
    nom_equip = df_nou['team_name'][0]
    # Retornem els valors
    return str(nom_equip), int(cluster_predit)