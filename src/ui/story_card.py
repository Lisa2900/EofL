"""
Sistema de cartas de historia para narrar el juego
"""

import pygame
import math
from src.config import *

class StoryCard:
    def __init__(self, title, text, image_description=None):
        self.title = title
        self.text = text
        self.image_description = image_description
        self.display_timer = 0
        self.alpha = 0
        self.card_surface = None
        # Posicionar en la esquina superior izquierda para no interferir
        self.position_x = -CARD_WIDTH
        self.target_x = 20  # Margen desde el borde izquierdo
        self.position_y = 20  # Posición fija en la parte superior
        
        self.create_card_surface()
    
    def create_card_surface(self):
        """Crear la superficie de la carta"""
        # Hacer la carta más pequeña y discreta
        card_width = CARD_WIDTH // 2  # Mitad del tamaño original
        card_height = CARD_HEIGHT // 2
        
        self.card_surface = pygame.Surface((card_width, card_height))
        self.card_surface.fill(COLORS['BLACK'])
        
        # Borde de la carta más sutil
        pygame.draw.rect(self.card_surface, COLORS['BLUE'], 
                        (0, 0, card_width, card_height), 2)
        
        # Área interna
        pygame.draw.rect(self.card_surface, COLORS['DARK_GRAY'], 
                        (5, 5, card_width-10, card_height-10))
        
        # Fuentes más pequeñas
        font_title = pygame.font.Font(None, 18)
        font_text = pygame.font.Font(None, 14)
        
        # Renderizar título
        title_surface = font_title.render(self.title, True, COLORS['NEON_BLUE'])
        title_rect = title_surface.get_rect(centerx=card_width//2, y=8)
        self.card_surface.blit(title_surface, title_rect)
        
        # Renderizar texto más compacto
        words = self.text.split(' ')
        lines = []
        current_line = ""
        
        for word in words:
            test_line = current_line + word + " "
            if font_text.size(test_line)[0] > card_width - 20:
                if current_line:
                    lines.append(current_line.strip())
                    current_line = word + " "
                else:
                    lines.append(word)
                    current_line = ""
            else:
                current_line = test_line
        
        if current_line:
            lines.append(current_line.strip())
        
        # Limitar a las primeras 4 líneas para mantener compacto
        lines = lines[:4]
        
        # Dibujar líneas de texto
        y_offset = 30
        for line in lines:
            if y_offset < card_height - 10:
                text_surface = font_text.render(line, True, COLORS['WHITE'])
                self.card_surface.blit(text_surface, (8, y_offset))
                y_offset += 16
    
    def update(self, dt):
        """Actualizar la carta"""
        self.display_timer += dt
        
        # Animación de entrada horizontal (primeros 0.8 segundos)
        if self.display_timer < 0.8:
            progress = self.display_timer / 0.8
            self.alpha = int(180 * progress)  # Más transparente
            self.position_x = -CARD_WIDTH//2 + (CARD_WIDTH//2 + self.target_x) * progress
        
        # Mostrar carta completa (más tiempo visible)
        elif self.display_timer < CARD_DISPLAY_TIME + 2:
            self.alpha = 180  # Semi-transparente para no molestar
            self.position_x = self.target_x
        
        # Animación de salida (últimos 0.8 segundos)
        elif self.display_timer < CARD_DISPLAY_TIME + 3:
            progress = (self.display_timer - (CARD_DISPLAY_TIME + 2)) / 0.8
            self.alpha = int(180 * (1 - progress))
            self.position_x = self.target_x - 100 * progress
        
        else:
            self.alpha = 0
            
        return self.display_timer >= CARD_DISPLAY_TIME + 3
    
    def draw(self, screen):
        """Dibujar la carta"""
        if self.alpha > 0 and self.card_surface:
            # Aplicar transparencia
            temp_surface = self.card_surface.copy()
            temp_surface.set_alpha(self.alpha)
            
            # Posicionar en la esquina superior izquierda
            screen.blit(temp_surface, (int(self.position_x), self.position_y))

class StoryManager:
    def __init__(self):
        self.story_cards = {
            1: StoryCard(
                "El Despertar",
                "En un mundo donde la oscuridad ha consumido todo, tú eres el último guardián de la luz. Los antiguos faros esperan ser reactivados para devolver la esperanza.",
                "lighthouse"
            ),
            2: StoryCard(
                "Los Faros Perdidos",
                "Cada faro contiene un fragmento del poder lumínico ancestral. Solo saltando entre las plataformas ocultas podrás alcanzarlos y revelar el camino.",
                "platforms"
            ),
            3: StoryCard(
                "Poderes Antiguos",
                "Los cristales de poder te otorgan habilidades extraordinarias: velocidad sobrehumana, saltos imposibles e incluso invulnerabilidad temporal.",
                "crystal"
            ),
            4: StoryCard(
                "El Eco Crece",
                "Con cada faro encendido, tu poder se amplifica. Los ecos de luz comienzan a resonar, creando nuevos caminos y revelando secretos ocultos.",
                "echo"
            ),
            5: StoryCard(
                "La Resistencia",
                "La oscuridad no se rinde fácilmente. Las sombras se vuelven más densas y el tiempo se agota. Solo la determinación te llevará adelante.",
                "darkness"
            ),
            6: StoryCard(
                "El Último Salto",
                "Te acercas al faro maestro, el corazón de toda la luz. Un salto final separa al mundo de la salvación o la perdición eterna.",
                "final_lighthouse"
            ),
            7: StoryCard(
                "Ecos de Luz",
                "El mundo renace en luz. Los ecos de tu valor resuenan por toda la eternidad, recordando que incluso en la oscuridad más profunda, siempre hay esperanza.",
                "victory"
            )
        }
        
        self.current_card = None
        self.cards_shown = set()
    
    def show_card(self, level_number):
        """Mostrar carta de historia para un nivel"""
        if level_number in self.story_cards and level_number not in self.cards_shown:
            self.current_card = self.story_cards[level_number]
            self.current_card.display_timer = 0
            self.current_card.alpha = 0
            self.current_card.position_x = -CARD_WIDTH//2
            self.cards_shown.add(level_number)
            return True
        return False
    
    def update(self, dt):
        """Actualizar manager de historia"""
        if self.current_card:
            if self.current_card.update(dt):
                self.current_card = None
    
    def draw(self, screen):
        """Dibujar carta actual"""
        if self.current_card:
            self.current_card.draw(screen)
    
    def has_active_card(self):
        """Verificar si hay una carta activa"""
        return self.current_card is not None
