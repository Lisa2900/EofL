"""
Clase de plataforma - superficies donde el jugador puede caminar
"""

import pygame
import math
from src.config import *

class Platform(pygame.sprite.Sprite):
    def __init__(self, x, y, width=PLATFORM_WIDTH, height=PLATFORM_HEIGHT):
        super().__init__()
        
        # Crear sprite de la plataforma
        self.image = pygame.Surface((width, height))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        
        # Estado de visibilidad
        self.visible = False
        self.reveal_timer = 0
        self.reveal_duration = 0.5
        
        # Efectos visuales
        self.glow_timer = 0
        self.pulse_timer = 0
        
        self.update_sprite()
    
    def reveal(self):
        """Revelar la plataforma"""
        if not self.visible:
            self.visible = True
            self.reveal_timer = 0
    
    def hide(self):
        """Ocultar la plataforma"""
        self.visible = False
        self.reveal_timer = 0
    
    def update(self, dt):
        """Actualizar plataforma"""
        if self.visible and self.reveal_timer < self.reveal_duration:
            self.reveal_timer += dt
        
        self.glow_timer += dt * 2
        self.pulse_timer += dt
        
        self.update_sprite()
    
    def update_sprite(self):
        """Actualizar apariencia de la plataforma"""
        if not self.visible:
            # Plataforma invisible - completamente transparente
            self.image.fill((0, 0, 0, 0))
            return
        
        # Plataforma visible
        alpha = min(1.0, self.reveal_timer / self.reveal_duration)
        
        # Color base de la plataforma
        base_color = COLORS['WHITE']
        
        # Efecto de pulso sutil
        pulse_intensity = 0.9 + 0.1 * abs(math.sin(self.pulse_timer))
        color = tuple(int(c * pulse_intensity * alpha) for c in base_color)
        
        self.image.fill(color)
        
        # Bordes brillantes
        if alpha > 0.5:
            border_color = COLORS['NEON_BLUE']
            pygame.draw.rect(self.image, border_color, self.image.get_rect(), 2)
        
        # Efecto de brillo cuando se está revelando
        if self.reveal_timer < self.reveal_duration:
            glow_intensity = 1.0 - (self.reveal_timer / self.reveal_duration)
            glow_alpha = int(100 * glow_intensity)
            
            # Crear superficie de brillo
            glow_surface = pygame.Surface(self.image.get_size(), pygame.SRCALPHA)
            glow_color = (*COLORS['NEON_PURPLE'], glow_alpha)
            pygame.draw.rect(glow_surface, glow_color, glow_surface.get_rect())
            
            self.image.blit(glow_surface, (0, 0), special_flags=pygame.BLEND_ADD)
    
    def render(self, screen, offset_x, offset_y):
        """Renderizar plataforma"""
        if not self.visible:
            return
        
        # Posición en pantalla
        screen_x = self.rect.x + offset_x
        screen_y = self.rect.y + offset_y
        
        # Renderizar sprite principal
        screen.blit(self.image, (screen_x, screen_y))
        
        # Efectos adicionales durante la revelación
        if self.reveal_timer < self.reveal_duration:
            self.render_reveal_effects(screen, screen_x, screen_y)
    
    def render_reveal_effects(self, screen, screen_x, screen_y):
        """Renderizar efectos de revelación"""
        # Partículas que aparecen durante la revelación
        progress = self.reveal_timer / self.reveal_duration
        
        # Ondas de energía
        for i in range(3):
            wave_radius = int(50 * progress + i * 10)
            wave_alpha = int(50 * (1 - progress))
            
            if wave_alpha > 0:
                wave_surface = pygame.Surface((wave_radius * 2, wave_radius * 2), pygame.SRCALPHA)
                wave_color = (*COLORS['NEON_BLUE'], wave_alpha)
                pygame.draw.circle(wave_surface, wave_color, 
                                 (wave_radius, wave_radius), wave_radius, 3)
                
                center_x = screen_x + self.rect.width // 2 - wave_radius
                center_y = screen_y + self.rect.height // 2 - wave_radius
                screen.blit(wave_surface, (center_x, center_y))
    
    def is_solid(self):
        """Verificar si la plataforma es sólida (visible)"""
        return self.visible and self.reveal_timer >= self.reveal_duration * 0.3
