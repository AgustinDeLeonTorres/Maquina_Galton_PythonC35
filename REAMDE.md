📋 Descripción del Proyecto
Este proyecto simula el funcionamiento de una Máquina de Galton usando Python. La máquina demuestra cómo una distribución binomial se aproxima a una distribución normal cuando el número de eventos es suficientemente grande.

🧠 Lógica de Solución
Análisis del Problema
La Máquina de Galton consiste en:

Canicas que caen desde arriba

Niveles de obstáculos donde en cada obstáculo la canica puede ir a izquierda o derecha

Contenedores en la parte inferior que reciben las canicas

Estrategia de Implementación
1. Modelado del Movimiento

Cada canica pasa por 12 niveles. En cada nivel, la decisión es binaria:

Izquierda: -0.5 unidades

Derecha: +0.5 unidades

¿Por qué 0.5 y no 1?

Usar 0.5 permite que después de 12 niveles, la posición final esté entre -6 y +6

Al sumar 6 (num_niveles/2), las posiciones van de 0 a 12 → perfecto para 13 contenedores

2. Simulación por Canica

for canica in range(3000):
    posicion = 0
    for nivel in range(12):
        movimiento = random.choice([-0.5, 0.5])
        posicion += movimiento
3. Mapeo a Contenedores

Después de los 12 niveles:

Posición teórica: -6 a +6

Ajustamos sumando 6: 0 a 12

Redondeamos a entero para asignar a contenedores 0-12

4. Visualización

Usamos matplotlib.pyplot.hist() para crear el histograma que muestra la distribución final.

🏗️ Estructura del Código
Funciones Principales
simular_maquina_galton()
Entrada: número de canicas y niveles

Proceso: Simula el recorrido de cada canica

Salida: Lista de posiciones finales

graficar_histograma()
Entrada: Posiciones finales y número de niveles

Proceso: Genera y personaliza el histograma

Salida: Gráfico mostrado en pantalla

📊 Resultado Esperado

El histograma mostrará una distribución normal aproximada:

Pico central: Contenedores del medio tendrán más canicas

Extremos menos poblados: Es menos probable que todas las decisiones sean iguales

🚀 Cómo Ejecutar

python AGUSTIN_DELEON_proyectoM3.py

📈 Reflexiones del Bootcamp

Aprendizajes Clave
Pensamiento algorítmico: Descomponer un problema físico en pasos computables

Simulación: Usar números aleatorios para modelar fenómenos reales

Visualización de datos: Transformar datos numéricos en insights visuales

Retos Superados

Entender cómo modelar un proceso físico con programación

Aprender a usar matplotlib para gráficos científicos

Dominar el uso de funciones para organizar código

Aplicaciones Futuras
Este proyecto sienta bases para:

Simulaciones más complejas (física, economía)

Análisis estadístico de datos

Machine learning (distribuciones de probabilidad)

🔧 Tecnologías Utilizadas

Python 3.x

Matplotlib

Random module

📁 Estructura del Proyecto

Maquina_Galton_PythonC35/
│
├── AGUSTIN_DELEON_proyectoM3.py
├── README.md
└── requirements.txt

👨‍💻 Autor
Agustín De León Torres
Estudiante de Fundamentos de Python

Proyecto desarrollado como parte del bootcamp de Fundamentos de Python