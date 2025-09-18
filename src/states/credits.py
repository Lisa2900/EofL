"""
Estado de Créditos
"""

import pygame
import math
import random
from src.states.base_state import GameState
from src.config import *

class CreditsState(GameState):
    def __init__(self, game):
        super().__init__(game)
        self.font_title = pygame.font.Font(None, 72)
        self.font_section = pygame.font.Font(None, 48)
        self.font_text = pygame.font.Font(None, 36)
        self.font_small = pygame.font.Font(None, 28)
        
        # Créditos del juego
        self.credits_data = [
            {"type": "title", "text": "ECHOES OF LIGHT", "color": COLORS['NEON_BLUE']},
            {"type": "spacing", "height": 50},
            {"type": "section", "text": "DESARROLLO", "color": COLORS['NEON_PURPLE']},
            {"type": "text", "text": "Kraken Dev", "color": COLORS['WHITE']},
            {"type": "spacing", "height": 30},
            {"type": "section", "text": "PROGRAMACIÓN", "color": COLORS['NEON_PURPLE']},
            {"type": "text", "text": "Programador Líder", "color": COLORS['WHITE']},
            {"type": "text", "text": "- Mecánicas principales", "color": COLORS['GRAY']},
            {"type": "text", "text": "- Físicas del juego", "color": COLORS['GRAY']},
            {"type": "text", "text": "- Interfaz de usuario", "color": COLORS['GRAY']},
            {"type": "spacing", "height": 30},
            {"type": "section", "text": "DISEÑO DE NIVELES", "color": COLORS['NEON_PURPLE']},
            {"type": "text", "text": "Diseñador de Niveles", "color": COLORS['WHITE']},
            {"type": "text", "text": "- Puzzles rápidos", "color": COLORS['GRAY']},
            {"type": "text", "text": "- Balance arcade", "color": COLORS['GRAY']},
            {"type": "spacing", "height": 30},
            {"type": "section", "text": "ARTE Y GRÁFICOS", "color": COLORS['NEON_PURPLE']},
            {"type": "text", "text": "Artista 2D", "color": COLORS['WHITE']},
            {"type": "text", "text": "- Sprites de personajes", "color": COLORS['GRAY']},
            {"type": "text", "text": "- Fondos y ambientación", "color": COLORS['GRAY']},
            {"type": "text", "text": "- Interfaz de usuario", "color": COLORS['GRAY']},
            {"type": "spacing", "height": 30},
            {"type": "section", "text": "AUDIO", "color": COLORS['NEON_PURPLE']},
            {"type": "text", "text": "Músico/Sonidista", "color": COLORS['WHITE']},
            {"type": "text", "text": "- Música arcade", "color": COLORS['GRAY']},
            {"type": "text", "text": "- Efectos de sonido", "color": COLORS['GRAY']},
            {"type": "spacing", "height": 30},
            {"type": "section", "text": "PRODUCCIÓN", "color": COLORS['NEON_PURPLE']},
            {"type": "text", "text": "Productor/Tester", "color": COLORS['WHITE']},
            {"type": "text", "text": "- Gestión de cronograma", "color": COLORS['GRAY']},
            {"type": "text", "text": "- Documentación", "color": COLORS['GRAY']},
            {"type": "text", "text": "- Control de calidad", "color": COLORS['GRAY']},
            {"type": "spacing", "height": 50},
            {"type": "section", "text": "TECNOLOGÍA", "color": COLORS['NEON_PURPLE']},
            {"type": "text", "text": "Motor: Pygame (Python)", "color": COLORS['WHITE']},
            {"type": "text", "text": "Plataforma: PC (Windows, Linux, macOS)", "color": COLORS['GRAY']},
            {"type": "text", "text": "Duración de desarrollo: 3 meses", "color": COLORS['GRAY']},
            {"type": "spacing", "height": 50},
            {"type": "section", "text": "AGRADECIMIENTOS ESPECIALES", "color": COLORS['NEON_PURPLE']},
            {"type": "text", "text": "A todos los jugadores", "color": COLORS['WHITE']},
            {"type": "text", "text": "A la comunidad de desarrolladores indie", "color": COLORS['GRAY']},
            {"type": "text", "text": "A los testers que ayudaron con feedback", "color": COLORS['GRAY']},
            {"type": "spacing", "height": 80},
            {"type": "title", "text": "¡GRACIAS POR JUGAR!", "color": COLORS['NEON_BLUE']},
            {"type": "spacing", "height": 100}
        ]
        
        # Scroll de créditos
        self.scroll_y = SCREEN_HEIGHT
        self.scroll_speed = 50  # píxeles por segundo
        
        # Efectos visuales
        self.particle_timer = 0
        self.particles = []
    
    def enter(self):
        """Inicializar estado de créditos"""
        self.scroll_y = SCREEN_HEIGHT
        self.particles.clear()
    
    def handle_event(self, event):
        """Manejar eventos"""
        if event.type == pygame.KEYDOWN:
            if event.key in CONTROLS['PAUSE'] or event.key in CONTROLS['ACTIVATE']:
                # Volver al menú
                self.game.change_state(GAME_STATES['MENU'])
            elif event.key == pygame.K_UP:
                # Acelerar scroll hacia arriba
                self.scroll_speed = 100
            elif event.key == pygame.K_DOWN:
                # Desacelerar scroll
                self.scroll_speed = 25
        
        elif event.type == pygame.KEYUP:
            if event.key in [pygame.K_UP, pygame.K_DOWN]:
                # Volver a velocidad normal
                self.scroll_speed = 50
    
    def update(self, dt):
        """Actualizar estado de créditos"""
        # Actualizar scroll
        self.scroll_y -= self.scroll_speed * dt
        
        # Si los créditos terminaron de pasar, volver al menú
        total_height = self.calculate_total_height()
        if self.scroll_y < -total_height:
            self.game.change_state(GAME_STATES['MENU'])
        
        # Actualizar partículas
        self.update_particles(dt)
        
        # Crear nuevas partículas ocasionalmente
        self.particle_timer += dt
        if self.particle_timer >= 0.2:
            self.create_particle()
            self.particle_timer = 0
    
    def calculate_total_height(self):
        """Calcular altura total de los créditos"""
        total_height = 0
        for credit in self.credits_data:
            if credit["type"] == "title":
                total_height += 80
            elif credit["type"] == "section":
                total_height += 60
            elif credit["type"] == "text":
                total_height += 40
            elif credit["type"] == "spacing":
                total_height += credit["height"]
        return total_height
    
    def create_particle(self):
        """Crear partícula decorativa"""
        particle = {
            'x': random.randint(0, SCREEN_WIDTH),
            'y': SCREEN_HEIGHT + 10,
            'vel_y': -random.randint(20, 60),
            'alpha': random.randint(100, 255),
            'size': random.randint(1, 3),
            'color': random.choice([COLORS['NEON_BLUE'], COLORS['NEON_PURPLE'], COLORS['WHITE']])
        }
        self.particles.append(particle)
    
    def update_particles(self, dt):
        """Actualizar partículas"""
        for particle in self.particles[:]:
            particle['y'] += particle['vel_y'] * dt
            particle['alpha'] -= 50 * dt
            
            if particle['alpha'] <= 0 or particle['y'] < -10:
                self.particles.remove(particle)
    
    def render(self, screen):
        """Renderizar créditos"""
        # Fondo negro
        screen.fill(COLORS['BLACK'])
        
        # Renderizar partículas de fondo
        self.render_particles(screen)
        
        # Renderizar créditos con scroll
        current_y = self.scroll_y
        
        for credit in self.credits_data:
            if current_y > -100 and current_y < SCREEN_HEIGHT + 100:  # Solo renderizar si está visible
                if credit["type"] == "title":
                    self.render_title(screen, credit["text"], current_y, credit["color"])
                    current_y += 80
                elif credit["type"] == "section":
                    self.render_section(screen, credit["text"], current_y, credit["color"])
                    current_y += 60
                elif credit["type"] == "text":
                    self.render_text(screen, credit["text"], current_y, credit["color"])
                    current_y += 40
                elif credit["type"] == "spacing":
                    current_y += credit["height"]
            else:
                # Solo actualizar posición sin renderizar
                if credit["type"] == "title":
                    current_y += 80
                elif credit["type"] == "section":
                    current_y += 60
                elif credit["type"] == "text":
                    current_y += 40
                elif credit["type"] == "spacing":
                    current_y += credit["height"]
        
        # Instrucciones en la parte inferior
        instruction_text = "Presiona ESC para volver - ↑/↓ para cambiar velocidad"
        instruction_surface = self.font_small.render(instruction_text, True, COLORS['GRAY'])
        instruction_rect = instruction_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 30))
        screen.blit(instruction_surface, instruction_rect)
    
    def render_title(self, screen, text, y, color):
        """Renderizar título de sección"""
        # Efecto de pulso para títulos
        pulse_scale = 1 + 0.05 * abs(math.sin(pygame.time.get_ticks() * 0.003))
        
        title_surface = self.font_title.render(text, True, color)
        scaled_title = pygame.transform.scale(title_surface, 
                                            (int(title_surface.get_width() * pulse_scale),
                                             int(title_surface.get_height() * pulse_scale)))
        title_rect = scaled_title.get_rect(center=(SCREEN_WIDTH // 2, y))
        screen.blit(scaled_title, title_rect)
    
    def render_section(self, screen, text, y, color):
        """Renderizar sección"""
        section_surface = self.font_section.render(text, True, color)
        section_rect = section_surface.get_rect(center=(SCREEN_WIDTH // 2, y))
        screen.blit(section_surface, section_rect)
        
        # Línea decorativa debajo de la sección
        line_start = (SCREEN_WIDTH // 2 - 100, y + 25)
        line_end = (SCREEN_WIDTH // 2 + 100, y + 25)
        pygame.draw.line(screen, color, line_start, line_end, 2)
    
    def render_text(self, screen, text, y, color):
        """Renderizar texto normal"""
        text_surface = self.font_text.render(text, True, color)
        text_rect = text_surface.get_rect(center=(SCREEN_WIDTH // 2, y))
        screen.blit(text_surface, text_rect)
    
    def render_particles(self, screen):
        """Renderizar partículas de fondo"""
        for particle in self.particles:
            if particle['alpha'] > 0:
                particle_surface = pygame.Surface((particle['size'] * 2, particle['size'] * 2), pygame.SRCALPHA)
                color = (*particle['color'][:3], int(particle['alpha']))
                pygame.draw.circle(particle_surface, color, (particle['size'], particle['size']), particle['size'])
                screen.blit(particle_surface, (particle['x'] - particle['size'], particle['y'] - particle['size']))
