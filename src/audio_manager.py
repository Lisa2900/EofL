"""
Gestor de audio del juego
"""

import pygame
import os

class AudioManager:
    def __init__(self):
        """Inicializar gestor de audio"""
        pygame.mixer.init(frequency=22050, size=-16, channels=2, buffer=512)
        
        # Volúmenes
        self.music_volume = 0.7
        self.sound_volume = 0.8
        
        # Diccionarios para almacenar audio
        self.sounds = {}
        self.music_tracks = {}
        
        # Estado actual
        self.current_music = None
        self.music_playing = False
        
        # Cargar audio
        self.load_sounds()
        self.load_music()
    
    def load_sounds(self):
        """Cargar efectos de sonido"""
        sound_files = {
            'jump': 'jump.wav',
            'lighthouse_on': 'lighthouse_on.wav',
            'lighthouse_off': 'lighthouse_off.wav',
            'powerup': 'powerup.wav',
            'fall': 'fall.wav',
            'menu_move': 'menu_move.wav',
            'menu_select': 'menu_select.wav',
            'victory': 'victory.wav',
            'game_over': 'game_over.wav'
        }
        
        for sound_name, filename in sound_files.items():
            try:
                sound_path = os.path.join('assets', 'sounds', filename)
                if os.path.exists(sound_path):
                    self.sounds[sound_name] = pygame.mixer.Sound(sound_path)
                    self.sounds[sound_name].set_volume(self.sound_volume)
                else:
                    # Crear sonido placeholder si no existe el archivo
                    self.sounds[sound_name] = self.create_placeholder_sound(sound_name)
            except pygame.error:
                # Crear sonido placeholder en caso de error
                self.sounds[sound_name] = self.create_placeholder_sound(sound_name)
    
    def load_music(self):
        """Cargar música de fondo"""
        music_files = {
            'menu': 'menu_music.ogg',
            'level1': 'level1_music.ogg',
            'level2': 'level2_music.ogg',
            'level3': 'level3_music.ogg',
            'boss': 'boss_music.ogg'
        }
        
        for music_name, filename in music_files.items():
            music_path = os.path.join('assets', 'sounds', filename)
            if os.path.exists(music_path):
                self.music_tracks[music_name] = music_path
    
    def create_placeholder_sound(self, sound_type):
        """Crear sonido placeholder programáticamente"""
        try:
            import numpy as np
            
            # Crear un sonido simple usando tonos
            sample_rate = 22050
            duration = 0.3
            
            if sound_type == 'jump':
                frequency = 440  # La4
            elif sound_type == 'lighthouse_on':
                frequency = 880  # La5
            elif sound_type == 'powerup':
                frequency = 660  # Mi5
            elif sound_type == 'menu_move':
                frequency = 330  # Mi4
            else:
                frequency = 220  # La3
            
            # Generar onda sinusoidal simple
            frames = int(duration * sample_rate)
            arr = np.zeros((frames, 2))
            
            for i in range(frames):
                wave = np.sin(2 * np.pi * frequency * i / sample_rate)
                # Envelope para evitar clicks
                envelope = min(i / (frames * 0.1), 1, (frames - i) / (frames * 0.1))
                arr[i] = [wave * envelope * 0.3, wave * envelope * 0.3]
            
            # Convertir a formato de pygame
            sound_array = (arr * 32767).astype(np.int16)
            return pygame.sndarray.make_sound(sound_array)
        
        except ImportError:
            # Si numpy no está disponible, crear un sonido silencioso
            return pygame.mixer.Sound(buffer=b'\x00\x00' * 1000)
    
    def play_sound(self, sound_name):
        """Reproducir efecto de sonido"""
        if sound_name in self.sounds:
            try:
                self.sounds[sound_name].play()
            except:
                pass  # Si falla, continuar sin sonido
    
    def play_music(self, music_name, loop=-1):
        """Reproducir música de fondo"""
        if music_name in self.music_tracks and music_name != self.current_music:
            try:
                pygame.mixer.music.load(self.music_tracks[music_name])
                pygame.mixer.music.set_volume(self.music_volume)
                pygame.mixer.music.play(loop)
                self.current_music = music_name
                self.music_playing = True
            except pygame.error:
                # Si no se puede cargar la música, continuar sin música
                self.music_playing = False
    
    def stop_music(self):
        """Detener música"""
        pygame.mixer.music.stop()
        self.music_playing = False
        self.current_music = None
    
    def set_music_volume(self, volume):
        """Establecer volumen de música (0.0 - 1.0)"""
        self.music_volume = max(0.0, min(1.0, volume))
        pygame.mixer.music.set_volume(self.music_volume)
    
    def set_sound_volume(self, volume):
        """Establecer volumen de efectos (0.0 - 1.0)"""
        self.sound_volume = max(0.0, min(1.0, volume))
        for sound in self.sounds.values():
            sound.set_volume(self.sound_volume)
    
    def pause_music(self):
        """Pausar música"""
        if self.music_playing:
            pygame.mixer.music.pause()
    
    def unpause_music(self):
        """Reanudar música"""
        if self.music_playing:
            pygame.mixer.music.unpause()
