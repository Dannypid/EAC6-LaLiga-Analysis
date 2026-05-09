# Projecte: M03 - EAC6 - Anàlisi i Predicció de La Liga
**Autor:** Daniel Pastor Rodríguez
**Repositori GitHub:** [https://github.com/Dannypid/EAC6-LaLiga-Analysis](https://github.com/Dannypid/EAC6-LaLiga-Analysis)

Aquest projecte aplica tècniques de programació amb Python, anàlisi de dades (Pandas) i Machine Learning (Scikit-Learn) per analitzar i fer prediccions sobre els resultats de la lliga de futbol.

EAC6 per analitzar estadístiques, gols i classificar equips mitjançant K-Means.

## Estructura

El projecte s'ha dissenyat amb una arquitectura modular i organitzada:
 
```text
EAC6_Pastor_Rodriguez_Daniel/
├── doc/               # Documentació HTML generada automàticament (Pydoc)
├── screenshots/       # Captures de pantalla d'evidències d'execució
├── src/               # Codi font principal del projecte
│   ├── exercises/     # Mòduls individuals (ex1.py fins ex7.py)
│   ├── main.py        # Arxiu principal que orquestra tota l'execució
│   ├── img/           # Gràfiques i visualitzacions generades (EDA, Clústers)
│   ├── model/         # Models d'aprenentatge automàtic entrenats (.pkl)
│   ├── data/          # Conté el dataset `LaLiga_Matches.csv`.
│   └── config.py      # Arxiu de configuració amb constants globals
├── test/              # Tests unitaris per garantir la qualitat del codi
├── LICENSE            # Llicència d'ús i distribució del programari (MIT)
├── README.md          # Aquest document
└── requirements.txt   # Llistat de dependències per executar el projecte
```

![Resultat Estructura carpetes](screenshots/estructura_carpetes.png)


## Instal·lació del projecte

Per garantir que el codi s'executa correctament sense conflictes de versions, és necessari desplegar-lo en un entorn virtual net. Des de l'arrel del projecte, executa aquestes comandes a la teva terminal:

1. Crear un entorn virtual (venv) net:

```bash
python -m venv venv
```

2. Activar l'entorn virtual:

- A Windows: venv\Scripts\activate

- A macOS/Linux: source venv/bin/activate

3. Instal·lar les dependències des del requirements.txt:
```bash
pip install -r requirements.txt
```

## Execució del projecte
L'arquitectura del projecte permet executar tots els exercicis (de l'1 al 7) de forma completament seqüencial des d'un únic punt d'entrada.

Per llançar el projecte, cal situar-se dins la carpeta de codi i executar l'orquestrador:
```bash
cd src
python main.py
```


## Comprovació de l'anàlisi estàtic (Linting)

Per dur a terme l'anàlisi estàtic del codi i netejar els errors d'estil (Exercici 9) s'ha utilitzat l'eina **Pylint**.

S'ha configurat un fitxer `.pylintrc` personalitzat per adaptar l'anàlisi al context d'un projecte de Data Science i Machine Learning. S'han desactivat alertes específiques (com la `C0103`) per permetre l'ús de noms de variables curtes com `df` o `X`, que són l'estàndard de la indústria quan es treballa amb Pandas i Scikit-Learn.

### Com executar la comprovació

Per replicar la comprovació del linting, cal obrir la terminal, **situar-se dins de la carpeta `src/`** i executar la següent comanda:


```bash
python -m pylint main.py config.py exercises/
```

### Comprovació de Linting amb Pylint
*(Nota final de 8.89/10 aplicant el criteri establert per a Data Science)*
````
Captura de pantalla del listing:
![Resultat Pylint](screenshots/pylint_score.png)


## Generació de la Documentació (Pydoc)

 Totes les funcions desenvolupades disposen dels seus respectius docstrings. A partir d'aquests, s'ha autogenerat la documentació tècnica amb Pydoc.

Per generar els arxius HTML, des de la carpeta src/, executa:

```bash
python -m pydoc -w main config exercises.ex1 exercises.ex2 exercises.ex3 exercises.ex4 exercises.ex5 exercises.ex6 exercises.ex7
```

## Comprovació dels tests (Unit Testing)

S'ha implementat un test unitari per validar la lògica matemàtica de la funció fun_total_goals de l'exercici 6.

Per llançar el test automàtic, cal situar-se a l'arrel del projecte i executar: 

```bash
python -m unittest test.test_ex6
```

## Fitxers addicionals (Requirements i License)

- requirements.txt: Aquest fitxer conté totes les llibreries i les versions exactes necessàries (pandas, scikit-learn, matplotlib, etc.) per clonar l'entorn.

- LICENSE: S'inclou la llicència sota la qual es distribueix aquest projecte acadèmic per establir les normes d'ús de tercers.

## Pujada del projecte a GitHub

El control de versions és clau en aquest projecte. Per inicialitzar el repositori i pujar-lo a GitHub, s'han d'utilitzar les següents comandes a la terminal:

```bash
git init
git add .
git commit -m "Entrega final del projecte EAC6"
git branch -M main
git remote add origin https://github.com/Dannypid/EAC6-LaLiga-Analysis
git push -u origin main
```

