"""
Script para construir el ejecutable del juego
"""

import os
import subprocess
import sys

def build_executable():
    """Construir ejecutable con PyInstaller"""
    
    print("🎮 Construyendo Echoes of Light...")
    
    # Comando de PyInstaller
    cmd = [
        "pyinstaller",
        "--onefile",                    # Un solo archivo ejecutable
        "--windowed",                   # Sin ventana de consola (para Windows)
        "--name=EchoesOfLight",         # Nombre del ejecutable
        "--icon=assets/icon.ico",       # Icono (si existe)
        "--add-data=assets;assets",     # Incluir carpeta assets
        "--add-data=levels;levels",     # Incluir carpeta levels
        "main.py"
    ]
    
    try:
        # Ejecutar PyInstaller
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        print("✅ Ejecutable construido exitosamente!")
        print("📁 Archivo ejecutable: dist/EchoesOfLight.exe")
        
    except subprocess.CalledProcessError as e:
        print("❌ Error al construir el ejecutable:")
        print(e.stderr)
        return False
    
    except FileNotFoundError:
        print("❌ PyInstaller no encontrado. Instálalo con: pip install pyinstaller")
        return False
    
    return True

def create_release_folder():
    """Crear carpeta de release con archivos adicionales"""
    
    import shutil
    
    release_folder = "release"
    
    # Crear carpeta de release
    if os.path.exists(release_folder):
        shutil.rmtree(release_folder)
    os.makedirs(release_folder)
    
    # Copiar ejecutable
    if os.path.exists("dist/EchoesOfLight.exe"):
        shutil.copy("dist/EchoesOfLight.exe", f"{release_folder}/EchoesOfLight.exe")
    
    # Copiar README
    if os.path.exists("README.md"):
        shutil.copy("README.md", f"{release_folder}/README.md")
    
    # Copiar GDD
    if os.path.exists("docs/GDD.md"):
        shutil.copy("docs/GDD.md", f"{release_folder}/GameDesignDocument.md")
    
    # Crear archivo de requisitos del sistema
    with open(f"{release_folder}/REQUISITOS_SISTEMA.txt", "w", encoding="utf-8") as f:
        f.write("""ECHOES OF LIGHT - Requisitos del Sistema

MÍNIMOS:
- Sistema Operativo: Windows 10, Linux (Ubuntu 18.04+), macOS 10.14+
- Procesador: Intel Core i3 o AMD equivalente
- Memoria: 2 GB RAM
- Gráficos: Tarjeta gráfica integrada
- Almacenamiento: 100 MB disponible
- Resolución: 1280x720

RECOMENDADOS:
- Sistema Operativo: Windows 11, Linux (Ubuntu 20.04+), macOS 11+
- Procesador: Intel Core i5 o AMD Ryzen 5
- Memoria: 4 GB RAM
- Gráficos: Tarjeta gráfica dedicada
- Almacenamiento: 200 MB disponible
- Resolución: 1920x1080

CONTROLES:
- A/D o ←/→: Mover izquierda/derecha
- W o ↑: Saltar
- E o Enter: Activar faro
- ESC: Menú de pausa

DESARROLLADO POR: Kraken Dev
MOTOR: Pygame (Python)
""")
    
    print(f"📦 Carpeta de release creada: {release_folder}/")

if __name__ == "__main__":
    print("🚀 Constructor de Echoes of Light")
    print("=" * 40)
    
    # Verificar que estamos en el directorio correcto
    if not os.path.exists("main.py"):
        print("❌ Error: main.py no encontrado. Ejecuta este script desde el directorio raíz del proyecto.")
        sys.exit(1)
    
    # Construir ejecutable
    if build_executable():
        create_release_folder()
        print("\n🎉 ¡Construcción completada!")
        print("✨ El juego está listo para distribución.")
    else:
        print("\n💥 Construcción fallida.")
        sys.exit(1)
