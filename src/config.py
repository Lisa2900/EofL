"""
Configuración global del juego
"""

import pygame

# Configuración de pantalla
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
FPS = 60

# Colores (paleta minimalista)
COLORS = {
    'BLACK': (0, 0, 0),
    'WHITE': (255, 255, 255),
    'BLUE': (0, 150, 255),
    'PURPLE': (150, 0, 255),
    'NEON_BLUE': (0, 255, 255),
    'NEON_PURPLE': (255, 0, 255),
    'GRAY': (128, 128, 128),
    'DARK_GRAY': (64, 64, 64)
}

# Configuración del jugador
PLAYER_WIDTH = 32
PLAYER_HEIGHT = 48
PLAYER_SPEED = 300
JUMP_STRENGTH = -650  # Aumentado para poder alcanzar plataformas más altas
GRAVITY = 1500

# Configuración de faros
LIGHTHOUSE_WIDTH = 64
LIGHTHOUSE_HEIGHT = 96
LIGHT_RADIUS = 200

# Configuración de plataformas
PLATFORM_WIDTH = 128
PLATFORM_HEIGHT = 32

# Configuración de power-ups
POWERUP_WIDTH = 24
POWERUP_HEIGHT = 24
SPEED_BOOST_MULTIPLIER = 1.5
INVINCIBILITY_DURATION = 3.0
TIME_SLOW_DURATION = 5.0
SUPER_JUMP_MULTIPLIER = 2.0
SUPER_JUMP_DURATION = 8.0

# Configuración de cartas de historia
CARD_WIDTH = 300
CARD_HEIGHT = 200
CARD_DISPLAY_TIME = 5.0

# Configuración de nivel
LEVEL_TIME_LIMIT = 240  # 4 minutos por nivel
DARKNESS_SPREAD_RATE = 50  # píxeles por segundo
PLAYER_LIVES = 3  # Número de vidas del jugador

# Puntuación
POINTS_PER_LIGHTHOUSE = 100
POINTS_PER_SECOND_REMAINING = 10
COMBO_MULTIPLIER = 1.2

# Tipos de power-ups
POWERUP_TYPES = {
    'SPEED_BOOST': 'speed',
    'INVINCIBILITY': 'invincible',
    'TIME_SLOW': 'time_slow',
    'SUPER_JUMP': 'super_jump'
}

# Controles
CONTROLS = {
    'LEFT': [pygame.K_LEFT, pygame.K_a],
    'RIGHT': [pygame.K_RIGHT, pygame.K_d],
    'JUMP': [pygame.K_UP, pygame.K_w, pygame.K_SPACE],
    'ACTIVATE': [pygame.K_e, pygame.K_RETURN],
    'PAUSE': [pygame.K_ESCAPE]
}

# Estados del juego
GAME_STATES = {
    'MENU': 'menu',
    'PLAYING': 'playing',
    'PAUSED': 'paused',
    'GAME_OVER': 'game_over',
    'VICTORY': 'victory',
    'OPTIONS': 'options',
    'CREDITS': 'credits',
    'LIFE_LOST': 'life_lost'
}
