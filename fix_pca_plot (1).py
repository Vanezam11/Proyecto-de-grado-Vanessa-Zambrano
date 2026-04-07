# Script para solucionar el error del gráfico de PCA
import pandas as pd
import numpy as np
from bokeh.io import output_notebook, show
from bokeh.plotting import figure
import matplotlib.pyplot as plt

# Cargar los datos necesarios (asumiendo que ya tienes los datos procesados)
# Si no tienes los datos, necesitarás ejecutar las celdas anteriores del notebook

def fix_pca_plot():
    """
    Función para solucionar el error del gráfico de PCA
    """
    # Verificar las longitudes de los datos
    print("Diagnóstico de datos:")
    print("Longitud de datos_pca1[0]:", len(datos_pca1[0]))
    print("Longitud de datos_pca1[1]:", len(datos_pca1[1]))
    print("Longitud de Y1['Clase']:", len(Y1['Clase']))
    print("Shape de datos_pca1:", datos_pca1.shape)
    print("Shape de Y1:", Y1.shape)
    
    # Solución: Asegurar que Y1 tenga el mismo número de filas que datos_pca1
    Y1_reset = Y1.reset_index(drop=True)
    
    # Verificar que las longitudes coincidan
    if len(Y1_reset) != len(datos_pca1):
        print("ERROR: Las longitudes no coinciden")
        print("Y1_reset length:", len(Y1_reset))
        print("datos_pca1 length:", len(datos_pca1))
        return
    
    # Crear el mapa de colores
    colormap = {'P': 'red', 'N': 'green'}
    colors = [colormap[x] for x in Y1_reset['Clase']]
    
    # Crear el gráfico de Bokeh
    output_notebook()
    TOOLS = "hover,crosshair,pan,wheel_zoom,zoom_in,zoom_out,box_zoom,undo,redo,reset,tap,save,box_select,poly_select,lasso_select,"
    
    p = figure(title='PCA', plot_width=600, plot_height=400,
               x_axis_label='PCA 1', y_axis_label='PCA 2', 
               toolbar_location="above", tools=TOOLS)
    p.grid.grid_line_alpha = 0.3
    
    p.circle(datos_pca1[0], datos_pca1[1], color=colors, 
             legend_label='PCA', size=10, alpha=0.6)
    
    p.legend.location = "top_right"
    p.grid.visible = True
    p.title.align = "center"
    p.title.text_font_size = "20px"
    
    show(p)
    print("Gráfico de PCA creado exitosamente!")

# Alternativa usando matplotlib si Bokeh sigue dando problemas
def create_matplotlib_pca_plot():
    """
    Crear gráfico de PCA usando matplotlib como alternativa
    """
    colormap = {'P': 'red', 'N': 'green'}
    Y1_reset = Y1.reset_index(drop=True)
    colors = [colormap[x] for x in Y1_reset['Clase']]
    
    plt.figure(figsize=(10, 8))
    plt.scatter(datos_pca1[0], datos_pca1[1], c=colors, alpha=0.6, s=50)
    plt.xlabel('PCA 1', fontsize=14)
    plt.ylabel('PCA 2', fontsize=14)
    plt.title('PCA Analysis', fontsize=16)
    plt.grid(True, alpha=0.3)
    
    # Agregar leyenda
    from matplotlib.patches import Patch
    legend_elements = [Patch(facecolor='red', label='P'),
                      Patch(facecolor='green', label='N')]
    plt.legend(handles=legend_elements, loc='upper right')
    
    plt.tight_layout()
    plt.show()
    print("Gráfico de PCA con matplotlib creado exitosamente!")

if __name__ == "__main__":
    print("Para usar este script:")
    print("1. Ejecuta las celdas anteriores del notebook hasta obtener datos_pca1 y Y1")
    print("2. Luego ejecuta: fix_pca_plot() o create_matplotlib_pca_plot()") 