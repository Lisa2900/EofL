"""
Clase del faro - elemento central del juego
"""

import pygame
import math
from src.config import *

class Lighthouse(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        
        # Crear sprite del faro
        self.image = pygame.Surface((LIGHTHOUSE_WIDTH, LIGHTHOUSE_HEIGHT))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        
        # Estado del faro
        self.is_active = False
        self.activation_timer = 0
        
        # Efectos visuales
        self.pulse_timer = 0
        self.light_intensity = 0
        
        # Partículas de luz
        self.light_particles = []
        
        self.update_sprite()
    
    def activate(self):
        """Activar el faro"""
        if not self.is_active:
            self.is_active = True
            self.activation_timer = 0
            self.create_activation_particles()
    
    def create_activation_particles(self):
        """Crear partículas cuando se activa el faro"""
        for _ in range(20):
            particle = {
                'x': self.rect.centerx,
                'y': self.rect.centery,
                'vel_x': (pygame.math.Vector2(1, 0).rotate(360 * _ / 20)).x * 100,
                'vel_y': (pygame.math.Vector2(1, 0).rotate(360 * _ / 20)).y * 100,
                'life': 1.0,
                'size': 3
            }
            self.light_particles.append(particle)
    
    def update(self, dt):
        """Actualizar faro"""
        self.pulse_timer += dt * 2
        
        if self.is_active:
            self.activation_timer += dt
            # Intensidad de luz crece gradualmente
            self.light_intensity = min(1.0, self.activation_timer / 0.5)
        
        # Actualizar partículas
        self.update_particles(dt)
        
        # Actualizar sprite
        self.update_sprite()
    
    def update_particles(self, dt):
        """Actualizar partículas de luz"""
        for particle in self.light_particles[:]:
            particle['x'] += particle['vel_x'] * dt
            particle['y'] += particle['vel_y'] * dt
            particle['life'] -= dt * 2
            particle['vel_x'] *= 0.98  # Fricción
            particle['vel_y'] *= 0.98
            
            if particle['life'] <= 0:
                self.light_particles.remove(particle)
    
    def update_sprite(self):
        """Actualizar apariencia del faro"""
        self.image.fill(COLORS['BLACK'])
        
        # Cuerpo del faro
        if self.is_active:
            body_color = COLORS['WHITE']
            # Efecto de pulso
            pulse_intensity = 0.8 + 0.2 * abs(math.sin(self.pulse_timer))
            body_color = tuple(int(c * pulse_intensity) for c in body_color)
        else:
            body_color = COLORS['GRAY']
        
        # Dibujar estructura del faro
        pygame.draw.rect(self.image, body_color, 
                        (LIGHTHOUSE_WIDTH//3, LIGHTHOUSE_HEIGHT//2, 
                         LIGHTHOUSE_WIDTH//3, LIGHTHOUSE_HEIGHT//2))
        
        # Parte superior (foco)
        if self.is_active:
            top_color = COLORS['NEON_BLUE']
            # Efecto de brillo
            glow_radius = int(15 + 5 * abs(math.sin(self.pulse_timer * 2)))
            pygame.draw.circle(self.image, top_color, 
                             (LIGHTHOUSE_WIDTH//2, LIGHTHOUSE_HEIGHT//4), glow_radius)
        else:
            top_color = COLORS['DARK_GRAY']
        
        pygame.draw.circle(self.image, top_color, 
                          (LIGHTHOUSE_WIDTH//2, LIGHTHOUSE_HEIGHT//4), 12)
        
        # Base del faro
        pygame.draw.rect(self.image, body_color,
                        (LIGHTHOUSE_WIDTH//4, LIGHTHOUSE_HEIGHT - 20,
                         LIGHTHOUSE_WIDTH//2, 20))
    
    def render(self, screen, offset_x, offset_y):
        """Renderizar faro"""
        # Posición en pantalla
        screen_x = self.rect.x + offset_x
        screen_y = self.rect.y + offset_y
        
        # Renderizar sprite principal
        screen.blit(self.image, (screen_x, screen_y))
        
        # Renderizar partículas
        self.render_particles(screen, offset_x, offset_y)
        
        # Renderizar efectos de luz si está activo
        if self.is_active:
            self.render_light_effects(screen, screen_x, screen_y)
    
    def render_particles(self, screen, offset_x, offset_y):
        """Renderizar partículas de luz"""
        for particle in self.light_particles:
            if particle['life'] > 0:
                alpha = int(255 * particle['life'])
                size = max(1, int(particle['size'] * particle['life']))
                
                particle_surface = pygame.Surface((size * 2, size * 2), pygame.SRCALPHA)
                color = (*COLORS['NEON_BLUE'], alpha)
                pygame.draw.circle(particle_surface, color, (size, size), size)
                
                screen.blit(particle_surface, 
                           (particle['x'] + offset_x - size, 
                            particle['y'] + offset_y - size))
    
    def render_light_effects(self, screen, screen_x, screen_y):
        """Renderizar efectos de luz adicionales"""
        if self.light_intensity > 0:
            # Rayo de luz hacia arriba
            beam_surface = pygame.Surface((20, 100), pygame.SRCALPHA)
            beam_alpha = int(100 * self.light_intensity)
            beam_color = (*COLORS['NEON_BLUE'], beam_alpha)
            
            # Crear gradiente del rayo
            for y in range(100):
                alpha = beam_alpha * (1 - y / 100) * 0.5
                color = (*COLORS['NEON_BLUE'], int(alpha))
                pygame.draw.line(beam_surface, color, (10, y), (10, y))
            
            # Posicionar el rayo
            beam_x = screen_x + LIGHTHOUSE_WIDTH//2 - 10
            beam_y = screen_y - 100
            screen.blit(beam_surface, (beam_x, beam_y), special_flags=pygame.BLEND_ADD)
    
    def get_light_radius(self):
        """Obtener radio de luz actual"""
        if self.is_active:
            return LIGHT_RADIUS * self.light_intensity
        return 0
