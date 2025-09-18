"""
Gestor de niveles - carga y maneja los datos de los niveles
"""

import json
import os

class LevelManager:
    def __init__(self):
        """Inicializar gestor de niveles"""
        self.levels_path = 'levels'
        self.current_level = 1
        
        # Crear niveles si no existen
        self.create_default_levels()
    
    def load_level(self, level_number):
        """Cargar datos de un nivel específico"""
        level_file = os.path.join(self.levels_path, f'level_{level_number}.json')
        
        if os.path.exists(level_file):
            try:
                with open(level_file, 'r') as f:
                    return json.load(f)
            except (json.JSONDecodeError, IOError):
                # Si hay error, crear nivel por defecto
                return self.create_default_level_data(level_number)
        else:
            # Crear nivel por defecto
            return self.create_default_level_data(level_number)
    
    def create_default_levels(self):
        """Crear niveles por defecto si no existen"""
        if not os.path.exists(self.levels_path):
            os.makedirs(self.levels_path)
        
        # Crear niveles 1-7 (tutorial + 6 niveles)
        for i in range(1, 8):
            level_file = os.path.join(self.levels_path, f'level_{i}.json')
            if not os.path.exists(level_file):
                level_data = self.create_default_level_data(i)
                self.save_level(i, level_data)
    
    def create_default_level_data(self, level_number):
        """Crear datos por defecto para un nivel"""
        if level_number == 1:  # Tutorial
            return self.create_tutorial_level()
        elif level_number == 2:  # Nivel básico
            return self.create_basic_level()
        elif level_number == 3:  # Nivel con saltos
            return self.create_jumping_level()
        elif level_number == 4:  # Nivel con power-ups
            return self.create_powerup_level()
        elif level_number == 5:  # Nivel complejo
            return self.create_complex_level()
        elif level_number == 6:  # Nivel de velocidad
            return self.create_speed_level()
        elif level_number == 7:  # Nivel final
            return self.create_final_level()
        else:
            return self.create_basic_level()
    
    def create_tutorial_level(self):
        """Crear nivel tutorial"""
        return {
            'name': 'Tutorial',
            'description': 'Aprende los controles básicos',
            'player_start': [100, 500],
            'lighthouses': [
                {'x': 300, 'y': 400},
                {'x': 600, 'y': 300}
            ],
            'platforms': [
                {'x': 0, 'y': 600, 'width': 200, 'height': 32, 'visible': True},
                {'x': 250, 'y': 500, 'width': 128, 'height': 32, 'visible': False},
                {'x': 450, 'y': 400, 'width': 128, 'height': 32, 'visible': False},
                {'x': 650, 'y': 350, 'width': 200, 'height': 32, 'visible': True}
            ],
            'powerups': []
        }
    
    def create_basic_level(self):
        """Crear nivel básico"""
        return {
            'name': 'Primeras Luces',
            'description': 'Enciende los faros para revelar el camino',
            'player_start': [50, 500],
            'lighthouses': [
                {'x': 200, 'y': 450},
                {'x': 500, 'y': 350},
                {'x': 800, 'y': 250}
            ],
            'platforms': [
                {'x': 0, 'y': 600, 'width': 150, 'height': 32, 'visible': True},
                {'x': 180, 'y': 550, 'width': 100, 'height': 32, 'visible': False},
                {'x': 320, 'y': 480, 'width': 120, 'height': 32, 'visible': False},
                {'x': 480, 'y': 400, 'width': 100, 'height': 32, 'visible': False},
                {'x': 620, 'y': 320, 'width': 120, 'height': 32, 'visible': False},
                {'x': 780, 'y': 300, 'width': 100, 'height': 32, 'visible': True}
            ],
            'powerups': [
                {'x': 400, 'y': 450, 'type': 'speed'}
            ]
        }
    
    def create_jumping_level(self):
        """Crear nivel con énfasis en saltos"""
        return {
            'name': 'Saltos de Fe',
            'description': 'Confía en la luz para guiar tus saltos',
            'player_start': [50, 550],
            'lighthouses': [
                {'x': 250, 'y': 400},
                {'x': 600, 'y': 200},
                {'x': 950, 'y': 350}
            ],
            'platforms': [
                {'x': 0, 'y': 600, 'width': 120, 'height': 32, 'visible': True},
                {'x': 200, 'y': 500, 'width': 80, 'height': 32, 'visible': False},
                {'x': 350, 'y': 450, 'width': 80, 'height': 32, 'visible': False},
                {'x': 500, 'y': 320, 'width': 100, 'height': 32, 'visible': False},
                {'x': 650, 'y': 250, 'width': 80, 'height': 32, 'visible': False},
                {'x': 800, 'y': 380, 'width': 100, 'height': 32, 'visible': False},
                {'x': 950, 'y': 400, 'width': 150, 'height': 32, 'visible': True}
            ],
            'powerups': [
                {'x': 350, 'y': 400, 'type': 'speed'},
                {'x': 750, 'y': 330, 'type': 'invincible'}
            ]
        }
    
    def create_powerup_level(self):
        """Crear nivel con muchos power-ups"""
        return {
            'name': 'Poder Luminoso',
            'description': 'Usa los power-ups sabiamente',
            'player_start': [50, 500],
            'lighthouses': [
                {'x': 300, 'y': 350},
                {'x': 700, 'y': 200},
                {'x': 1100, 'y': 400}
            ],
            'platforms': [
                {'x': 0, 'y': 550, 'width': 120, 'height': 32, 'visible': True},
                {'x': 200, 'y': 450, 'width': 100, 'height': 32, 'visible': False},
                {'x': 380, 'y': 400, 'width': 120, 'height': 32, 'visible': False},
                {'x': 580, 'y': 300, 'width': 100, 'height': 32, 'visible': False},
                {'x': 750, 'y': 250, 'width': 120, 'height': 32, 'visible': False},
                {'x': 920, 'y': 350, 'width': 100, 'height': 32, 'visible': False},
                {'x': 1080, 'y': 450, 'width': 150, 'height': 32, 'visible': True}
            ],
            'powerups': [
                {'x': 250, 'y': 400, 'type': 'speed'},
                {'x': 450, 'y': 350, 'type': 'invincible'},
                {'x': 630, 'y': 250, 'type': 'time_slow'},
                {'x': 850, 'y': 300, 'type': 'speed'},
                {'x': 1000, 'y': 300, 'type': 'invincible'}
            ]
        }
    
    def create_complex_level(self):
        """Crear nivel complejo"""
        return {
            'name': 'Laberinto de Sombras',
            'description': 'Navega por un camino complejo',
            'player_start': [50, 450],
            'lighthouses': [
                {'x': 200, 'y': 300},
                {'x': 500, 'y': 150},
                {'x': 800, 'y': 400},
                {'x': 1200, 'y': 250}
            ],
            'platforms': [
                {'x': 0, 'y': 500, 'width': 100, 'height': 32, 'visible': True},
                {'x': 150, 'y': 400, 'width': 80, 'height': 32, 'visible': False},
                {'x': 280, 'y': 350, 'width': 100, 'height': 32, 'visible': False},
                {'x': 420, 'y': 250, 'width': 80, 'height': 32, 'visible': False},
                {'x': 550, 'y': 200, 'width': 100, 'height': 32, 'visible': False},
                {'x': 700, 'y': 300, 'width': 80, 'height': 32, 'visible': False},
                {'x': 850, 'y': 450, 'width': 120, 'height': 32, 'visible': False},
                {'x': 1000, 'y': 350, 'width': 100, 'height': 32, 'visible': False},
                {'x': 1150, 'y': 300, 'width': 150, 'height': 32, 'visible': True}
            ],
            'powerups': [
                {'x': 320, 'y': 300, 'type': 'invincible'},
                {'x': 580, 'y': 150, 'type': 'speed'},
                {'x': 1050, 'y': 300, 'type': 'time_slow'}
            ]
        }
    
    def create_speed_level(self):
        """Crear nivel de velocidad"""
        return {
            'name': 'Carrera Contra el Tiempo',
            'description': 'Velocidad y precisión son clave',
            'player_start': [50, 500],
            'lighthouses': [
                {'x': 300, 'y': 400},
                {'x': 600, 'y': 300},
                {'x': 900, 'y': 200},
                {'x': 1200, 'y': 350}
            ],
            'platforms': [
                {'x': 0, 'y': 550, 'width': 100, 'height': 32, 'visible': True},
                {'x': 180, 'y': 480, 'width': 60, 'height': 32, 'visible': False},
                {'x': 280, 'y': 450, 'width': 80, 'height': 32, 'visible': False},
                {'x': 400, 'y': 380, 'width': 60, 'height': 32, 'visible': False},
                {'x': 520, 'y': 350, 'width': 80, 'height': 32, 'visible': False},
                {'x': 680, 'y': 280, 'width': 60, 'height': 32, 'visible': False},
                {'x': 800, 'y': 250, 'width': 80, 'height': 32, 'visible': False},
                {'x': 920, 'y': 320, 'width': 60, 'height': 32, 'visible': False},
                {'x': 1100, 'y': 400, 'width': 150, 'height': 32, 'visible': True}
            ],
            'powerups': [
                {'x': 220, 'y': 430, 'type': 'speed'},
                {'x': 560, 'y': 300, 'type': 'speed'},
                {'x': 840, 'y': 200, 'type': 'speed'}
            ]
        }
    
    def create_final_level(self):
        """Crear nivel final"""
        return {
            'name': 'El Último Resplandor',
            'description': 'La prueba final te espera',
            'player_start': [50, 450],
            'lighthouses': [
                {'x': 250, 'y': 350},
                {'x': 550, 'y': 200},
                {'x': 850, 'y': 450},
                {'x': 1150, 'y': 150},
                {'x': 1450, 'y': 300}
            ],
            'platforms': [
                {'x': 0, 'y': 500, 'width': 120, 'height': 32, 'visible': True},
                {'x': 180, 'y': 420, 'width': 80, 'height': 32, 'visible': False},
                {'x': 300, 'y': 400, 'width': 100, 'height': 32, 'visible': False},
                {'x': 450, 'y': 300, 'width': 80, 'height': 32, 'visible': False},
                {'x': 580, 'y': 250, 'width': 100, 'height': 32, 'visible': False},
                {'x': 720, 'y': 380, 'width': 80, 'height': 32, 'visible': False},
                {'x': 850, 'y': 500, 'width': 120, 'height': 32, 'visible': False},
                {'x': 1000, 'y': 350, 'width': 80, 'height': 32, 'visible': False},
                {'x': 1120, 'y': 200, 'width': 100, 'height': 32, 'visible': False},
                {'x': 1280, 'y': 250, 'width': 80, 'height': 32, 'visible': False},
                {'x': 1400, 'y': 350, 'width': 150, 'height': 32, 'visible': True}
            ],
            'powerups': [
                {'x': 350, 'y': 350, 'type': 'invincible'},
                {'x': 630, 'y': 200, 'type': 'speed'},
                {'x': 900, 'y': 450, 'type': 'time_slow'},
                {'x': 1170, 'y': 150, 'type': 'invincible'},
                {'x': 1330, 'y': 200, 'type': 'speed'}
            ]
        }
    
    def save_level(self, level_number, level_data):
        """Guardar datos de nivel"""
        level_file = os.path.join(self.levels_path, f'level_{level_number}.json')
        try:
            with open(level_file, 'w') as f:
                json.dump(level_data, f, indent=2)
        except IOError:
            pass  # Si no se puede guardar, continuar
    
    def get_level_count(self):
        """Obtener número total de niveles"""
        return 7
    
    def get_level_name(self, level_number):
        """Obtener nombre del nivel"""
        level_data = self.load_level(level_number)
        return level_data.get('name', f'Nivel {level_number}')
    
    def get_level_description(self, level_number):
        """Obtener descripción del nivel"""
        level_data = self.load_level(level_number)
        return level_data.get('description', '')
