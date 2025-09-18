"""
Estado de Game Over
"""

import pygame
import random
from src.states.base_state import GameState
from src.config import *

class GameOverState(GameState):
    def __init__(self, game):
        super().__init__(game)
        self.font_title = pygame.font.Font(None, 72)
        self.font_text = pygame.font.Font(None, 48)
        self.font_small = pygame.font.Font(None, 32)
        
        self.fade_timer = 0
        self.fade_duration = 2.0
        
        # Partículas de derrota
        self.particles = []
    
    def enter(self):
        """Inicializar estado de game over"""
        self.game.audio_manager.play_sound('game_over')
        self.game.audio_manager.stop_music()
        self.fade_timer = 0
        self.create_defeat_particles()
    
    def create_defeat_particles(self):
        """Crear partículas para efecto de derrota"""
        for _ in range(50):
            particle = {
                'x': random.randint(0, SCREEN_WIDTH),
                'y': random.randint(0, SCREEN_HEIGHT),
                'vel_y': random.randint(20, 100),
                'alpha': random.randint(100, 255),
                'size': random.randint(2, 6)
            }
            self.particles.append(particle)
    
    def handle_event(self, event):
        """Manejar eventos"""
        if event.type == pygame.KEYDOWN:
            if event.key in CONTROLS['ACTIVATE'] or event.key == pygame.K_r:
                # Reiniciar juego
                self.game.reset_game()
                self.game.change_state(GAME_STATES['PLAYING'])
            elif event.key in CONTROLS['PAUSE']:
                # Volver al menú
                self.game.change_state(GAME_STATES['MENU'])
    
    def update(self, dt):
        """Actualizar estado"""
        self.fade_timer += dt
        self.update_particles(dt)
    
    def update_particles(self, dt):
        """Actualizar partículas de derrota"""
        for particle in self.particles[:]:
            particle['y'] += particle['vel_y'] * dt
            particle['alpha'] -= 50 * dt
            
            if particle['alpha'] <= 0 or particle['y'] > SCREEN_HEIGHT:
                self.particles.remove(particle)
    
    def render(self, screen):
        """Renderizar estado de game over"""
        # Fondo negro con fade
        fade_alpha = min(255, int(255 * self.fade_timer / self.fade_duration))
        
        # Fondo gradual
        background = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        background.fill(COLORS['BLACK'])
        background.set_alpha(fade_alpha)
        screen.blit(background, (0, 0))
        
        # Renderizar partículas
        self.render_particles(screen)
        
        if self.fade_timer >= 1.0:  # Esperar un segundo antes de mostrar texto
            # Título "GAME OVER"
            title_text = self.font_title.render("GAME OVER", True, COLORS['NEON_PURPLE'])
            title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, 200))
            screen.blit(title_text, title_rect)
            
            # Puntuación final
            score_text = f"Puntuación Final: {self.game.score:,}"
            score_surface = self.font_text.render(score_text, True, COLORS['WHITE'])
            score_rect = score_surface.get_rect(center=(SCREEN_WIDTH // 2, 300))
            screen.blit(score_surface, score_rect)
            
            # Mejor puntuación
            if self.game.score == self.game.high_score:
                high_score_text = "¡NUEVA MEJOR PUNTUACIÓN!"
                high_score_color = COLORS['NEON_BLUE']
            else:
                high_score_text = f"Mejor puntuación: {self.game.high_score:,}"
                high_score_color = COLORS['GRAY']
            
            high_score_surface = self.font_small.render(high_score_text, True, high_score_color)
            high_score_rect = high_score_surface.get_rect(center=(SCREEN_WIDTH // 2, 350))
            screen.blit(high_score_surface, high_score_rect)
            
            # Instrucciones
            instructions = [
                "Presiona ENTER o R para jugar de nuevo",
                "Presiona ESC para volver al menú"
            ]
            
            for i, instruction in enumerate(instructions):
                instruction_surface = self.font_small.render(instruction, True, COLORS['GRAY'])
                instruction_rect = instruction_surface.get_rect(center=(SCREEN_WIDTH // 2, 450 + i * 40))
                screen.blit(instruction_surface, instruction_rect)
            
            # Mensaje motivacional
            level_reached = f"Llegaste al nivel {self.game.current_level}"
            level_surface = self.font_small.render(level_reached, True, COLORS['WHITE'])
            level_rect = level_surface.get_rect(center=(SCREEN_WIDTH // 2, 550))
            screen.blit(level_surface, level_rect)
    
    def render_particles(self, screen):
        """Renderizar partículas de derrota"""
        for particle in self.particles:
            if particle['alpha'] > 0:
                particle_surface = pygame.Surface((particle['size'] * 2, particle['size'] * 2), pygame.SRCALPHA)
                color = (*COLORS['NEON_PURPLE'], int(particle['alpha']))
                pygame.draw.circle(particle_surface, color, (particle['size'], particle['size']), particle['size'])
                screen.blit(particle_surface, (particle['x'] - particle['size'], particle['y'] - particle['size']))
