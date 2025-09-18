"""
Clase principal del juego - maneja estados y lógica general
"""

import pygame
import sys
from src.config import *
from src.states.menu import MenuState
from src.states.playing import PlayingState
from src.states.game_over import GameOverState
from src.states.victory import VictoryState
from src.states.options import OptionsState
from src.states.credits import CreditsState
from src.states.life_lost import LifeLostState
from src.audio_manager import AudioManager

class Game:
    def __init__(self):
        """Inicializar el juego"""
        # Configurar pantalla
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Echoes of Light")
        self.clock = pygame.time.Clock()
        self.running = True
        
        # Gestión de audio (debe inicializarse antes de los estados)
        self.audio_manager = AudioManager()
        
        # Estados del juego
        self.current_state = GAME_STATES['MENU']
        self.states = {
            GAME_STATES['MENU']: MenuState(self),
            GAME_STATES['PLAYING']: PlayingState(self),
            GAME_STATES['GAME_OVER']: GameOverState(self),
            GAME_STATES['VICTORY']: VictoryState(self),
            GAME_STATES['OPTIONS']: OptionsState(self),
            GAME_STATES['CREDITS']: CreditsState(self),
            GAME_STATES['LIFE_LOST']: LifeLostState(self)
        }
        
        # Variables de juego
        self.score = 0
        self.high_score = 0
        self.current_level = 1
        self.total_levels = 7  # 6 niveles + tutorial
        self.lives = PLAYER_LIVES  # Sistema de vidas
        
        # Cargar puntuación máxima
        self.load_high_score()
    
    def run(self):
        """Bucle principal del juego"""
        while self.running:
            dt = self.clock.tick(FPS) / 1000.0  # Delta time en segundos
            
            # Manejar eventos
            self.handle_events()
            
            # Actualizar estado actual
            if self.current_state in self.states:
                self.states[self.current_state].update(dt)
            
            # Renderizar
            self.render()
            
            pygame.display.flip()
    
    def handle_events(self):
        """Manejar eventos globales"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.quit_game()
            
            # Pasar eventos al estado actual
            if self.current_state in self.states:
                self.states[self.current_state].handle_event(event)
    
    def render(self):
        """Renderizar el estado actual"""
        self.screen.fill(COLORS['BLACK'])
        
        if self.current_state in self.states:
            self.states[self.current_state].render(self.screen)
    
    def change_state(self, new_state):
        """Cambiar el estado del juego"""
        if new_state in self.states:
            # Limpiar estado anterior
            if self.current_state in self.states:
                self.states[self.current_state].exit()
            
            # Cambiar al nuevo estado
            self.current_state = new_state
            self.states[self.current_state].enter()
    
    def reset_game(self):
        """Reiniciar el juego"""
        self.score = 0
        self.current_level = 1
        self.lives = PLAYER_LIVES  # Reiniciar vidas
        # Reinicializar estado de juego
        self.states[GAME_STATES['PLAYING']] = PlayingState(self)
    
    def lose_life(self):
        """Perder una vida"""
        self.lives -= 1
        if self.lives <= 0:
            # Sin vidas restantes - Game Over
            self.change_state(GAME_STATES['GAME_OVER'])
            return False
        else:
            # Aún quedan vidas - mostrar pantalla de vida perdida
            self.change_state(GAME_STATES['LIFE_LOST'])
            return True
    
    def restart_current_level(self):
        """Reiniciar el nivel actual"""
        # Reinicializar estado de juego manteniendo vidas y puntuación
        self.states[GAME_STATES['PLAYING']] = PlayingState(self)
        self.change_state(GAME_STATES['PLAYING'])
    
    def add_score(self, points):
        """Agregar puntos al score"""
        self.score += points
        if self.score > self.high_score:
            self.high_score = self.score
            self.save_high_score()
    
    def load_high_score(self):
        """Cargar puntuación máxima"""
        try:
            with open('high_score.txt', 'r') as f:
                self.high_score = int(f.read().strip())
        except (FileNotFoundError, ValueError):
            self.high_score = 0
    
    def save_high_score(self):
        """Guardar puntuación máxima"""
        try:
            with open('high_score.txt', 'w') as f:
                f.write(str(self.high_score))
        except:
            pass  # Si no se puede guardar, continuar sin error
    
    def quit_game(self):
        """Salir del juego"""
        self.save_high_score()
        self.running = False
