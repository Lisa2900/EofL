"""
Clase del jugador - protagonista del juego
"""

import pygame
from src.config import *

class Player(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        
        # Crear sprite básico del jugador
        self.image = pygame.Surface((PLAYER_WIDTH, PLAYER_HEIGHT))
        self.image.fill(COLORS['WHITE'])
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        
        # Física
        self.velocity_x = 0
        self.velocity_y = 0
        self.on_ground = False
        self.speed = PLAYER_SPEED
        
        # Animación
        self.animation_timer = 0
        self.facing_right = True
        
        # Power-ups activos
        self.speed_boost_timer = 0
        self.invincible_timer = 0
        self.time_slow_active = False
        self.super_jump_timer = 0
        
        # Efectos visuales
        self.trail_positions = []
        
    def update(self, dt, keys, platforms):
        """Actualizar jugador"""
        # Aplicar efectos de power-ups
        self.update_powerups(dt)
        
        # Manejar input
        self.handle_input(keys, dt)
        
        # Aplicar física
        self.apply_physics(dt, platforms)
        
        # Actualizar animación
        self.update_animation(dt)
        
        # Actualizar trail visual
        self.update_trail()
    
    def handle_input(self, keys, dt):
        """Manejar input del jugador"""
        # Movimiento horizontal
        moving = False
        
        # Verificar teclas de movimiento
        if any(keys[key] for key in CONTROLS['LEFT']):
            self.velocity_x = -self.speed
            self.facing_right = False
            moving = True
        elif any(keys[key] for key in CONTROLS['RIGHT']):
            self.velocity_x = self.speed
            self.facing_right = True
            moving = True
        else:
            # Fricción
            self.velocity_x *= 0.8
        
        # Aplicar speed boost si está activo
        if self.speed_boost_timer > 0:
            self.velocity_x *= SPEED_BOOST_MULTIPLIER
        
        # Salto
        if any(keys[key] for key in CONTROLS['JUMP']) and self.on_ground:
            jump_strength = JUMP_STRENGTH
            # Aplicar supersalto si está activo
            if self.super_jump_timer > 0:
                jump_strength *= SUPER_JUMP_MULTIPLIER
            
            self.velocity_y = jump_strength
            self.on_ground = False
            # Aquí se reproduciría el sonido de salto
            # self.game.audio_manager.play_sound('jump')
    
    def apply_physics(self, dt, platforms):
        """Aplicar física básica"""
        # Aplicar gravedad
        if not self.on_ground:
            self.velocity_y += GRAVITY * dt
        
        # Limitar velocidad de caída
        self.velocity_y = min(self.velocity_y, 1000)
        
        # Actualizar posición horizontal
        self.rect.x += self.velocity_x * dt
        
        # Colisiones horizontales
        self.check_horizontal_collisions(platforms)
        
        # Actualizar posición vertical
        self.rect.y += self.velocity_y * dt
        
        # Colisiones verticales
        self.check_vertical_collisions(platforms)
    
    def check_horizontal_collisions(self, platforms):
        """Verificar colisiones horizontales"""
        collisions = pygame.sprite.spritecollide(self, platforms, False)
        
        for platform in collisions:
            if self.velocity_x > 0:  # Moviendo a la derecha
                self.rect.right = platform.rect.left
            elif self.velocity_x < 0:  # Moviendo a la izquierda
                self.rect.left = platform.rect.right
            self.velocity_x = 0
    
    def check_vertical_collisions(self, platforms):
        """Verificar colisiones verticales"""
        self.on_ground = False
        collisions = pygame.sprite.spritecollide(self, platforms, False)
        
        for platform in collisions:
            if self.velocity_y > 0:  # Cayendo
                self.rect.bottom = platform.rect.top
                self.velocity_y = 0
                self.on_ground = True
            elif self.velocity_y < 0:  # Saltando
                self.rect.top = platform.rect.bottom
                self.velocity_y = 0
    
    def apply_powerup(self, powerup_type):
        """Aplicar efecto de power-up"""
        if powerup_type == 'speed':
            self.speed_boost_timer = 5.0
        elif powerup_type == 'invincible':
            self.invincible_timer = INVINCIBILITY_DURATION
        elif powerup_type == 'time_slow':
            self.time_slow_active = True
            # Este efecto se manejaría a nivel de juego
        elif powerup_type == 'super_jump':
            self.super_jump_timer = SUPER_JUMP_DURATION
    
    def update_powerups(self, dt):
        """Actualizar timers de power-ups"""
        if self.speed_boost_timer > 0:
            self.speed_boost_timer -= dt
        
        if self.invincible_timer > 0:
            self.invincible_timer -= dt
            
        if self.super_jump_timer > 0:
            self.super_jump_timer -= dt
    
    def update_animation(self, dt):
        """Actualizar animación del jugador"""
        self.animation_timer += dt
        
        # Actualizar sprite básico con efecto de parpadeo si es invencible
        if self.invincible_timer > 0 and int(self.animation_timer * 10) % 2:
            self.image.fill(COLORS['NEON_PURPLE'])
        elif self.super_jump_timer > 0:
            self.image.fill(COLORS['PURPLE'])
        elif self.speed_boost_timer > 0:
            self.image.fill(COLORS['NEON_BLUE'])
        else:
            self.image.fill(COLORS['WHITE'])
        
        # Dibujar ojos simples
        eye_color = COLORS['BLACK']
        if self.facing_right:
            pygame.draw.circle(self.image, eye_color, (PLAYER_WIDTH - 8, 12), 3)
            pygame.draw.circle(self.image, eye_color, (PLAYER_WIDTH - 8, 20), 3)
        else:
            pygame.draw.circle(self.image, eye_color, (8, 12), 3)
            pygame.draw.circle(self.image, eye_color, (8, 20), 3)
    
    def update_trail(self):
        """Actualizar trail visual para power-ups"""
        # Agregar posición actual al trail
        self.trail_positions.append((self.rect.centerx, self.rect.centery))
        
        # Limitar longitud del trail
        if len(self.trail_positions) > 5:
            self.trail_positions.pop(0)
    
    def render(self, screen, offset_x, offset_y):
        """Renderizar jugador"""
        # Posición en pantalla
        screen_x = self.rect.x + offset_x
        screen_y = self.rect.y + offset_y
        
        # Renderizar trail si hay power-up activo
        if self.speed_boost_timer > 0:
            self.render_trail(screen, offset_x, offset_y)
        
        # Renderizar sprite principal
        screen.blit(self.image, (screen_x, screen_y))
        
        # Efectos adicionales si está invencible
        if self.invincible_timer > 0:
            # Dibujar aura de invencibilidad
            aura_surface = pygame.Surface((PLAYER_WIDTH + 10, PLAYER_HEIGHT + 10), pygame.SRCALPHA)
            pygame.draw.rect(aura_surface, (*COLORS['NEON_PURPLE'], 100), aura_surface.get_rect(), 3)
            screen.blit(aura_surface, (screen_x - 5, screen_y - 5))
    
    def render_trail(self, screen, offset_x, offset_y):
        """Renderizar trail de velocidad"""
        for i, pos in enumerate(self.trail_positions):
            alpha = int(255 * (i + 1) / len(self.trail_positions) * 0.5)
            trail_surface = pygame.Surface((8, 8), pygame.SRCALPHA)
            pygame.draw.circle(trail_surface, (*COLORS['NEON_BLUE'], alpha), (4, 4), 4)
            screen.blit(trail_surface, (pos[0] + offset_x - 4, pos[1] + offset_y - 4))
