# Game Design Document (GDD)
## Echoes of Light

### Información del Proyecto
- **Título:** Echoes of Light
- **Desarrollador:** Kraken Dev
- **Género:** Plataforma arcade 2D con elementos de puzzles rápidos
- **Plataforma:** PC (Windows, Linux, macOS)
- **Motor:** Pygame (Python)
- **Duración estimada:** 15-25 minutos
- **Duración de desarrollo:** 3 meses
- **Equipo:** 5 integrantes

---

## 1. Concepto General

### 1.1 Propuesta Única (USP)
Echoes of Light presenta mecánicas rápidas de activación de luces para revelar plataformas mientras el jugador debe evitar caer en la oscuridad. El juego combina reflexes rápidos con planificación estratégica.

### 1.2 Pilares del Diseño
- **Velocidad:** Mecánicas ágiles que requieren reflejos rápidos
- **Visibilidad:** El manejo de luz y oscuridad como mecánica central
- **Precisión:** Saltos y movimientos que requieren timing perfecto
- **Progresión:** Dificultad creciente con mecánicas más complejas

---

## 2. Mecánicas de Juego

### 2.1 Controles
- **A/D o ←/→:** Movimiento horizontal
- **W o ↑:** Saltar
- **E o Enter:** Activar faro más cercano
- **ESC:** Pausar juego

### 2.2 Mecánica Central: Faros
- Los faros son la mecánica principal del juego
- Al activarse, revelan plataformas en un radio específico
- Solo se pueden activar si el jugador está dentro del rango
- Una vez activados, permanecen encendidos durante todo el nivel

### 2.3 Físicas
- **Gravedad:** 1500 píxeles/segundo²
- **Velocidad de movimiento:** 300 píxeles/segundo
- **Fuerza de salto:** -500 píxeles/segundo
- **Fricción:** 0.8 (aplicada cuando no hay input horizontal)

### 2.4 Power-ups
1. **Aumento de Velocidad** (Azul)
   - Multiplica velocidad por 1.5 durante 5 segundos
   - Deja un rastro visual azul
   
2. **Invulnerabilidad** (Púrpura)
   - Protege de caídas por 3 segundos
   - Efecto visual de parpadeo

3. **Ralentización Temporal** (Blanco)
   - Reduce velocidad de propagación de oscuridad
   - Duración: 5 segundos

---

## 3. Progresión y Niveles

### 3.1 Estructura de Niveles
- **Total:** 7 niveles (1 tutorial + 6 niveles principales)
- **Duración por nivel:** 2-4 minutos
- **Tiempo límite:** 4 minutos por nivel

### 3.2 Curva de Dificultad
1. **Tutorial:** Introducción a controles básicos
2. **Nivel 1:** Mecánicas básicas de faros
3. **Nivel 2:** Introducción de saltos complejos
4. **Nivel 3:** Primeros power-ups
5. **Nivel 4:** Combinación de mecánicas
6. **Nivel 5:** Desafío de velocidad
7. **Nivel 6:** Prueba final - todas las mecánicas

### 3.3 Condiciones de Victoria/Derrota
- **Victoria:** Activar todos los faros del nivel antes del tiempo límite
- **Derrota:** Tiempo agotado o caer fuera de la pantalla

---

## 4. Arte y Estética

### 4.1 Estilo Visual
- **Perspectiva:** 2D side-scroller
- **Estilo:** Minimalista con alto contraste
- **Tema:** Luces y sombras, ambientación misteriosa

### 4.2 Paleta de Colores
- **Primarios:** Negro (fondo), Blanco (plataformas/jugador)
- **Acentos:** Azul neón (faros/efectos), Púrpura neón (power-ups)
- **Secundarios:** Gris (elementos inactivos)

### 4.3 Efectos Visuales
- Partículas de luz al activar faros
- Efectos de revelación de plataformas
- Rastros visuales para power-ups
- Sistema de partículas para feedback

---

## 5. Audio

### 5.1 Música
- **Menú:** Atmosférica y misteriosa
- **Niveles:** Ritmo progresivo que incrementa la tensión
- **Victoria:** Triunfante y celebratoria
- **Game Over:** Melancólica pero motivadora

### 5.2 Efectos de Sonido
- **Salto:** Sonido cristalino
- **Activación de faro:** Campanada resonante
- **Power-up:** Tono ascendente
- **Caída:** Descenso tonal
- **Menú:** Tonos suaves para navegación

---

## 6. Interfaz de Usuario

### 6.1 HUD (Durante el Juego)
- **Puntuación:** Esquina superior izquierda
- **Tiempo restante:** Centro superior (con advertencias visuales)
- **Progreso de faros:** Esquina superior derecha con barra visual
- **Indicadores de power-ups:** Esquina inferior izquierda

### 6.2 Menús
- **Principal:** Logo, opciones de juego, puntuación máxima
- **Opciones:** Volumen, pantalla completa, controles
- **Créditos:** Scroll automático con información del equipo
- **Game Over/Victoria:** Estadísticas y opciones de reinicio

---

## 7. Sistema de Puntuación

### 7.1 Fuentes de Puntos
- **Faro activado:** 100 puntos base
- **Tiempo restante:** 10 puntos por segundo al completar nivel
- **Power-up recolectado:** 50 puntos
- **Combo de faros:** Multiplicador de 1.2x

### 7.2 Persistencia
- Mejor puntuación guardada localmente
- Puntuación actual visible en tiempo real
- Comparación con récord personal

---

## 8. Implementación Técnica

### 8.1 Arquitectura del Código
```
src/
├── game.py              # Clase principal del juego
├── config.py            # Configuración global
├── audio_manager.py     # Gestión de audio
├── level_manager.py     # Carga y gestión de niveles
├── states/              # Estados del juego
│   ├── menu.py
│   ├── playing.py
│   ├── game_over.py
│   ├── victory.py
│   ├── options.py
│   └── credits.py
├── entities/            # Entidades del juego
│   ├── player.py
│   ├── lighthouse.py
│   ├── platform.py
│   └── powerup.py
└── ui/                  # Interfaz de usuario
    └── hud.py
```

### 8.2 Gestión de Estados
- Patrón State Machine para diferentes pantallas
- Transiciones fluidas entre estados
- Manejo centralizado de eventos

### 8.3 Sistema de Niveles
- Niveles definidos en JSON para fácil modificación
- Carga dinámica de entidades
- Sistema de coordenadas absoluto

---

## 9. Consideraciones de Balanceado

### 9.1 Dificultad
- Introducción gradual de mecánicas
- Tiempo suficiente para aprender antes de aumentar dificultad
- Power-ups estratégicamente colocados para asistir en momentos difíciles

### 9.2 Timing
- Radio de activación de faros: 200 píxeles (permite planificación)
- Duración de power-ups balanceada para ser útil pero no abusiva
- Tiempo de nivel permite exploración sin ser excesivo

---

## 10. Plan de Testing

### 10.1 Testing Interno
- Pruebas semanales durante desarrollo
- Verificación de colisiones y físicas
- Balance de dificultad por nivel

### 10.2 Testing Externo
- Beta testing en semana 11
- Feedback sobre dificultad y controles
- Pruebas de usabilidad de interfaz

---

## 11. Entregables Finales

### 11.1 Ejecutable
- Archivo .exe generado con PyInstaller
- Compatible con Windows, Linux, macOS
- Sin dependencias externas requeridas

### 11.2 Documentación
- GDD completo (este documento)
- Manual de usuario básico
- Documentación técnica del código

### 11.3 Promoción
- Video trailer/demo de 1 minuto
- Screenshots representativos
- Presentación del proyecto (pitch)

---

## 12. Cronograma de Desarrollo

### Mes 1 - Preproducción
- **Semana 1-2:** GDD y diseño técnico
- **Semana 3-4:** Prototipo básico con mecánicas core

### Mes 2 - Producción
- **Semana 5-6:** Implementación completa de mecánicas
- **Semana 7-8:** Arte, niveles y sistema de audio

### Mes 3 - Pulido
- **Semana 9-10:** Todos los niveles, optimización
- **Semana 11:** Beta testing y correcciones
- **Semana 12:** Versión final y empaquetado

---

## 13. Riesgos y Mitigaciones

### 13.1 Riesgos Técnicos
- **Riesgo:** Problemas de rendimiento con efectos visuales
- **Mitigación:** Optimización progresiva, efectos opcionales

### 13.2 Riesgos de Diseño
- **Riesgo:** Curva de dificultad muy pronunciada
- **Mitigación:** Testing frecuente, ajustes basados en feedback

### 13.3 Riesgos de Cronograma
- **Riesgo:** Retrasos en implementación de características
- **Mitigación:** Priorización de features core, features opcionales claramente definidas

---

**Versión del documento:** 1.0  
**Fecha:** Septiembre 2025  
**Desarrollado por:** Kraken Dev
