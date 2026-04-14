# ---------- Importaciones

import pandas as pd

# ---------- Fin de las importaciones

# ---------- Ejercicio 1

df = pd.read_csv('/datasets/music_log_processed.csv')

pop_tracks = df[df['genre'] == 'pop']
pop_tracks = pop_tracks[pop_tracks['total_play'] > 30]

max_dur = pop_tracks['total_play'].max()
 
print(max_dur)

# ---------- Ejercicio 2

df = pd.read_csv('/datasets/music_log_processed.csv')

pop_tracks = df[df['genre'] == 'pop']
pop_tracks = pop_tracks[pop_tracks['total_play'] > 30]

pop_mean = pop_tracks['total_play'].mean()
pop_median = pop_tracks['total_play'].median()
 
print(pop_mean)
print(pop_median)
