"""
Estado principal del juego - donde ocurre la acción
"""

import pygame
import math
from src.states.base_state import GameState
from src.config import *
from src.entities.player import Player
from src.entities.lighthouse import Lighthouse
from src.entities.platform import Platform
from src.entities.powerup import PowerUp
from src.level_manager import LevelManager
from src.ui.hud import HUD
from src.ui.story_card import StoryManager

class PlayingState(GameState):
    def __init__(self, game):
        super().__init__(game)
        
        # Entidades del juego
        self.player = Player(100, 500)
        self.lighthouses = pygame.sprite.Group()
        self.platforms = pygame.sprite.Group()
        self.powerups = pygame.sprite.Group()
        self.visible_platforms = pygame.sprite.Group()
        
        # Gestión de nivel
        self.level_manager = LevelManager()
        self.current_level_data = None
        
        # HUD
        self.hud = HUD()
        
        # Sistema de historia
        self.story_manager = StoryManager()
        
        # Cámara
        self.camera_x = 0
        self.camera_y = 0
        
        # Tiempo y oscuridad
        self.level_timer = LEVEL_TIME_LIMIT
        self.darkness_areas = []
        
        # Estado del nivel
        self.level_complete = False
        self.player_dead = False
        
        # Efectos visuales
        self.screen_shake = 0
        self.flash_timer = 0
        
    def enter(self):
        """Inicializar estado de juego"""
        self.load_current_level()
        self.game.audio_manager.play_music(f'level{self.game.current_level}')
        
    def load_current_level(self):
        """Cargar el nivel actual"""
        self.current_level_data = self.level_manager.load_level(self.game.current_level)
        
        if self.current_level_data:
            # Limpiar grupos
            self.lighthouses.empty()
            self.platforms.empty()
            self.powerups.empty()
            self.visible_platforms.empty()
            
            # Cargar entidades del nivel
            self.load_level_entities()
            
            # Mostrar carta de historia del nivel
            self.story_manager.show_card(self.game.current_level)
            
            # Reiniciar timer
            self.level_timer = LEVEL_TIME_LIMIT
            
            # Posicionar jugador
            if 'player_start' in self.current_level_data:
                start_pos = self.current_level_data['player_start']
                self.player.rect.x = start_pos[0]
                self.player.rect.y = start_pos[1]
    
    def load_level_entities(self):
        """Cargar entidades del nivel desde los datos"""
        if not self.current_level_data:
            return
        
        # Cargar faros
        for lighthouse_data in self.current_level_data.get('lighthouses', []):
            lighthouse = Lighthouse(lighthouse_data['x'], lighthouse_data['y'])
            self.lighthouses.add(lighthouse)
        
        # Cargar plataformas
        for platform_data in self.current_level_data.get('platforms', []):
            platform = Platform(platform_data['x'], platform_data['y'], 
                               platform_data.get('width', PLATFORM_WIDTH),
                               platform_data.get('height', PLATFORM_HEIGHT))
            if platform_data.get('visible', False):
                platform.visible = True
                self.visible_platforms.add(platform)
            self.platforms.add(platform)
        
        # Cargar power-ups
        for powerup_data in self.current_level_data.get('powerups', []):
            powerup = PowerUp(powerup_data['x'], powerup_data['y'], powerup_data['type'])
            self.powerups.add(powerup)
    
    def handle_event(self, event):
        """Manejar eventos del estado de juego"""
        if event.type == pygame.KEYDOWN:
            if event.key in CONTROLS['PAUSE']:
                self.game.change_state(GAME_STATES['PAUSED'])
            
            elif event.key in CONTROLS['ACTIVATE']:
                self.activate_nearest_lighthouse()
    
    def activate_nearest_lighthouse(self):
        """Activar el faro más cercano al jugador"""
        player_center = self.player.rect.center
        nearest_lighthouse = None
        min_distance = float('inf')
        
        for lighthouse in self.lighthouses:
            distance = math.sqrt((lighthouse.rect.centerx - player_center[0])**2 + 
                               (lighthouse.rect.centery - player_center[1])**2)
            
            if distance < min_distance and distance <= LIGHT_RADIUS:
                min_distance = distance
                nearest_lighthouse = lighthouse
        
        if nearest_lighthouse and not nearest_lighthouse.is_active:
            nearest_lighthouse.activate()
            self.reveal_platforms_near_lighthouse(nearest_lighthouse)
            self.game.add_score(POINTS_PER_LIGHTHOUSE)
            self.game.audio_manager.play_sound('lighthouse_on')
    
    def reveal_platforms_near_lighthouse(self, lighthouse):
        """Revelar plataformas cerca del faro activado"""
        lighthouse_center = lighthouse.rect.center
        
        for platform in self.platforms:
            distance = math.sqrt((platform.rect.centerx - lighthouse_center[0])**2 + 
                               (platform.rect.centery - lighthouse_center[1])**2)
            
            if distance <= LIGHT_RADIUS and not platform.visible:
                platform.reveal()
                self.visible_platforms.add(platform)
    
    def update(self, dt):
        """Actualizar lógica del juego"""
        # Actualizar sistema de historia (no interfiere con el juego)
        self.story_manager.update(dt)
        
        if self.player_dead or self.level_complete:
            return
        
        # Actualizar timer
        self.level_timer -= dt
        if self.level_timer <= 0:
            # Tiempo agotado - manejar muerte del jugador
            self.handle_player_death()
            return
        
        # Obtener input del jugador
        keys = pygame.key.get_pressed()
        
        # Actualizar jugador
        self.player.update(dt, keys, self.visible_platforms)
        
        # Actualizar cámara
        self.update_camera()
        
        # Actualizar entidades
        self.lighthouses.update(dt)
        self.platforms.update(dt)
        self.powerups.update(dt)
        
        # Verificar colisiones con power-ups
        self.check_powerup_collisions()
        
        # Verificar si el jugador cayó del mapa
        self.check_player_death()
        
        # Verificar si el jugador cayó en la oscuridad
        self.check_darkness_collision()
        
        # Verificar condición de victoria
        self.check_victory_condition()
        
        # Actualizar efectos visuales
        self.update_visual_effects(dt)
    
    def update_camera(self):
        """Actualizar posición de la cámara"""
        # Seguir al jugador con suavizado
        target_x = self.player.rect.centerx - SCREEN_WIDTH // 2
        target_y = self.player.rect.centery - SCREEN_HEIGHT // 2
        
        # Suavizado de cámara
        self.camera_x += (target_x - self.camera_x) * 0.1
        self.camera_y += (target_y - self.camera_y) * 0.1
        
        # Agregar screen shake si existe
        if self.screen_shake > 0:
            import random
            self.camera_x += random.randint(-int(self.screen_shake), int(self.screen_shake))
            self.camera_y += random.randint(-int(self.screen_shake), int(self.screen_shake))
            self.screen_shake *= 0.9
    
    def check_powerup_collisions(self):
        """Verificar colisiones con power-ups"""
        collected_powerups = pygame.sprite.spritecollide(self.player, self.powerups, True)
        
        for powerup in collected_powerups:
            self.player.apply_powerup(powerup.powerup_type)
            self.game.audio_manager.play_sound('powerup')
            self.game.add_score(50)
    
    def check_player_death(self):
        """Verificar si el jugador ha muerto"""
        # Verificar si el jugador cayó del mapa (por debajo de la pantalla)
        if self.player.rect.y > SCREEN_HEIGHT + 200:
            self.handle_player_death()
    
    def handle_player_death(self):
        """Manejar la muerte del jugador"""
        # Perder una vida (el método lose_life maneja la transición de estado)
        self.game.lose_life()
    
    def check_darkness_collision(self):
        """Verificar si el jugador cayó en la oscuridad"""
        # Implementación adicional de colisión con oscuridad (si se implementa en el futuro)
        pass
    
    def check_victory_condition(self):
        """Verificar si se completó el nivel"""
        # Verificar si todos los faros están activados
        all_lighthouses_active = all(lighthouse.is_active for lighthouse in self.lighthouses)
        
        if all_lighthouses_active:
            self.level_complete = True
            bonus_points = int(self.level_timer * POINTS_PER_SECOND_REMAINING)
            self.game.add_score(bonus_points)
            
            # Avanzar al siguiente nivel o mostrar victoria
            self.game.current_level += 1
            if self.game.current_level > self.game.total_levels:
                self.game.change_state(GAME_STATES['VICTORY'])
            else:
                # Cargar siguiente nivel
                self.level_complete = False
                self.load_current_level()
    
    def update_visual_effects(self, dt):
        """Actualizar efectos visuales"""
        if self.flash_timer > 0:
            self.flash_timer -= dt
    
    def render(self, screen):
        """Renderizar el estado de juego"""
        # Limpiar pantalla
        screen.fill(COLORS['BLACK'])
        
        # Calcular offset de cámara
        camera_offset_x = -self.camera_x
        camera_offset_y = -self.camera_y
        
        # Renderizar plataformas visibles
        for platform in self.visible_platforms:
            platform.render(screen, camera_offset_x, camera_offset_y)
        
        # Renderizar faros
        for lighthouse in self.lighthouses:
            lighthouse.render(screen, camera_offset_x, camera_offset_y)
        
        # Renderizar power-ups
        for powerup in self.powerups:
            powerup.render(screen, camera_offset_x, camera_offset_y)
        
        # Renderizar jugador
        self.player.render(screen, camera_offset_x, camera_offset_y)
        
        # Renderizar efectos de luz
        self.render_light_effects(screen, camera_offset_x, camera_offset_y)
        
        # Renderizar HUD
        self.hud.render(screen, self.game.score, self.level_timer, 
                       sum(1 for lighthouse in self.lighthouses if lighthouse.is_active),
                       len(self.lighthouses), self.game.lives)
        
        # Efecto de flash si existe
        if self.flash_timer > 0:
            flash_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
            flash_surface.fill(COLORS['WHITE'])
            flash_surface.set_alpha(int(self.flash_timer * 255))
            screen.blit(flash_surface, (0, 0))
        
        # Renderizar cartas de historia (siempre en primer plano)
        self.story_manager.draw(screen)
    
    def render_light_effects(self, screen, offset_x, offset_y):
        """Renderizar efectos de luz de los faros"""
        for lighthouse in self.lighthouses:
            if lighthouse.is_active:
                # Crear superficie para el efecto de luz
                light_surface = pygame.Surface((LIGHT_RADIUS * 2, LIGHT_RADIUS * 2), pygame.SRCALPHA)
                
                # Dibujar gradiente circular
                for radius in range(LIGHT_RADIUS, 0, -5):
                    alpha = int(30 * (LIGHT_RADIUS - radius) / LIGHT_RADIUS)
                    color = (*COLORS['NEON_BLUE'], alpha)
                    pygame.draw.circle(light_surface, color, (LIGHT_RADIUS, LIGHT_RADIUS), radius)
                
                # Posicionar en la pantalla
                light_x = lighthouse.rect.centerx - LIGHT_RADIUS + offset_x
                light_y = lighthouse.rect.centery - LIGHT_RADIUS + offset_y
                screen.blit(light_surface, (light_x, light_y), special_flags=pygame.BLEND_ADD)
