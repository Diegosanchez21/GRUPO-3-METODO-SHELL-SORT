import matplotlib.pyplot as plt
import numpy as np

def metodo_shell_sort(arreglo):
    """
    Ordena un arreglo usando el algoritmo de Shell Sort
    Retorna una lista de pasos para visualización
    """
    numeros = arreglo.copy()
    n = len(numeros)
    pasos = []
    
    pasos.append((numeros.copy(), -1, -1, "Estado inicial"))
    
    # Calcular el gap inicial (secuencia de Knuth)
    gap = 1
    while gap < n // 3:
        gap = 3 * gap + 1
    
    # Aplicar shell sort con diferentes gaps
    while gap > 0:
        pasos.append((numeros.copy(), -1, -1, f"Gap actual: {gap}"))
        
        # Aplicar insertion sort con el gap actual
        for i in range(gap, n):
            temp = numeros[i]
            j = i
            
            # Mover elementos que están separados por 'gap' posiciones
            while j >= gap and numeros[j - gap] > temp:
                # Guardar el paso antes del intercambio
                pasos.append((numeros.copy(), j, j - gap, 
                           f"Comparando: {numeros[j - gap]} > {temp} (gap={gap})"))
                
                numeros[j] = numeros[j - gap]
                j -= gap
            
            # Si hubo cambios, guardar el paso final
            if j != i:
                numeros[j] = temp
                pasos.append((numeros.copy(), j, i, 
                           f"Insertado {temp} en posición {j}"))
        
        # Reducir el gap
        gap = gap // 3
    
    # Guardamos el estado final
    pasos.append((numeros.copy(), -1, -1, "¡Ordenamiento completado!"))
    
    return pasos

class VisualizadorShellSort:
    def __init__(self, arreglo_original):
        self.pasos = metodo_shell_sort(arreglo_original)
        self.paso_actual = 0
        self.total_pasos = len(self.pasos)
        
        # Configurar la ventana más compacta
        self.fig, self.ax = plt.subplots(figsize=(12, 7))
        self.fig.suptitle('Método Shell Sort - Navegación con Flechas', fontsize=14, fontweight='bold')
        
        # Conectar eventos de teclado
        self.fig.canvas.mpl_connect('key_press_event', self.navegar)
        
        # Colores
        self.color_normal = 'lightblue'
        self.color_comparacion = 'orange'
        self.color_intercambio = 'red'
        self.color_ordenado = 'lightgreen'
        self.color_gap = 'purple'
        
        self.mostrar_paso()
        
        # Instrucciones
        print("🎮 Controles:")
        print("← Flecha izquierda: Paso anterior")
        print("→ Flecha derecha: Paso siguiente")
        print("Espacio: Siguiente paso")
        print("R: Reiniciar")
        print("Q: Salir\n")
    
    def mostrar_paso(self):
        """Muestra el paso actual"""
        self.ax.clear()
        
        arreglo_actual, pos1, pos2, descripcion = self.pasos[self.paso_actual]
        
        # Crear las barras
        posiciones = range(len(arreglo_actual))
        colores = []
        
        for i in range(len(arreglo_actual)):
            if i == pos1 or i == pos2:
                if "Comparando" in descripcion:
                    colores.append(self.color_comparacion)  # Elementos comparados
                elif "Insertado" in descripcion:
                    colores.append(self.color_intercambio)  # Elementos intercambiados
                else:
                    colores.append(self.color_gap)  # Elementos con gap
            elif self.paso_actual == self.total_pasos - 1:
                colores.append(self.color_ordenado)  # Todo ordenado
            elif "Gap actual" in descripcion:
                colores.append(self.color_gap)  # Elementos con gap
            else:
                colores.append(self.color_normal)  # Normal
        
        barras = self.ax.bar(posiciones, arreglo_actual, color=colores, alpha=0.8, edgecolor='black')
        
        # Añadir valores encima de las barras
        for i, valor in enumerate(arreglo_actual):
            self.ax.text(i, valor + 0.5, str(valor), ha='center', va='bottom', 
                        fontweight='bold', fontsize=12)
        
        # Configurar el gráfico
        self.ax.set_title(f'Paso {self.paso_actual + 1} de {self.total_pasos}: {descripcion}', 
                         fontsize=12, pad=20)
        self.ax.set_xlabel('Posición en el arreglo', fontsize=11)
        self.ax.set_ylabel('Valor', fontsize=11)
        self.ax.set_ylim(0, max(max(paso[0]) for paso in self.pasos) + 3)
        self.ax.grid(True, alpha=0.3)
        
        # Mostrar progreso
        progreso = (self.paso_actual / (self.total_pasos - 1)) * 100
        self.ax.text(0.02, 0.98, f'Progreso: {progreso:.1f}%', 
                    transform=self.ax.transAxes, fontsize=10, 
                    verticalalignment='top', bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))
        
        # Destacar elementos comparados/intercambiados con flechas
        if pos1 != -1 and pos2 != -1:
            if "Comparando" in descripcion:
                # Flecha entre elementos comparados
                self.ax.annotate('', xy=(pos2, arreglo_actual[pos2] + 2), xytext=(pos1, arreglo_actual[pos1] + 2),
                               arrowprops=dict(arrowstyle='<->', color='orange', lw=2))
            elif "Insertado" in descripcion:
                # Flecha para inserción
                self.ax.annotate('', xy=(pos1, arreglo_actual[pos1] + 2), xytext=(pos2, arreglo_actual[pos2] + 2),
                               arrowprops=dict(arrowstyle='->', color='red', lw=2))
        
        plt.tight_layout()
        self.fig.canvas.draw()
    
    def navegar(self, event):
        """Maneja la navegación con teclado"""
        if event.key == 'right' or event.key == ' ':  # Siguiente paso
            if self.paso_actual < self.total_pasos - 1:
                self.paso_actual += 1
                self.mostrar_paso()
                print(f"Paso {self.paso_actual + 1}: {self.pasos[self.paso_actual][3]}")
        
        elif event.key == 'left':  # Paso anterior
            if self.paso_actual > 0:
                self.paso_actual -= 1
                self.mostrar_paso()
                print(f"Paso {self.paso_actual + 1}: {self.pasos[self.paso_actual][3]}")
        
        elif event.key == 'r':  # Reiniciar
            self.paso_actual = 0
            self.mostrar_paso()
            print("Reiniciado al inicio")
        
        elif event.key == 'q':  # Salir
            plt.close()
            print("¡Hasta luego!")

def probar_metodo_shell_sort():
    """
    Función para probar el método shell sort interactivo
    """
    print("🐚 Método Shell Sort Interactivo\n")
    
    # Puedes cambiar estos números por los que quieras
    numeros_desordenados = [10, 3, 6, 9, 1, 4, 2, 5, 7, 8]
    
    print(f"📋 Arreglo a ordenar: {numeros_desordenados}\n")
    
    # Crear visualizador interactivo
    visualizador = VisualizadorShellSort(numeros_desordenados)
    
    plt.show()

def probar_con_numeros_aleatorios():
    """
    Función para probar con números aleatorios
    """
    print("🎲 Generando números aleatorios...\n")
    
    # Generar números aleatorios
    cantidad = 8
    numeros_aleatorios = np.random.randint(10, 100, cantidad).tolist()
    
    print(f"📋 Arreglo aleatorio: {numeros_aleatorios}\n")
    
    # Crear visualizador interactivo
    visualizador = VisualizadorShellSort(numeros_aleatorios)
    
    plt.show()

def explicar_shell_sort():
    """
    Función para explicar cómo funciona el Shell Sort
    """
    print("📚 Explicación del Shell Sort:\n")
    print("1. El Shell Sort es una mejora del Insertion Sort")
    print("2. Funciona comparando elementos separados por un 'gap' (hueco)")
    print("3. El gap se reduce gradualmente hasta llegar a 1")
    print("4. Cuando gap = 1, se convierte en Insertion Sort normal")
    print("5. La secuencia de gaps más común es: n/2, n/4, n/8, ..., 1")
    print("6. En esta implementación usamos la secuencia de Knuth: 1, 4, 13, 40, ...\n")
    print("🎯 Ventajas:")
    print("   - Mejor rendimiento que Insertion Sort para arreglos grandes")
    print("   - Algoritmo in-place (no requiere memoria adicional)")
    print("   - Estable (mantiene el orden relativo de elementos iguales)\n")
    print("⏱️  Complejidad:")
    print("   - Mejor caso: O(n log n)")
    print("   - Caso promedio: O(n^1.25)")
    print("   - Peor caso: O(n^2)\n")

# Ejecutar la prueba
if __name__ == "__main__":
    # Mostrar explicación
    explicar_shell_sort()
    
    # Descomenta la que quieras usar:
    probar_metodo_shell_sort()           # Con números predefinidos
    # probar_con_numeros_aleatorios()  # Con números aleatorios 