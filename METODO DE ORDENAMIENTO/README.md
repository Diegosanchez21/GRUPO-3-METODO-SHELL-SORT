# Shell Sort con Visualización Interactiva

## DATOS DEL EQUIPO

-**INTEGRANTES:** 
<ol> 
<li>CRISTOFER ARELLANO REYES</li>
 <li>DIEGO ENRIQUE SANCHEZ VAZQUEZ</li>
 <li>RUBEN JIMENEZ QUINTO</li>
 <li>MIGUEL ISAAC SANCHEZ LUIS</li>
 <li>JAIRO HERNANDEZ TORRES</li>
 <li>MITZY GUADALUPE OJEDA GARCIA</li>
 </ol>


-**MATERIA:** ESTRUCTURA DE DATOS

-**PROFESOR:** MOLINA GOMEZ KEVIN DAVID

-**SEMESTRE:** VERANO 2025



Este proyecto implementa el algoritmo de ordenamiento Shell Sort con una interfaz gráfica interactiva que permite controlar la visualización paso a paso usando matplotlib con controles integrados.

## Características

- **Interfaz gráfica completa**: Ventana única con todos los controles integrados en matplotlib
- **Controles interactivos**: Botones para navegar entre pasos, reproducir automáticamente y ajustar velocidad
- **Visualización en tiempo real**: Gráfico de barras que se actualiza dinámicamente
- **Información detallada**: Panel lateral con información completa de cada paso
- **Leyenda de colores**: Explicación visual de los colores utilizados
- **Código de colores**: Diferentes colores para identificar elementos en comparación, inserción y cambios de gap

## Instalación

1. Asegúrate de tener Python 3.7+ instalado
2. Instala las dependencias:

```bash
pip install -r requirements.txt
```

## Uso

### Ejecución básica

```bash
python shell_sort.py
```

### Controles de la interfaz

#### Panel de Control (Inferior)
- **Datos Aleatorios**: Crea una nueva lista de 15 números aleatorios
- **Datos Ejemplo**: Carga datos predefinidos para demostración
- **Ejecutar Shell Sort**: Inicia el algoritmo y prepara la visualización

#### Controles de Navegación
- **⏮️ Inicio**: Va al primer paso del algoritmo
- **⏪ Anterior**: Va al paso anterior
- **▶️ Reproducir**: Inicia/pausa la reproducción automática
- **Velocidad**: Deslizador para ajustar la velocidad de reproducción (0.1x a 3.0x)

#### Panel de Información (Derecha)
Muestra información detallada del paso actual:
- Tipo de paso (gap_change, comparison, insertion)
- Gap actual
- Variables especiales (gap, i, j, temp)
- Estado del array

#### Leyenda de Colores (Gráfico)
- 🟠 Naranja: Cambio de gap
- 🔴 Rojo: Elemento actual
- 🟡 Amarillo: Elemento con el que se compara
- 🟢 Verde: Elemento insertado

## Explicación del Algoritmo

### Shell Sort

El Shell Sort es una mejora del algoritmo de inserción que permite intercambios de elementos que están separados por un intervalo (gap). El algoritmo funciona de la siguiente manera:

1. **Secuencia de gaps**: Comienza con un gap grande y lo reduce gradualmente hasta llegar a 1
2. **Ordenamiento por inserción**: Para cada gap, aplica ordenamiento por inserción a subarrays separados por el gap
3. **Convergencia**: Cuando el gap llega a 1, el algoritmo se convierte en inserción sort normal

### Variables Especiales

- **gap**: El intervalo entre elementos que se comparan
- **i**: Posición actual en el array
- **j**: Posición donde se insertará el elemento
- **temp**: Valor temporal que se está moviendo

### Visualización

El programa muestra:

- **Barras de colores**: Representan los valores del array
- **Colores específicos**:
  - 🟠 Naranja: Cambio de gap
  - 🔴 Rojo: Elemento actual
  - 🟡 Amarillo: Elemento con el que se compara
  - 🟢 Verde: Elemento insertado
- **Información detallada**: Variables especiales y descripción de cada paso

## Estructura del Código

```
shell_sort.py
├── ShellSortVisualizer (clase principal)
│   ├── __init__() - Inicialización del visualizador
│   ├── setup_figure() - Configuración de la figura matplotlib
│   ├── setup_controls() - Configuración de controles integrados
│   ├── shell_sort() - Implementación del algoritmo
│   ├── update_display() - Actualización del gráfico
│   ├── update_step_info() - Actualización de información
│   ├── Controles de navegación (go_to_start, next_step, etc.)
│   ├── Controles de reproducción (toggle_play, play_animation)
│   └── show() - Muestra la interfaz
├── generar_datos_ejemplo() - Datos de prueba
└── main() - Función principal
```

## Funcionalidades de la Interfaz

### Navegación Manual
- Usa los botones "Anterior" y "Siguiente" para navegar paso a paso
- Botón "Inicio" para ir al principio
- Texto de progreso que muestra el paso actual y total

### Reproducción Automática
- Botón "Reproducir" para iniciar/pausar la animación automática
- Control de velocidad para ajustar la velocidad de reproducción
- La animación se detiene automáticamente al llegar al final

### Información Detallada
- Panel lateral con información completa de cada paso
- Variables especiales del algoritmo
- Estado actual del array
- Leyenda de colores integrada en el gráfico

### Controles Integrados
- Todos los controles están integrados en la ventana de matplotlib
- No requiere ventanas adicionales o librerías externas
- Interfaz limpia y unificada

## Requisitos del Sistema

- Python 3.7+
- matplotlib
- numpy

