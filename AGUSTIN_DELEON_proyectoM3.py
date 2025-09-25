import random
import matplotlib.pyplot as plt

def simular_maquina_galton(num_canicas=3000, num_niveles=12):
    """
    Simula el funcionamiento de una máquina de Galton.
    
    Args:
        num_canicas (int): Número de canicas a simular (por defecto 3000)
        num_niveles (int): Número de niveles de obstáculos (por defecto 12)
    
    Returns:
        list: Lista con las posiciones finales de todas las canicas
    """
    posiciones_finales = []
    
    for canica in range(num_canicas):
        posicion = 0.0
        
        for nivel in range(num_niveles):
            movimiento = random.choice([-0.5, 0.5])
            posicion += movimiento
        
        posicion_normalizada = (posicion + num_niveles/2)
        indice_contenedor = int(posicion_normalizada)
        
        indice_contenedor = max(0, min(indice_contenedor, num_niveles))
        posiciones_finales.append(indice_contenedor)
    
    return posiciones_finales

def graficar_histograma(posiciones, num_niveles=12):
    """
    Grafica un histograma con los resultados de la máquina de Galton.
    
    Args:
        posiciones (list): Lista de posiciones finales de las canicas
        num_niveles (int): Número de niveles (determina número de contenedores)
    """
    plt.figure(figsize=(10, 6))
    
    num_contenedores = num_niveles + 1
    
    plt.hist(posiciones, bins=num_contenedores, color='skyblue', 
             edgecolor='black', alpha=0.7, range=(-0.5, num_niveles + 0.5))
    
    plt.title('Distribución de Canicas en la Máquina de Galton', 
              fontsize=14, fontweight='bold')
    plt.xlabel('Contenedor', fontsize=12)
    plt.ylabel('Número de Canicas', fontsize=12)
    
    plt.grid(axis='y', alpha=0.3)
    plt.xlim(-0.5, num_niveles + 0.5)
    plt.tight_layout()
    plt.show()

def main():
    """
    Función principal que ejecuta la simulación completa.
    """
    print("Simulación de la Máquina de Galton")
    print("=" * 40)
    
    NUM_CANICAS = 3000
    NUM_NIVELES = 12
    
    print(f"Simulando {NUM_CANICAS} canicas con {NUM_NIVELES} niveles...")
    
    resultados = simular_maquina_galton(NUM_CANICAS, NUM_NIVELES)
    
    print(f"\nEstadísticas:")
    print(f"Canicas simuladas: {len(resultados)}")
    print(f"Contenedores: {NUM_NIVELES + 1}")
    print(f"Distribución por contenedor:")
    
    for i in range(NUM_NIVELES + 1):
        count = resultados.count(i)
        print(f"Contenedor {i+1}: {count} canicas ({count/len(resultados)*100:.1f}%)")
    
    print("\nGenerando histograma...")
    graficar_histograma(resultados, NUM_NIVELES)
    
    print("¡Simulación completada!")

if __name__ == "__main__":
    main()