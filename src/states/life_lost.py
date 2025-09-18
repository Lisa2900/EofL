"""
Estado de transición para mostrar cuando el jugador pierde una vida
"""

import pygame
import math
from src.states.base_state import GameState
from src.config import *

class LifeLostState(GameState):
    def __init__(self, game):
        super().__init__(game)
        self.timer = 0
        self.duration = 2.0  # 2 segundos de duración
        self.font_large = pygame.font.Font(None, 72)
        self.font_medium = pygame.font.Font(None, 36)
        
    def enter(self):
        """Entrar al estado"""
        self.timer = 0
        
    def exit(self):
        """Salir del estado"""
        pass
        
    def handle_event(self, event):
        """Manejar eventos"""
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                # Acelerar la transición
                self.timer = self.duration
    
    def update(self, dt):
        """Actualizar estado"""
        self.timer += dt
        
        if self.timer >= self.duration:
            # Reiniciar el nivel actual y regresar al juego
            self.game.restart_current_level()
    
    def render(self, screen):
        """Renderizar estado"""
        # Fondo semi-transparente
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(180)
        overlay.fill(COLORS['BLACK'])
        screen.blit(overlay, (0, 0))
        
        # Efecto de pulso
        pulse = 0.8 + 0.2 * abs(math.sin(self.timer * 6))
        
        # Texto principal
        life_lost_text = "¡VIDA PERDIDA!"
        text_surface = self.font_large.render(life_lost_text, True, COLORS['NEON_PURPLE'])
        text_rect = text_surface.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 - 50))
        
        # Aplicar efecto de pulso
        scaled_surface = pygame.transform.scale(text_surface, 
                                               (int(text_rect.width * pulse), 
                                                int(text_rect.height * pulse)))
        scaled_rect = scaled_surface.get_rect(center=text_rect.center)
        screen.blit(scaled_surface, scaled_rect)
        
        # Mostrar vidas restantes
        lives_text = f"Vidas restantes: {self.game.lives}"
        lives_surface = self.font_medium.render(lives_text, True, COLORS['WHITE'])
        lives_rect = lives_surface.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 20))
        screen.blit(lives_surface, lives_rect)
        
        # Instrucciones
        if self.timer > 1.0:  # Mostrar después de 1 segundo
            instruction_text = "Presiona ESPACIO para continuar"
            instruction_surface = self.font_medium.render(instruction_text, True, COLORS['GRAY'])
            instruction_rect = instruction_surface.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 80))
            screen.blit(instruction_surface, instruction_rect)
        
        # Barra de progreso
        progress = min(self.timer / self.duration, 1.0)
        bar_width = 300
        bar_height = 4
        bar_x = (SCREEN_WIDTH - bar_width) // 2
        bar_y = SCREEN_HEIGHT//2 + 120
        
        # Fondo de la barra
        pygame.draw.rect(screen, COLORS['DARK_GRAY'], 
                        (bar_x, bar_y, bar_width, bar_height))
        
        # Progreso de la barra
        progress_width = int(bar_width * progress)
        pygame.draw.rect(screen, COLORS['NEON_BLUE'], 
                        (bar_x, bar_y, progress_width, bar_height))
