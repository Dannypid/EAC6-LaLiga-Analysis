import pandas as pd
import matplotlib.pyplot as plt
import config

def FTR(data: pd.DataFrame) -> pd.DataFrame:
    """
    Calcula la quantitat de victòries locals (H), visitants (A) i empats (D).
    Retorna un DataFrame amb els resultats.
    """
    # Comten quates lletres hi ha al FTR de cadascuna
    resultats = data['FTR'].value_counts()
    
    # Ho convertim en un DataFrame i netegem els noms de les columnes
    ftr = resultats.reset_index()
    ftr.columns = ['Resultat', 'Num_Partits']
    return ftr

def plot_FTR(ftr: pd.DataFrame) -> None:
    """
    Dibuixa un gràfic de barres amb els resultats dels partits.
    """
    plt.figure(figsize=(8, 6))
    # Creem el gràfic de barres.
    barres = plt.bar(ftr['Resultat'], ftr['Num_Partits'],
                    color=['skyblue', 'lightgreen', 'lightgray'],
                    edgecolor='black')
    
    plt.title('Resultats a Final de Partit (1995-2020)')
    plt.xlabel('Resultat (H = Local, A = Visitant, D = Empat)')
    plt.ylabel('Número de partits')
    # Afegim el número exacte a sobre de cada barra
    for barra in barres:
        alcada = barra.get_height() # Obtenim el número de partits de la barra
        plt.text(barra.get_x() + barra.get_width()/2., alcada + 50,
                f'{int(alcada)}', ha='center', va='bottom', fontweight='bold')
    plt.tight_layout()
    # Guardem la imatge
    nom_arxiu = f"img/grafica_ex4_{config.nom_alumne}_{config.date_time}.png"
    plt.savefig(nom_arxiu)
    # Mostrem per pantalla
    plt.show()