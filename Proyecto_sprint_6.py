# --------------- Importaciones

import pandas as pd

# --------------- Fin de las Importaciones

# parte 1: se inicia agregando el archivo, data frame y unas impresiones distintas de los datos para poder tener una previsualizacion del dataframe y como esta acomodado y organizado, caracteristicas, etc.

df_games = pd.read_csv(r"C:\\Users\\sasor\\Desktop\\Tripleten\\Sprint 6\\games.csv")
df_games
df_games.head()
df_games.info()
df_games.describe()
