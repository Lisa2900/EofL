"""
Echoes of Light - Juego de plataforma arcade 2D
Archivo principal del juego
"""

import pygame
import sys
from src.game import Game

def main():
    """Función principal del juego"""
    pygame.init()
    
    # Crear instancia del juego
    game = Game()
    
    # Ejecutar el juego
    game.run()
    
    # Limpiar y salir
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
