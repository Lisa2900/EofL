"""
Estado de Opciones
"""

import pygame
from src.states.base_state import GameState
from src.config import *

class OptionsState(GameState):
    def __init__(self, game):
        super().__init__(game)
        self.font_title = pygame.font.Font(None, 72)
        self.font_option = pygame.font.Font(None, 48)
        self.font_text = pygame.font.Font(None, 32)
        
        self.options = [
            "Volumen Música",
            "Volumen Efectos",
            "Pantalla Completa",
            "Volver"
        ]
        
        self.selected_option = 0
        self.adjusting = False  # Si estamos ajustando un valor
        
        # Valores de configuración
        self.music_volume = self.game.audio_manager.music_volume
        self.sound_volume = self.game.audio_manager.sound_volume
        self.fullscreen = False
    
    def enter(self):
        """Inicializar estado de opciones"""
        # Cargar configuración actual
        self.music_volume = self.game.audio_manager.music_volume
        self.sound_volume = self.game.audio_manager.sound_volume
    
    def handle_event(self, event):
        """Manejar eventos de opciones"""
        if event.type == pygame.KEYDOWN:
            if not self.adjusting:
                # Navegación normal
                if event.key in CONTROLS['JUMP'] or event.key == pygame.K_DOWN:
                    self.selected_option = (self.selected_option + 1) % len(self.options)
                    self.game.audio_manager.play_sound('menu_move')
                
                elif event.key == pygame.K_UP:
                    self.selected_option = (self.selected_option - 1) % len(self.options)
                    self.game.audio_manager.play_sound('menu_move')
                
                elif event.key in CONTROLS['ACTIVATE']:
                    self.select_option()
                
                elif event.key in CONTROLS['PAUSE']:
                    # Volver al menú
                    self.save_settings()
                    self.game.change_state(GAME_STATES['MENU'])
            
            else:
                # Ajustando valores
                if event.key == pygame.K_LEFT:
                    self.adjust_value(-0.1)
                elif event.key == pygame.K_RIGHT:
                    self.adjust_value(0.1)
                elif event.key in CONTROLS['ACTIVATE'] or event.key in CONTROLS['PAUSE']:
                    self.adjusting = False
    
    def select_option(self):
        """Seleccionar opción"""
        if self.selected_option == 0:  # Volumen Música
            self.adjusting = True
        elif self.selected_option == 1:  # Volumen Efectos
            self.adjusting = True
        elif self.selected_option == 2:  # Pantalla Completa
            self.toggle_fullscreen()
        elif self.selected_option == 3:  # Volver
            self.save_settings()
            self.game.change_state(GAME_STATES['MENU'])
    
    def adjust_value(self, delta):
        """Ajustar valor de la opción seleccionada"""
        if self.selected_option == 0:  # Volumen Música
            self.music_volume = max(0.0, min(1.0, self.music_volume + delta))
            self.game.audio_manager.set_music_volume(self.music_volume)
        elif self.selected_option == 1:  # Volumen Efectos
            self.sound_volume = max(0.0, min(1.0, self.sound_volume + delta))
            self.game.audio_manager.set_sound_volume(self.sound_volume)
            # Reproducir sonido para probar el volumen
            self.game.audio_manager.play_sound('menu_move')
    
    def toggle_fullscreen(self):
        """Alternar pantalla completa"""
        self.fullscreen = not self.fullscreen
        if self.fullscreen:
            self.game.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.FULLSCREEN)
        else:
            self.game.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.game.audio_manager.play_sound('menu_select')
    
    def save_settings(self):
        """Guardar configuración"""
        # Aquí se podría guardar la configuración en un archivo
        # Por simplicidad, solo aplicamos los cambios
        pass
    
    def update(self, dt):
        """Actualizar estado de opciones"""
        pass
    
    def render(self, screen):
        """Renderizar opciones"""
        # Fondo negro
        screen.fill(COLORS['BLACK'])
        
        # Título
        title_text = self.font_title.render("OPCIONES", True, COLORS['NEON_BLUE'])
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, 100))
        screen.blit(title_text, title_rect)
        
        # Opciones
        option_start_y = 250
        option_spacing = 80
        
        for i, option in enumerate(self.options):
            y_pos = option_start_y + i * option_spacing
            
            # Color de la opción
            if i == self.selected_option:
                if self.adjusting and i < 2:  # Si estamos ajustando volumen
                    color = COLORS['NEON_PURPLE']
                else:
                    color = COLORS['NEON_BLUE']
            else:
                color = COLORS['WHITE']
            
            # Renderizar nombre de la opción
            option_text = self.font_option.render(option, True, color)
            option_rect = option_text.get_rect(center=(SCREEN_WIDTH // 2 - 100, y_pos))
            screen.blit(option_text, option_rect)
            
            # Renderizar valor/estado de la opción
            self.render_option_value(screen, i, y_pos)
        
        # Instrucciones
        instructions = []
        if self.adjusting:
            instructions = [
                "Usa ←/→ para ajustar",
                "Presiona ENTER para confirmar"
            ]
        else:
            instructions = [
                "Usa ↑/↓ para navegar",
                "Presiona ENTER para seleccionar",
                "Presiona ESC para volver"
            ]
        
        for i, instruction in enumerate(instructions):
            instruction_surface = self.font_text.render(instruction, True, COLORS['GRAY'])
            instruction_rect = instruction_surface.get_rect(center=(SCREEN_WIDTH // 2, 600 + i * 35))
            screen.blit(instruction_surface, instruction_rect)
    
    def render_option_value(self, screen, option_index, y_pos):
        """Renderizar valor de una opción específica"""
        value_x = SCREEN_WIDTH // 2 + 100
        
        if option_index == 0:  # Volumen Música
            self.render_volume_bar(screen, self.music_volume, value_x, y_pos)
        elif option_index == 1:  # Volumen Efectos
            self.render_volume_bar(screen, self.sound_volume, value_x, y_pos)
        elif option_index == 2:  # Pantalla Completa
            value_text = "SÍ" if self.fullscreen else "NO"
            color = COLORS['NEON_GREEN'] if self.fullscreen else COLORS['WHITE']
            value_surface = self.font_option.render(value_text, True, color)
            value_rect = value_surface.get_rect(center=(value_x, y_pos))
            screen.blit(value_surface, value_rect)
    
    def render_volume_bar(self, screen, volume, x, y):
        """Renderizar barra de volumen"""
        bar_width = 200
        bar_height = 20
        bar_x = x - bar_width // 2
        bar_y = y - bar_height // 2
        
        # Fondo de la barra
        pygame.draw.rect(screen, COLORS['DARK_GRAY'], 
                        (bar_x, bar_y, bar_width, bar_height))
        
        # Progreso del volumen
        progress_width = int(volume * bar_width)
        if volume > 0:
            pygame.draw.rect(screen, COLORS['NEON_BLUE'],
                           (bar_x, bar_y, progress_width, bar_height))
        
        # Borde de la barra
        pygame.draw.rect(screen, COLORS['WHITE'], 
                        (bar_x, bar_y, bar_width, bar_height), 2)
        
        # Texto del porcentaje
        percentage_text = f"{int(volume * 100)}%"
        percentage_surface = self.font_text.render(percentage_text, True, COLORS['WHITE'])
        percentage_rect = percentage_surface.get_rect(center=(x, y + 35))
        screen.blit(percentage_surface, percentage_rect)
