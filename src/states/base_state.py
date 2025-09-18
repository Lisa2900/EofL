"""
Clase base para todos los estados del juego
"""

class GameState:
    def __init__(self, game):
        """Inicializar estado"""
        self.game = game
    
    def enter(self):
        """Llamado cuando se entra al estado"""
        pass
    
    def exit(self):
        """Llamado cuando se sale del estado"""
        pass
    
    def handle_event(self, event):
        """Manejar eventos"""
        pass
    
    def update(self, dt):
        """Actualizar lógica del estado"""
        pass
    
    def render(self, screen):
        """Renderizar el estado"""
        pass
