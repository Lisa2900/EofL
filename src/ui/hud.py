"""
HUD (Heads Up Display) - Interfaz de usuario durante el juego
"""

import pygame
from src.config import *

class HUD:
    def __init__(self):
        """Inicializar HUD"""
        self.font_large = pygame.font.Font(None, 48)
        self.font_medium = pygame.font.Font(None, 36)
        self.font_small = pygame.font.Font(None, 24)
        
        # Elementos del HUD
        self.score_pos = (20, 20)
        self.timer_pos = (SCREEN_WIDTH // 2, 20)
        self.lighthouse_pos = (SCREEN_WIDTH - 200, 20)
        
        # Efectos visuales
        self.warning_timer = 0
        self.flash_timer = 0
    
    def render(self, screen, score, time_remaining, lighthouses_active, total_lighthouses, lives=3):
        """Renderizar HUD"""
        # Puntuación
        self.render_score(screen, score)
        
        # Tiempo restante
        self.render_timer(screen, time_remaining)
        
        # Progreso de faros
        self.render_lighthouse_progress(screen, lighthouses_active, total_lighthouses)
        
        # Vidas del jugador
        self.render_lives(screen, lives)
        
        # Efectos de advertencia si queda poco tiempo
        if time_remaining < 30:
            self.render_time_warning(screen, time_remaining)
    
    def render_score(self, screen, score):
        """Renderizar puntuación"""
        score_text = f"PUNTUACIÓN: {score:,}"
        score_surface = self.font_medium.render(score_text, True, COLORS['WHITE'])
        screen.blit(score_surface, self.score_pos)
        
        # Efecto de brillo para puntuación alta
        if score > 0:
            glow_surface = self.font_medium.render(score_text, True, COLORS['NEON_BLUE'])
            # Renderizar con offset para efecto de brillo
            for offset in [(-1, -1), (-1, 1), (1, -1), (1, 1)]:
                glow_pos = (self.score_pos[0] + offset[0], self.score_pos[1] + offset[1])
                glow_surface.set_alpha(50)
                screen.blit(glow_surface, glow_pos)
    
    def render_timer(self, screen, time_remaining):
        """Renderizar temporizador"""
        minutes = int(time_remaining // 60)
        seconds = int(time_remaining % 60)
        time_text = f"{minutes:02d}:{seconds:02d}"
        
        # Color basado en tiempo restante
        if time_remaining < 30:
            color = COLORS['NEON_PURPLE']  # Crítico
        elif time_remaining < 60:
            color = (255, 255, 0)  # Advertencia (amarillo)
        else:
            color = COLORS['WHITE']  # Normal
        
        time_surface = self.font_large.render(time_text, True, color)
        time_rect = time_surface.get_rect(center=self.timer_pos)
        screen.blit(time_surface, time_rect)
        
        # Efecto de pulso para tiempo crítico
        if time_remaining < 10:
            import math
            pulse_scale = 1 + 0.2 * abs(math.sin(pygame.time.get_ticks() * 0.01))
            scaled_surface = pygame.transform.scale(time_surface, 
                                                  (int(time_rect.width * pulse_scale),
                                                   int(time_rect.height * pulse_scale)))
            scaled_rect = scaled_surface.get_rect(center=self.timer_pos)
            screen.blit(scaled_surface, scaled_rect)
    
    def render_lighthouse_progress(self, screen, active, total):
        """Renderizar progreso de faros"""
        progress_text = f"FAROS: {active}/{total}"
        progress_surface = self.font_medium.render(progress_text, True, COLORS['WHITE'])
        progress_rect = progress_surface.get_rect(topright=(SCREEN_WIDTH - 20, 20))
        screen.blit(progress_surface, progress_rect)
        
        # Barra de progreso visual
        bar_width = 150
        bar_height = 20
        bar_x = SCREEN_WIDTH - bar_width - 20
        bar_y = 60
        
        # Fondo de la barra
        pygame.draw.rect(screen, COLORS['DARK_GRAY'], 
                        (bar_x, bar_y, bar_width, bar_height))
        
        # Progreso
        if total > 0:
            progress_width = int((active / total) * bar_width)
            progress_color = COLORS['NEON_BLUE'] if active < total else COLORS['NEON_PURPLE']
            pygame.draw.rect(screen, progress_color,
                           (bar_x, bar_y, progress_width, bar_height))
        
        # Borde de la barra
        pygame.draw.rect(screen, COLORS['WHITE'], 
                        (bar_x, bar_y, bar_width, bar_height), 2)
        
        # Iconos de faros individuales
        icon_size = 16
        icon_spacing = 20
        start_x = bar_x
        start_y = bar_y + bar_height + 10
        
        for i in range(total):
            icon_x = start_x + i * icon_spacing
            icon_color = COLORS['NEON_BLUE'] if i < active else COLORS['GRAY']
            
            # Dibujar icono de faro simple
            pygame.draw.circle(screen, icon_color, (icon_x + icon_size//2, start_y + icon_size//2), icon_size//2)
            if i < active:
                # Efecto de brillo para faros activos
                pygame.draw.circle(screen, COLORS['WHITE'], 
                                 (icon_x + icon_size//2, start_y + icon_size//2), icon_size//4)
    
    def render_lives(self, screen, lives):
        """Renderizar vidas del jugador"""
        lives_text = "VIDAS:"
        text_surface = self.font_medium.render(lives_text, True, COLORS['WHITE'])
        text_x = SCREEN_WIDTH - 150
        text_y = 80
        screen.blit(text_surface, (text_x, text_y))
        
        # Dibujar corazones o iconos de vida
        heart_size = 20
        heart_spacing = 25
        start_x = text_x
        start_y = text_y + 30
        
        for i in range(3):  # Máximo 3 vidas
            heart_x = start_x + i * heart_spacing
            heart_y = start_y
            
            if i < lives:
                # Vida disponible - corazón rojo brillante
                heart_color = COLORS['NEON_PURPLE']
                pygame.draw.circle(screen, heart_color, 
                                 (heart_x + heart_size//2, heart_y + heart_size//2), heart_size//2)
                # Efecto de brillo
                pygame.draw.circle(screen, COLORS['WHITE'], 
                                 (heart_x + heart_size//2, heart_y + heart_size//2), heart_size//4)
            else:
                # Vida perdida - corazón gris
                heart_color = COLORS['DARK_GRAY']
                pygame.draw.circle(screen, heart_color, 
                                 (heart_x + heart_size//2, heart_y + heart_size//2), heart_size//2, 2)
    
    def render_time_warning(self, screen, time_remaining):
        """Renderizar advertencia de tiempo"""
        if time_remaining < 10:
            # Parpadeo de pantalla
            import math
            flash_alpha = int(50 * abs(math.sin(pygame.time.get_ticks() * 0.02)))
            flash_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            flash_surface.fill((*COLORS['NEON_PURPLE'], flash_alpha))
            screen.blit(flash_surface, (0, 0))
            
            # Texto de advertencia
            warning_text = "¡TIEMPO AGOTÁNDOSE!"
            warning_surface = self.font_large.render(warning_text, True, COLORS['NEON_PURPLE'])
            warning_rect = warning_surface.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 - 100))
            screen.blit(warning_surface, warning_rect)
        
        elif time_remaining < 30:
            # Advertencia sutil
            warning_text = "Tiempo limitado"
            warning_surface = self.font_medium.render(warning_text, True, (255, 255, 0))
            warning_rect = warning_surface.get_rect(center=(SCREEN_WIDTH//2, 100))
            screen.blit(warning_surface, warning_rect)
    
    def render_powerup_indicator(self, screen, player):
        """Renderizar indicadores de power-ups activos"""
        indicator_y = SCREEN_HEIGHT - 80
        indicator_x = 20
        
        # Speed boost
        if hasattr(player, 'speed_boost_timer') and player.speed_boost_timer > 0:
            self.render_powerup_icon(screen, 'VELOCIDAD', COLORS['NEON_BLUE'], 
                                   indicator_x, indicator_y, player.speed_boost_timer)
            indicator_x += 120
        
        # Invincibilidad
        if hasattr(player, 'invincible_timer') and player.invincible_timer > 0:
            self.render_powerup_icon(screen, 'INVENCIBLE', COLORS['NEON_PURPLE'], 
                                   indicator_x, indicator_y, player.invincible_timer)
            indicator_x += 120
        
        # Time slow
        if hasattr(player, 'time_slow_active') and player.time_slow_active:
            self.render_powerup_icon(screen, 'TIEMPO LENTO', COLORS['WHITE'], 
                                   indicator_x, indicator_y, 5.0)
    
    def render_powerup_icon(self, screen, name, color, x, y, time_remaining):
        """Renderizar icono de power-up individual"""
        # Fondo
        bg_rect = pygame.Rect(x, y, 110, 40)
        pygame.draw.rect(screen, COLORS['BLACK'], bg_rect)
        pygame.draw.rect(screen, color, bg_rect, 2)
        
        # Nombre del power-up
        name_surface = self.font_small.render(name, True, color)
        name_rect = name_surface.get_rect(center=(x + 55, y + 15))
        screen.blit(name_surface, name_rect)
        
        # Barra de tiempo restante
        bar_width = 100
        bar_height = 6
        bar_x = x + 5
        bar_y = y + 30
        
        # Fondo de la barra
        pygame.draw.rect(screen, COLORS['DARK_GRAY'], 
                        (bar_x, bar_y, bar_width, bar_height))
        
        # Progreso (asumiendo duración máxima de 5 segundos)
        progress = min(1.0, time_remaining / 5.0)
        progress_width = int(progress * bar_width)
        pygame.draw.rect(screen, color, (bar_x, bar_y, progress_width, bar_height))
    
    def render_level_transition(self, screen, level_name, level_description):
        """Renderizar transición entre niveles"""
        # Fondo semi-transparente
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        screen.blit(overlay, (0, 0))
        
        # Título del nivel
        title_surface = self.font_large.render(level_name, True, COLORS['NEON_BLUE'])
        title_rect = title_surface.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 - 50))
        screen.blit(title_surface, title_rect)
        
        # Descripción
        desc_surface = self.font_medium.render(level_description, True, COLORS['WHITE'])
        desc_rect = desc_surface.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 20))
        screen.blit(desc_surface, desc_rect)
        
        # Instrucción
        instruction = "Presiona ENTER para continuar"
        instruction_surface = self.font_small.render(instruction, True, COLORS['GRAY'])
        instruction_rect = instruction_surface.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 80))
        screen.blit(instruction_surface, instruction_rect)
