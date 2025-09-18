"""
Estado del menú principal
"""

import pygame
import math
import random
from src.states.base_state import GameState
from src.config import *

class MenuState(GameState):
    def __init__(self, game):
        super().__init__(game)
        self.font_title = pygame.font.Font(None, 72)
        self.font_menu = pygame.font.Font(None, 48)
        self.font_subtitle = pygame.font.Font(None, 32)
        
        self.menu_options = [
            "JUGAR",
            "OPCIONES",
            "CRÉDITOS",
            "SALIR"
        ]
        self.selected_option = 0
        
        # Efectos visuales
        self.pulse_timer = 0
        self.background_particles = []
        
    def enter(self):
        """Inicializar menú"""
        self.game.audio_manager.play_music('menu')
        
    def handle_event(self, event):
        """Manejar eventos del menú"""
        if event.type == pygame.KEYDOWN:
            if event.key in CONTROLS['JUMP'] or event.key == pygame.K_DOWN:
                self.selected_option = (self.selected_option + 1) % len(self.menu_options)
                self.game.audio_manager.play_sound('menu_move')
            
            elif event.key == pygame.K_UP:
                self.selected_option = (self.selected_option - 1) % len(self.menu_options)
                self.game.audio_manager.play_sound('menu_move')
            
            elif event.key in CONTROLS['ACTIVATE']:
                self.select_option()
                self.game.audio_manager.play_sound('menu_select')
    
    def select_option(self):
        """Seleccionar opción del menú"""
        if self.selected_option == 0:  # JUGAR
            self.game.reset_game()
            self.game.change_state(GAME_STATES['PLAYING'])
        elif self.selected_option == 1:  # OPCIONES
            self.game.change_state(GAME_STATES['OPTIONS'])
        elif self.selected_option == 2:  # CRÉDITOS
            self.game.change_state(GAME_STATES['CREDITS'])
        elif self.selected_option == 3:  # SALIR
            self.game.quit_game()
    
    def update(self, dt):
        """Actualizar menú"""
        self.pulse_timer += dt * 3
        
        # Actualizar partículas de fondo
        self.update_background_particles(dt)
    
    def update_background_particles(self, dt):
        """Actualizar partículas de fondo para efecto visual"""
        # Agregar nuevas partículas ocasionalmente
        if len(self.background_particles) < 20 and pygame.time.get_ticks() % 100 == 0:
            particle = {
                'x': random.randint(0, SCREEN_WIDTH),
                'y': SCREEN_HEIGHT,
                'speed': random.randint(20, 60),
                'alpha': random.randint(50, 150)
            }
            self.background_particles.append(particle)
        
        # Actualizar posición de partículas
        for particle in self.background_particles[:]:
            particle['y'] -= particle['speed'] * dt
            if particle['y'] < -10:
                self.background_particles.remove(particle)
    
    def render(self, screen):
        """Renderizar menú"""
        # Fondo negro
        screen.fill(COLORS['BLACK'])
        
        # Renderizar partículas de fondo
        self.render_background_particles(screen)
        
        # Título del juego con efecto de pulso
        pulse_scale = 1 + 0.1 * abs(math.sin(self.pulse_timer))
        title_color = COLORS['NEON_BLUE']
        
        title_text = self.font_title.render("ECHOES OF LIGHT", True, title_color)
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, 150))
        
        # Efecto de escala
        scaled_title = pygame.transform.scale(title_text, 
                                            (int(title_rect.width * pulse_scale), 
                                             int(title_rect.height * pulse_scale)))
        scaled_rect = scaled_title.get_rect(center=title_rect.center)
        screen.blit(scaled_title, scaled_rect)
        
        # Subtítulo
        subtitle_text = self.font_subtitle.render("Kraken Dev", True, COLORS['PURPLE'])
        subtitle_rect = subtitle_text.get_rect(center=(SCREEN_WIDTH // 2, 200))
        screen.blit(subtitle_text, subtitle_rect)
        
        # Opciones del menú
        menu_start_y = 300
        for i, option in enumerate(self.menu_options):
            color = COLORS['WHITE']
            if i == self.selected_option:
                color = COLORS['NEON_PURPLE']
                # Efecto de brillo para opción seleccionada
                glow_text = self.font_menu.render(option, True, COLORS['PURPLE'])
                glow_rect = glow_text.get_rect(center=(SCREEN_WIDTH // 2, menu_start_y + i * 60))
                # Renderizar múltiples veces para efecto de brillo
                for offset in [(-2, -2), (-2, 2), (2, -2), (2, 2)]:
                    screen.blit(glow_text, (glow_rect.x + offset[0], glow_rect.y + offset[1]))
            
            option_text = self.font_menu.render(option, True, color)
            option_rect = option_text.get_rect(center=(SCREEN_WIDTH // 2, menu_start_y + i * 60))
            screen.blit(option_text, option_rect)
        
        # Puntuación máxima
        high_score_text = self.font_subtitle.render(f"Mejor puntuación: {self.game.high_score}", True, COLORS['GRAY'])
        high_score_rect = high_score_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 50))
        screen.blit(high_score_text, high_score_rect)
        
        # Instrucciones
        instructions = [
            "Usa W/↑ para saltar y moverse por el menú",
            "Usa Enter/E para seleccionar",
            "Enciende los faros para revelar plataformas"
        ]
        
        for i, instruction in enumerate(instructions):
            instruction_text = self.font_subtitle.render(instruction, True, COLORS['DARK_GRAY'])
            instruction_rect = instruction_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 150 + i * 30))
            screen.blit(instruction_text, instruction_rect)
    
    def render_background_particles(self, screen):
        """Renderizar partículas de fondo"""
        for particle in self.background_particles:
            # Crear superficie con alpha para transparencia
            particle_surface = pygame.Surface((4, 4), pygame.SRCALPHA)
            pygame.draw.circle(particle_surface, (*COLORS['NEON_BLUE'], particle['alpha']), (2, 2), 2)
            screen.blit(particle_surface, (particle['x'], particle['y']))
