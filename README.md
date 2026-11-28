# Classificació dels pingüins de Palmer

Projecte corresponent a la tasca avaluable CE_5073 3.1 del mòdul de Programació d'intel·ligència artificial de l'IEDIB.

## Objectiu

Predir l'espècie d'un pingüí a partir de les seves característiques físiques, el sexe i l'illa on es troba.

## Models implementats

- Regressió logística
- Màquines de suport vectorial (SVM)
- Arbres de decisió
- K veïnats més propers (KNN)

## Configuració de l'entorn

```bash
conda env create -f environment.yml
conda activate pinguins
```

## Entrenament

Executar el quadern `notebooks/Entrenament.ipynb`.

Les dades s'importen mitjançant Seaborn i es preparen amb StandardScaler i DictVectorizer.

## Execució del servidor

```bash
python penguin_predict_app.py
```

## Serveis disponibles

- POST `/predict/logistic`
- POST `/predict/svm`
- POST `/predict/tree`
- POST `/predict/knn`

Per provar els serveis, executar el quadern `notebooks/client.ipynb` amb el servidor en funcionament.

## Resultats

Els quatre models han obtingut un 100% d'encerts sobre el conjunt de prova.

## Autor

Jaime Cifre Lliterass