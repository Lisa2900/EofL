# Guía de Desarrollo - Echoes of Light

## Configuración del Entorno de Desarrollo

### 1. Requisitos Previos
- Python 3.13.2 o superior
- Git (para control de versiones)
- Editor de código (VS Code recomendado)

### 2. Instalación

```bash
# Clonar el repositorio
git clone <repository-url>
cd echoes_of_light

# Instalar dependencias
pip install -r requirements.txt
```

### 3. Estructura del Proyecto

```
echoes_of_light/
├── main.py                 # Punto de entrada del juego
├── requirements.txt        # Dependencias de Python
├── build.py               # Script de construcción
├── README.md              # Documentación del usuario
├── .env                   # Configuración del proyecto
│
├── src/                   # Código fuente
│   ├── game.py           # Clase principal del juego
│   ├── config.py         # Configuración global
│   ├── audio_manager.py  # Gestión de audio
│   ├── level_manager.py  # Gestión de niveles
│   │
│   ├── states/           # Estados del juego
│   │   ├── menu.py
│   │   ├── playing.py
│   │   ├── game_over.py
│   │   ├── victory.py
│   │   ├── options.py
│   │   └── credits.py
│   │
│   ├── entities/         # Entidades del juego
│   │   ├── player.py
│   │   ├── lighthouse.py
│   │   ├── platform.py
│   │   └── powerup.py
│   │
│   └── ui/              # Interfaz de usuario
│       └── hud.py
│
├── assets/              # Recursos gráficos y audio
│   ├── images/
│   └── sounds/
│
├── levels/              # Definiciones de niveles (JSON)
│
└── docs/               # Documentación
    └── GDD.md          # Game Design Document
```

## Ejecutar el Juego

### Modo Desarrollo
```bash
python main.py
```

### Construcción de Ejecutable
```bash
python build.py
```

## Guías de Desarrollo

### 1. Agregar Nuevos Niveles

Los niveles se definen en archivos JSON en la carpeta `levels/`. Ejemplo:

```json
{
  "name": "Nuevo Nivel",
  "description": "Descripción del nivel",
  "player_start": [100, 500],
  "lighthouses": [
    {"x": 300, "y": 400}
  ],
  "platforms": [
    {"x": 0, "y": 600, "width": 200, "height": 32, "visible": true}
  ],
  "powerups": [
    {"x": 400, "y": 450, "type": "speed"}
  ]
}
```

### 2. Modificar Mecánicas

Las constantes del juego están en `src/config.py`:

```python
# Ejemplo: Cambiar velocidad del jugador
PLAYER_SPEED = 300  # píxeles por segundo

# Ejemplo: Cambiar fuerza de salto
JUMP_STRENGTH = -500  # píxeles por segundo (negativo = hacia arriba)
```

### 3. Agregar Nuevos Power-ups

1. Definir tipo en `src/config.py`
2. Agregar lógica en `src/entities/powerup.py`
3. Implementar efecto en `src/entities/player.py`

### 4. Modificar Estados del Juego

Cada estado hereda de `GameState` y debe implementar:
- `enter()`: Inicialización del estado
- `exit()`: Limpieza del estado
- `handle_event(event)`: Manejo de eventos
- `update(dt)`: Lógica de actualización
- `render(screen)`: Renderizado

## Debugging y Testing

### 1. Logs de Debug
```python
# Agregar en cualquier archivo
import logging
logging.debug("Mensaje de debug")
```

### 2. Testing Manual
- Probar todos los controles en cada nivel
- Verificar colisiones de plataformas
- Testear power-ups
- Verificar transiciones de estado

### 3. Testing de Rendimiento
```python
# En game.py, agregar después de clock.tick():
print(f"FPS: {self.clock.get_fps():.1f}")
```

## Consideraciones de Desarrollo

### 1. Convenciones de Código
- Nombres de variables en snake_case
- Nombres de clases en PascalCase
- Constantes en UPPER_CASE
- Documentación en español para comentarios
- Docstrings en español

### 2. Gestión de Recursos
- Imágenes en formato PNG (assets/images/)
- Sonidos en formato WAV u OGG (assets/sounds/)
- Niveles en formato JSON (levels/)

### 3. Optimización
- Usar groups de sprites para colisiones eficientes
- Limitar partículas activas simultáneas
- Renderizar solo elementos visibles en pantalla

### 4. Portabilidad
- Usar rutas relativas para assets
- Evitar dependencias específicas del SO
- Probar en múltiples resoluciones

## Flujo de Trabajo Git (Recomendado)

```bash
# Crear rama para nueva característica
git checkout -b feature/nueva-caracteristica

# Hacer cambios y commits
git add .
git commit -m "Agregar nueva característica"

# Merge a main
git checkout main
git merge feature/nueva-caracteristica
```

## Preparación para Release

1. **Testing completo**
   - Probar todos los niveles
   - Verificar menús y transiciones
   - Testear en diferentes resoluciones

2. **Documentación**
   - Actualizar README.md
   - Revisar GDD.md
   - Crear notas de versión

3. **Construcción**
   ```bash
   python build.py
   ```

4. **Distribución**
   - Archivos en carpeta `release/`
   - Incluir README y requisitos del sistema
   - Crear archivo ZIP para distribución

## Solución de Problemas Comunes

### Error: "pygame not found"
```bash
pip install pygame==2.6.1
```

### Error: "No module named 'src'"
Asegúrate de ejecutar desde el directorio raíz del proyecto.

### Problema de rendimiento
- Reducir número de partículas en config.py
- Optimizar efectos visuales
- Verificar loops infinitos

### Audio no funciona
- Verificar que pygame.mixer esté inicializado
- Comprobar formatos de archivo de audio
- Verificar niveles de volumen

---

**Desarrollado por:** Kraken Dev  
**Última actualización:** Septiembre 2025
