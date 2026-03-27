# --------------- Importaciones

import pandas as pd
from matplotlib import pyplot as plt
import seaborn as sns

# --------------- Fin de las Importaciones

# parte 1: se inicia agregando el archivo, data frame y unas impresiones distintas de los datos para poder tener una previsualizacion del dataframe y como esta acomodado y organizado, caracteristicas, etc.

df_games = pd.read_csv(r"C:\\Users\\sasor\\Desktop\\Tripleten\\Sprint 6\\games.csv")
df_games
df_games.head()
df_games.info()
df_games.describe()

# parte 2: preparacion de los datos

df_games.columns = df_games.columns.str.lower() #nombres en minusculas
df_games["user_score"] = pd.to_numeric(df_games["user_score"], errors="coerce") #conversion de object a float
df_games["year_of_release"] = df_games["year_of_release"].astype("Int64") #conversion de float64 a integer

#se crea una columna nueva al dataframe para ver la suma de todas las regiones
df_games["global_sales"] = df_games[["na_sales","eu_sales","jp_sales","other_sales"]].sum(axis=1)
df_games.info()

# Paso 3. Analiza los datos

# Mira cuántos juegos fueron lanzados en diferentes años. ¿Son significativos los datos de cada período?
df_games["year_of_release"].value_counts().sort_index().plot(kind="bar", figsize=(12,6))
plt.title("num de juegos lanzados por año")
plt.show()
# R = sí lo son, se puede ver perfectamente una curva en el aumento de las ventas y en la caida o perdida en un determinado periodo de tiempo, lo cual nos ayuda para varias cosas: podemos hacer analisis basandonos en esto y el contexto general que tenemos; podemos tener una base solida para empezar el recorrido del analisis, etc.
