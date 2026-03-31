# --------------- Importaciones

import pandas as pd
from matplotlib import pyplot as plt
import seaborn as sns
from scipy import stats

# --------------- Fin de las Importaciones

# parte 1: se inicia agregando el archivo, data frame y unas impresiones distintas de los datos para poder tener una previsualizacion del dataframe y como esta acomodado y organizado, caracteristicas, etc.

df_games = pd.read_csv(r"C:\\Users\\sasor\\Desktop\\Tripleten\\Sprint 6\\games.csv")
df_games
df_games.head()
df_games.info()
df_games.describe()

df_games.isna().sum()

# parte 2: preparacion de los datos

df_games.columns = df_games.columns.str.lower() #nombres en minusculas
df_games["user_score"] = pd.to_numeric(df_games["user_score"], errors="coerce") #conversion de object a float
df_games["year_of_release"] = df_games["year_of_release"].astype("Int64") #conversion de float64 a integer

df_games["rating"] = df_games["rating"].fillna("tdb")

#se crea una columna nueva al dataframe para ver la suma de todas las regiones
df_games["global_sales"] = df_games[["na_sales","eu_sales","jp_sales","other_sales"]].sum(axis=1)

df_games["global_sales"] = pd.to_numeric(df_games["global_sales"], errors="coerce")

df_games.info()

# Paso 3. Analiza los datos

#Mira cuántos juegos fueron lanzados en diferentes años. ¿Son significativos los datos de cada período?
df_games["year_of_release"].value_counts().sort_index().plot(kind="bar", figsize=(12,6))
plt.title("num de juegos lanzados por año")
plt.show()
# R = sí lo son, se puede ver perfectamente una curva en el aumento de las ventas y en la caida o perdida en un determinado periodo de tiempo, lo cual nos ayuda para varias cosas: podemos hacer analisis basandonos en esto y el contexto general que tenemos; podemos tener una base solida para empezar el recorrido del analisis, etc.


# Observa cómo varían las ventas de una plataforma a otra. Elige las plataformas con las mayores ventas totales y construye una distribución basada en los datos de cada año. Busca las plataformas que solían ser populares pero que ahora no tienen ventas. ¿Cuánto tardan generalmente las nuevas plataformas en aparecer y las antiguas en desaparecer? R = suelen tardar entre 2 a 3 años en alcanzar su peak desde su lanzamiento y, despues de eso, tardan entre 6 a 10 años en sacar la proxima generacion.

plt.figure(figsize=(12,6))
platform_sales = df_games.groupby("platform")["global_sales"].sum().sort_values(ascending=False)
platform_sales.plot(kind="bar")
plt.title("ventas globales por plataforma")
plt.show()
# R las mas significativas son PS2, X360 y PS3

#se hace la agrupacion necesaria. primero ocupamos las ventas por año, luego sacamos las 5 mas grandes del listado y de ahi hacemos los graficos para tener una forma visual de ver la evolucion en ventas
platform_year_sales = df_games.groupby(["platform","year_of_release"])["global_sales"].sum().reset_index()
top_platforms = df_games.groupby("platform")["global_sales"].sum().nlargest(5).index
top_data = platform_year_sales[platform_year_sales["platform"].isin(top_platforms)]

#grafico de líneas para las plataformas top5
plt.figure(figsize=(12,6))
sns.lineplot(data=top_data, x="year_of_release", y="global_sales", hue="platform")
plt.title("evolucion de ventas globales por plataforma del top5")
plt.show()

#identificar plataformas que dejaron de vender (último año con ventas)
last_sales = platform_year_sales.groupby("platform")["year_of_release"].max().sort_values()
print("ultimo año con ventas por plataforma:\n", last_sales)

#identificar plataformas nuevas (primer año con ventas)
first_sales = platform_year_sales.groupby("platform")["year_of_release"].min().sort_values()
print("1er año con ventas por plataforma:\n", first_sales)

#calcular duracion promedio del ciclo de vida de las plataformas
lifespan = last_sales - first_sales
lifespan_mean = lifespan.mean()
print(f"duracion promedio del ciclo de vida en años:, {lifespan_mean: .2f} años")


#grafico de boxplot de ventas por plataforma
plt.figure(figsize=(12,6))
sns.boxplot(x="platform", y="global_sales", data=df_games)
plt.xticks(rotation=90)
plt.title("distribucion de ventas globales por plataforma")
plt.show()

# # Correlación reseñas vs ventas (ejemplo PS4)
# plt.figure(figsize=(12,6))
# ps4 = df_games[df_games["platform"]=="PS4"]
# sns.scatterplot(x="user_score", y="global_sales", data=ps4)
# plt.title("Relación entre reseñas de usuarios y ventas en PS4")
# plt.show()
# print(ps4[["user_score","global_sales"]].corr())

# Determina para qué período debes tomar datos. Para hacerlo mira tus respuestas a las preguntas anteriores. Los datos deberían permitirte construir un modelo para 2017.

# Trabaja solo con los datos que consideras relevantes. Ignora los datos de años anteriores.

#filtrar datos entre 2013 (se escogio este año ya qyue fue el de salida del xboxone y del ps4 que es la ultima generacion del data set) y 2016
df_period = df_games[(df_games["year_of_release"] >= 2013) & (df_games["year_of_release"] <= 2016)]

#ver cuantos registros quedaron
print("num de juegos en el período 2013 – 2016:", len(df_period))

#ver las plataformas mas relevantes en este rango
platform_sales_period = df_period.groupby("platform")["global_sales"].sum().sort_values(ascending=False)
print("ventas totales por plataforma (2013 – 2016):\n", platform_sales_period)

#filtrar datos entre 2013 y 2016 y crear copia segura
df_period = df_games[(df_games["year_of_release"] >= 2013) & (df_games["year_of_release"] <= 2016)].copy()

#asegurar que las columnas sean numnericas
df_period["year_of_release"] = pd.to_numeric(df_period["year_of_release"], errors="coerce")
df_period["global_sales"] = pd.to_numeric(df_period["global_sales"], errors="coerce")

#seleccion de plataformas top5 en el periodo
platform_sales_period = df_period.groupby("platform")["global_sales"].sum().sort_values(ascending=False)
top_platforms_period = platform_sales_period.nlargest(5).index
top_data_period = df_period[df_period["platform"].isin(top_platforms_period)]

#grafuicamos la top data period
plt.figure(figsize=(12,6))
sns.lineplot(data=top_data_period, x="year_of_release", y="global_sales", hue="platform", ci=None)
plt.title("evolucion de ventas globales por plataforma (2013–2016)")
plt.show()

# ¿Qué plataformas son líderes en ventas? ¿Cuáles crecen y cuáles se reducen? Elige varias plataformas potencialmente rentables.

# R = las plataformas que son lideres en ventas en este periodo de tiempo son: Ps4, ps3, xONE, 3ds y x360. En este caso desde el 2013, que fue el lanzamiento de la nueva generacion, todas tuvieron un declive en ventas y la unica que logro subir o recuperarse un poco fue la 3ds. Recuerdo que en este periodo de tiempo las personas criticaban el catalogo tan pobre de la nueva generacion ya que era casi el mismo que el de la generacion pasada, por lo cual podria haber afectado eso para ps4 y xONE.


# Crea un diagrama de caja para las ventas globales de todos los juegos, desglosados por plataforma. ¿Son significativas las diferencias en las ventas? ¿Qué sucede con las ventas promedio en varias plataformas? Describe tus hallazgos.

# Diagrama de caja de ventas globales por plataforma
plt.figure(figsize=(14,6))
sns.boxplot(x="platform", y="global_sales", data=df_games)
plt.xticks(rotation=90)
plt.title("distribucion de ventas globales por plataforma")
plt.show()

# Calcular promedio de ventas por plataforma
avg_sales = df_games.groupby("platform")["global_sales"].mean().sort_values(ascending=False)
print(avg_sales)

# R = Las ventas globales se pueden visualizar que tienen un patron comun, y es que dentro de su periodo de vida, los ingresos se concentran entre 0 y 20 en su gran mayoria. ahora, visualmente, apreciamos que la mayoria presentan una media muy parecida, que realmente la media solo tiene 3 plataformas que se salen de lo comun (gb, nes y wii). Es una forma distinta de visualizar la info porque anteriormente analizamos las ventas totales, pero como aqui vemos mas la distribucion, quizas veamos cosas distintas o presentadas de formas distintas... PS2 tiene ventas acumuladas enormes, pero la gran mayoria de sus juegos vendieron poco; su exito se debe a la cantidad de juegos y algunos blockbusters y demas tiendas que vendian estos articulos, no a que todos sus juegos fueran grandes exitos


# Mira cómo las reseñas de usuarios y profesionales afectan las ventas de una plataforma popular (tu elección). Crea un gráfico de dispersión y calcula la correlación entre las reseñas y las ventas. Saca conclusiones. (Mi eleccion es ps4)

#filtrar datos de una plataforma popular (ejemplo: PS4)
ps4 = df_games[df_games["platform"] == "PS4"]

#grafico de dispersion: reseñas de usuarios vs ventas
plt.figure(figsize=(12,6))
sns.scatterplot(x="user_score", y="global_sales", data=ps4)
plt.title("relacion reseñas de usuarios y ventas en ps4")
plt.show()

#grafico de dispersion: reseñas de criticos vs ventas
plt.figure(figsize=(12,6))
sns.scatterplot(x="critic_score", y="global_sales", data=ps4)
plt.title("relacion entre reseñas de criticos y ventas en ps4")
plt.show()

#calcular correlaciones
corr_user = ps4[["user_score","global_sales"]].corr()
corr_critic = ps4[["critic_score","global_sales"]].corr()

print("Correlacion reseñas de usuarios vs ventas:\n", corr_user)
print("Correlacion entre reseñas de criticos vs ventas:\n", corr_critic)


# Teniendo en cuenta tus conclusiones compara las ventas de los mismos juegos en otras plataformas.

#elegir un juego popular "Call of Duty: Black Ops"
game_name = "Call of Duty: Black Ops"

#filtrar datos de ese juego en todas las plataformas
game_data = df_games[df_games["name"] == game_name]

#mostrar ventas por plataforma
print("ventas por plataforma: ", game_name)
print(game_data[["platform","global_sales","user_score","critic_score"]])

#grafico de barras comparando ventas por plataforma
plt.figure(figsize=(10,6))
sns.barplot(x="platform", y="global_sales", data=game_data)
plt.title(f"ventas globales de '{game_name}' por plataforma")
plt.show()

# Echa un vistazo a la distribución general de los juegos por género. ¿Qué se puede decir de los géneros más rentables? ¿Puedes generalizar acerca de los géneros con ventas altas y bajas?

#ventas totales por genero
genre_sales = df_games.groupby("genre")["global_sales"].sum().sort_values(ascending=False)
print("ventas globales por genero:\n", genre_sales)

#grafico de barras de ventas globales por genero
plt.figure(figsize=(12,6))
sns.barplot(x=genre_sales.index, y=genre_sales.values)
plt.xticks(rotation=45)
plt.title("ventas globales por genero")
plt.ylabel("ventas (millones)")
plt.show()

#ventas promedio por genero
avg_genre_sales = df_games.groupby("genre")["global_sales"].mean().sort_values(ascending=False)
print("ventas promedio por genero:\n", avg_genre_sales)

# parte 4: Crea un perfil de usuario para cada región

#top5 plataformas por region
for region in ["na_sales","eu_sales","jp_sales"]:
    top_platforms = df_games.groupby("platform")[region].sum().nlargest(5)
    print(f"top5 plataformas en {region.upper()}:\n", top_platforms, "\n")

    plt.figure(figsize=(10,6))
    sns.barplot(x=top_platforms.index, y=top_platforms.values)
    plt.title(f"top5 plataformas en {region.upper()}")
    plt.ylabel("entas en milloines")
    plt.show()

#top5 generos por region
for region in ["na_sales","eu_sales","jp_sales"]:
    top_genres = df_games.groupby("genre")[region].sum().nlargest(5)
    print(f"top5 generos en {region.upper()}:\n", top_genres, "\n")

    plt.figure(figsize=(10,6))
    sns.barplot(x=top_genres.index, y=top_genres.values)
    plt.title(f"Top 5 géneros en {region.upper()}")
    plt.ylabel("Ventas (millones)")
    plt.show()

#impacto de ESRB por region
for region in ["na_sales","eu_sales","jp_sales"]:
    esrb_sales = df_games.groupby("rating")[region].sum().sort_values(ascending=False)
    print(f"ventas por clasificacion ESRB en {region.upper()}:\n", esrb_sales, "\n")

    plt.figure(figsize=(10,6))
    sns.barplot(x=esrb_sales.index, y=esrb_sales.values)
    plt.title(f"ventas por ESRB en {region.upper()}")
    plt.ylabel("ventas en milloines")
    plt.show()
    
#parte 5 : Paso 5. Prueba las siguientes hipótesis:

# — Las calificaciones promedio de los usuarios para las plataformas Xbox One y PC son las mismas.
# — Las calificaciones promedio de los usuarios para los géneros de Acción y Deportes son diferentes.
# Establece tu mismo el valor de umbral alfa.
# Explica:
# — Cómo formulaste las hipótesis nula y alternativa.
# — Qué criterio utilizaste para probar las hipótesis y por qué.

# hipotesis nula (h0) y alternativa (h1) XboxONE vs PC (reseñas de usuarios)
# H0: promedio de las calificaciones de usuarios en xone es igual a la media en PC.
# H1: promedio de las calificaciones de usuarios en xone es diferente a la media en PC.
# accion vs deportes (reseñas de usuarios)

# H0: promedio de las calificaciones de usuarios en juegos de accion es igual a la media en juegos de deportes
# H1: promedio de las calificaciones de usuarios en juegos de accion es diferente a la media en juegos de deportes

#se filtrar datos validos (sin NaN)
xbox_scores = df_games[(df_games["platform"]=="XOne") & (df_games["user_score"].notna())]["user_score"]
pc_scores   = df_games[(df_games["platform"]=="PC") & (df_games["user_score"].notna())]["user_score"]

action_scores = df_games[(df_games["genre"]=="Action") & (df_games["user_score"].notna())]["user_score"]
sports_scores = df_games[(df_games["genre"]=="Sports") & (df_games["user_score"].notna())]["user_score"]

#h1: xbox one vs pcgamer
t_stat1, p_val1 = stats.ttest_ind(xbox_scores, pc_scores, equal_var=False)
print("xbox one vs pc -> t-stat:", t_stat1, "p-value:", p_val1)

#h2: accion vs deportes
t_stat2, p_val2 = stats.ttest_ind(action_scores, sports_scores, equal_var=False)
print("accion vs deportes -> t-stat:", t_stat2, "p-value:", p_val2)

# Nivel de significancia
alpha = 0.05
print("\nConclusiones:")
print("Hipótesis 1 (Xbox vs PC):", "Rechazo H0" if p_val1 < alpha else "No rechazo H0")
print("Hipótesis 2 (Acción vs Deportes):", "Rechazo H0" if p_val2 < alpha else "No rechazo H0")

# . Criterio de prueba
# - Se utilizó una prueba t de Student para muestras independientes (stats.ttest_ind).
# - Se especificó equal_var=False (versión de Welch), porque no podemos asumir que las varianzas de las dos poblaciones sean iguales.
# - Este test compara las medias de dos grupos y calcula un estadístico t y un p-value.

# 3. Nivel de significancia (α)
# - Se fijó α = 0.05 como umbral.
# - Esto significa que aceptamos un 5% de probabilidad de cometer un error tipo I (rechazar H0 cuando en realidad es cierta).