"""
Clase de power-ups - mejoras temporales para el jugador
"""

import pygame
import math
from src.config import *

class PowerUp(pygame.sprite.Sprite):
    def __init__(self, x, y, powerup_type):
        super().__init__()
        
        # Crear sprite del power-up
        self.image = pygame.Surface((POWERUP_WIDTH, POWERUP_HEIGHT))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        
        # Tipo de power-up
        self.powerup_type = powerup_type  # 'speed', 'invincible', 'time_slow', 'super_jump'
        
        # Efectos visuales
        self.float_timer = 0
        self.rotation_angle = 0
        self.pulse_timer = 0
        self.original_y = y
        
        # Partículas
        self.particles = []
        
        self.update_sprite()
    
    def update(self, dt):
        """Actualizar power-up"""
        # Efectos de flotación
        self.float_timer += dt * 2
        self.rect.y = self.original_y + math.sin(self.float_timer) * 5
        
        # Rotación
        self.rotation_angle += dt * 90  # 90 grados por segundo
        if self.rotation_angle >= 360:
            self.rotation_angle -= 360
        
        # Pulso
        self.pulse_timer += dt * 3
        
        # Actualizar partículas
        self.update_particles(dt)
        
        # Crear nuevas partículas ocasionalmente
        if len(self.particles) < 8 and pygame.time.get_ticks() % 200 == 0:
            self.create_particle()
        
        self.update_sprite()
    
    def create_particle(self):
        """Crear una partícula alrededor del power-up"""
        angle = pygame.math.Vector2(1, 0).rotate(self.rotation_angle)
        particle = {
            'x': self.rect.centerx + angle.x * 15,
            'y': self.rect.centery + angle.y * 15,
            'vel_x': angle.x * 20,
            'vel_y': angle.y * 20,
            'life': 2.0,
            'size': 2
        }
        self.particles.append(particle)
    
    def update_particles(self, dt):
        """Actualizar partículas"""
        for particle in self.particles[:]:
            particle['x'] += particle['vel_x'] * dt
            particle['y'] += particle['vel_y'] * dt
            particle['life'] -= dt
            
            # Fricción
            particle['vel_x'] *= 0.95
            particle['vel_y'] *= 0.95
            
            if particle['life'] <= 0:
                self.particles.remove(particle)
    
    def update_sprite(self):
        """Actualizar apariencia del power-up"""
        self.image.fill((0, 0, 0, 0))  # Transparente
        
        # Color según el tipo
        if self.powerup_type == 'speed':
            base_color = COLORS['NEON_BLUE']
            symbol = '>'
        elif self.powerup_type == 'invincible':
            base_color = COLORS['NEON_PURPLE']
            symbol = '!'
        elif self.powerup_type == 'time_slow':
            base_color = COLORS['WHITE']
            symbol = '⏰'
        elif self.powerup_type == 'super_jump':
            base_color = COLORS['PURPLE']
            symbol = '↑'
        else:
            base_color = COLORS['WHITE']
            symbol = '?'
        
        # Efecto de pulso
        pulse_intensity = 0.7 + 0.3 * abs(math.sin(self.pulse_timer))
        color = tuple(int(c * pulse_intensity) for c in base_color)
        
        # Dibujar forma básica (diamante)
        center_x = POWERUP_WIDTH // 2
        center_y = POWERUP_HEIGHT // 2
        
        # Puntos del diamante
        points = [
            (center_x, center_y - 10),  # Top
            (center_x + 8, center_y),   # Right
            (center_x, center_y + 10),  # Bottom
            (center_x - 8, center_y)    # Left
        ]
        
        pygame.draw.polygon(self.image, color, points)
        pygame.draw.polygon(self.image, COLORS['WHITE'], points, 2)
        
        # Símbolo en el centro
        font = pygame.font.Font(None, 16)
        symbol_surface = font.render(symbol, True, COLORS['BLACK'])
        symbol_rect = symbol_surface.get_rect(center=(center_x, center_y))
        self.image.blit(symbol_surface, symbol_rect)
    
    def render(self, screen, offset_x, offset_y):
        """Renderizar power-up"""
        # Posición en pantalla
        screen_x = self.rect.x + offset_x
        screen_y = self.rect.y + offset_y
        
        # Renderizar partículas primero (detrás)
        self.render_particles(screen, offset_x, offset_y)
        
        # Crear imagen rotada
        rotated_image = pygame.transform.rotate(self.image, self.rotation_angle)
        rotated_rect = rotated_image.get_rect(center=(screen_x + POWERUP_WIDTH//2, 
                                                    screen_y + POWERUP_HEIGHT//2))
        
        # Renderizar sprite principal
        screen.blit(rotated_image, rotated_rect)
        
        # Efecto de brillo
        self.render_glow_effect(screen, screen_x, screen_y)
    
    def render_particles(self, screen, offset_x, offset_y):
        """Renderizar partículas"""
        for particle in self.particles:
            if particle['life'] > 0:
                alpha = int(255 * min(1.0, particle['life'] / 1.0))
                size = max(1, int(particle['size'] * particle['life']))
                
                # Color según tipo de power-up
                if self.powerup_type == 'speed':
                    color = (*COLORS['NEON_BLUE'], alpha)
                elif self.powerup_type == 'invincible':
                    color = (*COLORS['NEON_PURPLE'], alpha)
                else:
                    color = (*COLORS['WHITE'], alpha)
                
                particle_surface = pygame.Surface((size * 2, size * 2), pygame.SRCALPHA)
                pygame.draw.circle(particle_surface, color, (size, size), size)
                
                screen.blit(particle_surface, 
                           (particle['x'] + offset_x - size, 
                            particle['y'] + offset_y - size))
    
    def render_glow_effect(self, screen, screen_x, screen_y):
        """Renderizar efecto de brillo"""
        glow_radius = int(30 + 10 * abs(math.sin(self.pulse_timer)))
        glow_alpha = int(30 + 20 * abs(math.sin(self.pulse_timer)))
        
        # Color del brillo según tipo
        if self.powerup_type == 'speed':
            glow_color = (*COLORS['NEON_BLUE'], glow_alpha)
        elif self.powerup_type == 'invincible':
            glow_color = (*COLORS['NEON_PURPLE'], glow_alpha)
        else:
            glow_color = (*COLORS['WHITE'], glow_alpha)
        
        glow_surface = pygame.Surface((glow_radius * 2, glow_radius * 2), pygame.SRCALPHA)
        pygame.draw.circle(glow_surface, glow_color, 
                          (glow_radius, glow_radius), glow_radius)
        
        center_x = screen_x + POWERUP_WIDTH // 2 - glow_radius
        center_y = screen_y + POWERUP_HEIGHT // 2 - glow_radius
        screen.blit(glow_surface, (center_x, center_y), special_flags=pygame.BLEND_ADD)
