"""
Estado de Victoria
"""

import pygame
import math
import random
from src.states.base_state import GameState
from src.config import *

class VictoryState(GameState):
    def __init__(self, game):
        super().__init__(game)
        self.font_title = pygame.font.Font(None, 72)
        self.font_text = pygame.font.Font(None, 48)
        self.font_small = pygame.font.Font(None, 32)
        
        self.celebration_timer = 0
        self.fireworks = []
        self.stars = []
        
    def enter(self):
        """Inicializar estado de victoria"""
        self.game.audio_manager.play_sound('victory')
        self.game.audio_manager.stop_music()
        self.celebration_timer = 0
        self.create_celebration_effects()
    
    def create_celebration_effects(self):
        """Crear efectos de celebración"""
        # Crear fuegos artificiales
        for _ in range(10):
            firework = {
                'x': random.randint(100, SCREEN_WIDTH - 100),
                'y': random.randint(100, SCREEN_HEIGHT // 2),
                'particles': [],
                'exploded': False,
                'timer': random.random() * 3
            }
            self.fireworks.append(firework)
        
        # Crear estrellas de fondo
        for _ in range(100):
            star = {
                'x': random.randint(0, SCREEN_WIDTH),
                'y': random.randint(0, SCREEN_HEIGHT),
                'brightness': random.random(),
                'twinkle_speed': random.random() * 2 + 1
            }
            self.stars.append(star)
    
    def handle_event(self, event):
        """Manejar eventos"""
        if event.type == pygame.KEYDOWN:
            if event.key in CONTROLS['ACTIVATE']:
                # Volver al menú
                self.game.change_state(GAME_STATES['MENU'])
            elif event.key in CONTROLS['PAUSE']:
                # También volver al menú
                self.game.change_state(GAME_STATES['MENU'])
    
    def update(self, dt):
        """Actualizar estado de victoria"""
        self.celebration_timer += dt
        self.update_fireworks(dt)
        self.update_stars(dt)
    
    def update_fireworks(self, dt):
        """Actualizar fuegos artificiales"""
        for firework in self.fireworks:
            firework['timer'] -= dt
            
            if not firework['exploded'] and firework['timer'] <= 0:
                # Explotar fuego artificial
                firework['exploded'] = True
                self.create_firework_particles(firework)
            
            # Actualizar partículas
            for particle in firework['particles'][:]:
                particle['x'] += particle['vel_x'] * dt
                particle['y'] += particle['vel_y'] * dt
                particle['vel_y'] += 200 * dt  # Gravedad
                particle['life'] -= dt
                particle['vel_x'] *= 0.98  # Fricción
                
                if particle['life'] <= 0:
                    firework['particles'].remove(particle)
    
    def create_firework_particles(self, firework):
        """Crear partículas de fuego artificial"""
        colors = [COLORS['NEON_BLUE'], COLORS['NEON_PURPLE'], COLORS['WHITE'], (255, 255, 0)]
        
        for _ in range(30):
            angle = random.random() * 360
            speed = random.randint(50, 150)
            velocity = pygame.math.Vector2(1, 0).rotate(angle) * speed
            
            particle = {
                'x': firework['x'],
                'y': firework['y'],
                'vel_x': velocity.x,
                'vel_y': velocity.y,
                'life': random.random() * 2 + 1,
                'color': random.choice(colors),
                'size': random.randint(2, 4)
            }
            firework['particles'].append(particle)
    
    def update_stars(self, dt):
        """Actualizar estrellas de fondo"""
        for star in self.stars:
            star['brightness'] += star['twinkle_speed'] * dt
            if star['brightness'] > 1:
                star['brightness'] = 0
    
    def render(self, screen):
        """Renderizar estado de victoria"""
        # Fondo negro
        screen.fill(COLORS['BLACK'])
        
        # Renderizar estrellas
        self.render_stars(screen)
        
        # Renderizar fuegos artificiales
        self.render_fireworks(screen)
        
        # Título con efecto de pulso
        pulse_scale = 1 + 0.1 * abs(math.sin(self.celebration_timer * 2))
        title_text = self.font_title.render("¡VICTORIA!", True, COLORS['NEON_BLUE'])
        
        # Escalar título
        scaled_title = pygame.transform.scale(title_text, 
                                            (int(title_text.get_width() * pulse_scale),
                                             int(title_text.get_height() * pulse_scale)))
        title_rect = scaled_title.get_rect(center=(SCREEN_WIDTH // 2, 150))
        screen.blit(scaled_title, title_rect)
        
        # Subtítulo
        subtitle_text = "¡Has completado todos los niveles!"
        subtitle_surface = self.font_text.render(subtitle_text, True, COLORS['WHITE'])
        subtitle_rect = subtitle_surface.get_rect(center=(SCREEN_WIDTH // 2, 220))
        screen.blit(subtitle_surface, subtitle_rect)
        
        # Estadísticas finales
        stats = [
            f"Puntuación Final: {self.game.score:,}",
            f"Mejor Puntuación: {self.game.high_score:,}",
            f"Niveles Completados: {self.game.total_levels}"
        ]
        
        for i, stat in enumerate(stats):
            stat_surface = self.font_small.render(stat, True, COLORS['GRAY'])
            stat_rect = stat_surface.get_rect(center=(SCREEN_WIDTH // 2, 300 + i * 40))
            screen.blit(stat_surface, stat_rect)
        
        # Mensaje especial si es nueva mejor puntuación
        if self.game.score == self.game.high_score:
            special_text = "¡NUEVA MEJOR PUNTUACIÓN!"
            special_surface = self.font_text.render(special_text, True, COLORS['NEON_PURPLE'])
            special_rect = special_surface.get_rect(center=(SCREEN_WIDTH // 2, 450))
            screen.blit(special_surface, special_rect)
        
        # Créditos del equipo
        credits_text = "Desarrollado por Kraken Dev"
        credits_surface = self.font_small.render(credits_text, True, COLORS['PURPLE'])
        credits_rect = credits_surface.get_rect(center=(SCREEN_WIDTH // 2, 500))
        screen.blit(credits_surface, credits_rect)
        
        # Instrucciones
        instruction_text = "Presiona ENTER para volver al menú"
        instruction_surface = self.font_small.render(instruction_text, True, COLORS['GRAY'])
        instruction_rect = instruction_surface.get_rect(center=(SCREEN_WIDTH // 2, 600))
        screen.blit(instruction_surface, instruction_rect)
        
        # Efecto de brillo general
        if int(self.celebration_timer * 3) % 2:
            glow_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            glow_surface.fill((*COLORS['NEON_BLUE'], 20))
            screen.blit(glow_surface, (0, 0), special_flags=pygame.BLEND_ADD)
    
    def render_stars(self, screen):
        """Renderizar estrellas de fondo"""
        for star in self.stars:
            brightness = abs(math.sin(star['brightness']))
            alpha = int(255 * brightness * 0.7)
            
            if alpha > 50:  # Solo renderizar estrellas suficientemente brillantes
                star_surface = pygame.Surface((4, 4), pygame.SRCALPHA)
                star_color = (*COLORS['WHITE'], alpha)
                pygame.draw.circle(star_surface, star_color, (2, 2), 2)
                screen.blit(star_surface, (star['x'], star['y']))
    
    def render_fireworks(self, screen):
        """Renderizar fuegos artificiales"""
        for firework in self.fireworks:
            for particle in firework['particles']:
                if particle['life'] > 0:
                    alpha = int(255 * min(1.0, particle['life']))
                    size = max(1, int(particle['size'] * particle['life']))
                    
                    particle_surface = pygame.Surface((size * 2, size * 2), pygame.SRCALPHA)
                    color = (*particle['color'][:3], alpha)
                    pygame.draw.circle(particle_surface, color, (size, size), size)
                    
                    screen.blit(particle_surface, 
                               (particle['x'] - size, particle['y'] - size))
