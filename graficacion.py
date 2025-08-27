# %%
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.cm as cm
import os
import pandas as pd


# %%
def unir_csvs_en_dataframe(path='.'):
    """
    Lee todos los archivos CSV en el directorio especificado, añade una columna con el nombre del archivo y los concatena en un solo DataFrame.   
    Parámetros:
    - path: Ruta del directorio con archivos CSV. Por defecto es el directorio actual. En caso de ser una carpeta relativa, se convierte a absoluta.
    Retorna:
    - df_final: DataFrame combinado con datos de todos los CSV y una columna 'Fuente' indicando el archivo de origen.
    """
    if path != '.':
        path = os.path.join(os.getcwd(), path)
    else:
        path = os.getcwd()
    print("Leyendo archivos CSV en:", path)
    os.chdir(path)
    archivos_csv = [f for f in os.listdir() if f.endswith('.csv')]
    dataframes = []
    print("Archivos CSV encontrados:", archivos_csv)

    for archivo in archivos_csv:
        df = pd.read_csv(archivo)
        df['Fuente'] = archivo  # Añade columna con el nombre del archivo
        dataframes.append(df)

    df_final = pd.concat(dataframes, ignore_index=True)
    return df_final


def graficar_errores_por_fuente(df, xlim=None, ylim=None):
    """
    Grafica el error agrupado por fuente con opción de limitar ejes.

    Parámetros:
    - df: DataFrame con columnas 'Epoca', 'Error', y 'Fuente'.
    - xlim: tupla (xmin, xmax) para el eje X (opcional).
    - ylim: tupla (ymin, ymax) para el eje Y (opcional).
    """
    fuentes = sorted(df['Fuente'].unique())  # ordenar para consistencia
    num_fuentes = len(fuentes)
    
    # Usamos un colormap con suficientes colores distintos
    colormap = cm.get_cmap('tab10') if num_fuentes <= 10 else cm.get_cmap('tab20')
    
    # Generar colores equiespaciados
    colores = [colormap(i / num_fuentes) for i in range(num_fuentes)]

    for i,fuente in enumerate(fuentes):
        df_fuente = df[df['Fuente'] == fuente]
        plt.plot(df_fuente['Epoca'], df_fuente['Error'], label=fuente)

    plt.xlabel("Época")
    plt.ylabel("Error")
    plt.title("Evolución del Error por Fuente")
    plt.legend()
    plt.grid(True)

    if xlim:
        plt.xlim(xlim)
    if ylim:
        plt.ylim(ylim)

    plt.tight_layout()
    plt.show()


# %%
path_initial = "A:\\UAEMex\\Diplomado\\Clases\\M4\\Proyecto\\m5\\."

os.chdir(path_initial)

df_combinado = unir_csvs_en_dataframe("t_seccion")
print(df_combinado.head())

graficar_errores_por_fuente(df_combinado) #Visualizar la gráfica completa
graficar_errores_por_fuente(df_combinado, xlim=(0, 4000)) #Zoom en eje X


# %% [markdown]
# # Eliminar todos los archivos csv

# %%
for archivo in os.listdir():
    if archivo.endswith('.csv'):
        print(f'Eliminando archivo: {archivo}')
        os.remove(archivo)


# %% [markdown]
# # Mover todos los archivos csv a la carpeta seccion

# %%
name_carpet = 't_seccion'
for archivo in os.listdir():
    if not os.path.exists(name_carpet):
        os.makedirs(name_carpet)
    if archivo.endswith('.csv'):
        print(f'Moviendo archivo: {archivo} a la carpeta {name_carpet}')
        os.rename(archivo, os.path.join(os.getcwd(), name_carpet, archivo))


