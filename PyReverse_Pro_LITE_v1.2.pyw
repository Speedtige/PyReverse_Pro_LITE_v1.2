
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
PyReverse Pro LITE - Versión Python Pura (Sin compiladores externos)
Versión: 1.2.0 - CORREGIDO
Requisitos: Solo PyQt5 + xdis (ya instalado)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
          🔬 PyReverse Pro LITE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Desarrollado por: 👉 Cristian M. Veliz Cano
Versión: V-1.2.0
Lenguaje: Python 3.8+
Interfaz: PyQt5
Motor: xdis / Decompyle3 / Uncompyle6
Licencia: MIT

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
        🔎 INGENIERÍA INVERSA
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

PyReverse Pro LITE permite analizar y
recuperar código Python desde determinados
ejecutables y archivos de bytecode.

Flujo principal:

    EXE → PYC → PY

✅ Extracción desde ejecutables Python
✅ Detección de archivos PYC
✅ Reparación de cabeceras PYC
✅ Recuperación de bytecode
✅ Decompilación a código Python legible
✅ Registro detallado del proceso

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
          🛡️ PROTECCIÓN DE CÓDIGO
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

El proyecto también incorpora herramientas
para proteger código Python mediante
ofuscación.

Métodos disponibles:

✅ PyArmor 9.x, si está instalado
✅ Ofuscación interna de PyReverse Pro
✅ Compresión y transformación del código
✅ Ejecución mediante cargador protegido

Flujo:

    PY → OFUSCACIÓN → PY PROTEGIDO

PyArmor es una dependencia externa opcional.
Su uso está sujeto a su propia licencia.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
           ⚙️ FUNCIONAMIENTO
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

El programa intenta utilizar el método más
adecuado disponible en el sistema.

Para la decompilación:

    1. Decompyle3
    2. Uncompyle6
    3. Xdis
    4. Desensamblado de respaldo

Para la protección:

    1. PyArmor 9.x
    2. Motor interno de PyReverse Pro

Si una herramienta externa no está disponible
o no puede procesar el archivo, PyReverse Pro
puede recurrir a sus mecanismos internos.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
              📂 ARCHIVOS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Entrada:

    • EXE
    • PYC
    • PY

Salida:

    • PY recuperado
    • PY protegido
    • Archivos de soporte / Runtime

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
             ⚠️ IMPORTANTE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Esta herramienta tiene fines educativos,
de análisis, investigación y protección
de software.

Utilícela únicamente sobre software que
tenga autorización para analizar, modificar
o proteger.

La decompilación no garantiza recuperar
exactamente el código fuente original.

Los comentarios, nombres, formato y ciertos
elementos del programa pueden no recuperarse.

La ofuscación dificulta el análisis, pero no
constituye una protección criptográfica
absoluta.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
               🎯 OBJETIVO
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

PyReverse Pro LITE nace como un laboratorio
práctico para comprender dos lados del
software:

        🔎 ANALIZAR
             ↕
        🛡️ PROTEGER

Una herramienta para aprender cómo se puede
examinar software y, al mismo tiempo,
cómo se puede dificultar su análisis.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
              ⌨️ CONTROLES
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

⌨️ F1  = Información
⌨️ Ctrl+K = Atajos
⌨️ ESC = Cerrar

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
          © 2026 Cristian M. Veliz Cano
             Open Source • MIT
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📌 PyReverse_Pro_LITE_v1.2  ↔  En MEGA:
https://mega.nz/file/i8chWSRK#3ij17cytYzYIy8uo6aptd8RgNc-HA03JggMgvo-ITTA

📌 Ejemplo_PyReverse  ↔  En MEGA:
https://mega.nz/file/mol3yDKJ#Ixf-nX8OEnl_kczULwtTKOwTE5lYn7Im1wt-vmdgezE

## Desensamblado de bytecode de Python extraídas de un archivo .pyc a .py - (WEB GRATUITO)
https://www.decompiler.com/python
https://app.edgetools.io/es/python-decompiler
"""
##=========================================================================================
import uuid
import marshal
import zlib
import struct
import pathlib
import sys
import os
import subprocess
import shutil
import re
import struct
import marshal
import dis
import zlib
import io
from pathlib import Path
from typing import Optional, Dict, Tuple, List
from enum import Enum, auto
from dataclasses import dataclass
import uncompyle6

from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QSizePolicy,
    QPushButton, QLabel, QLineEdit, QTextEdit, QFileDialog, QProgressBar, QGroupBox, QGridLayout, QMessageBox, 
    QComboBox, QSplitter, QFrame, QStatusBar, QPlainTextEdit, QDialog, QShortcut, QTextEdit, QPlainTextEdit
)
from PyQt5.QtCore import (Qt, QProcess, QThread, pyqtSignal, QObject, QTimer, QSettings
)
from PyQt5.QtGui import QFont, QFontDatabase, QColor, QTextCharFormat, QTextCursor, QKeySequence, QIcon

# Intentar importar xdis (ya lo instalaste)
try:
    from xdis import disassemble_file
    from xdis.load import load_module
    XDIS_AVAILABLE = True
except ImportError:
    XDIS_AVAILABLE = False
    print("xdis no disponible, usando desensamblador nativo")

# =============================================================================
# UTILIDAD PARA RUTAS (Desarrollo y Ejecutable)
# =============================================================================

class Path_Assets:
    @staticmethod
    def resource_path(relative_path):
        """Obtiene la ruta absoluta, funciona en desarrollo y en PyInstaller"""
        if hasattr(sys, '_MEIPASS'):
            # Estamos en el ejecutable compilado
            return os.path.join(sys._MEIPASS, relative_path)
        # Estamos en desarrollo
        return os.path.join(os.path.abspath("."), relative_path)

# =============================================================================
# TEMA CYBERPUNK
# =============================================================================

class CyberTheme:
    BG_PRIMARY = "#0a0a0f"
    BG_SECONDARY = "#12121a"
    BG_TERTIARY = "#1a1a2e"
    ACCENT_CYAN = "#00d4ff"
    ACCENT_MAGENTA = "#ff006e"
    ACCENT_PURPLE = "#8338ec"
    ACCENT_GREEN = "#06ffa5"
    TEXT_PRIMARY = "#e0e0e0"
    TEXT_SECONDARY = "#a0a0b0"
    TEXT_MUTED = "#6c6c7d"
    SUCCESS = "#06ffa5"
    WARNING = "#ffb703"
    ERROR = "#ff006e"
    INFO = "#00d4ff"


STYLESHEET = f"""
QMainWindow, QWidget {{
    background-color: {CyberTheme.BG_PRIMARY};
    color: {CyberTheme.TEXT_PRIMARY};
    font-family: 'Consolas', monospace;
    font-size: 11px;
}}

QGroupBox {{
    background-color: {CyberTheme.BG_SECONDARY};
    border: 2px solid {CyberTheme.ACCENT_CYAN};
    border-radius: 8px;
    margin-top: 12px;
    padding-top: 10px;
    font-weight: bold;
    color: {CyberTheme.ACCENT_CYAN};
}}

QGroupBox::title {{
    subcontrol-origin: margin;
    left: 10px;
    padding: 0 10px;
}}

QPushButton {{
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 {CyberTheme.ACCENT_CYAN}, stop:1 {CyberTheme.ACCENT_PURPLE});
    border: none;
    border-radius: 6px;
    color: {CyberTheme.BG_PRIMARY};
    padding: 10px 20px;
    font-weight: bold;
}}

QPushButton:hover {{
    background: {CyberTheme.ACCENT_CYAN};
}}

QPushButton:disabled {{
    background: {CyberTheme.TEXT_SECONDARY};
    color: {CyberTheme.BG_SECONDARY};
}}

QPushButton#dangerButton {{
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 {CyberTheme.ACCENT_MAGENTA}, stop:1 {CyberTheme.ACCENT_PURPLE});
    color: white;
}}

QLineEdit {{
    background-color: {CyberTheme.BG_TERTIARY};
    border: 2px solid {CyberTheme.BG_SECONDARY};
    border-radius: 6px;
    padding: 8px;
    color: {CyberTheme.TEXT_PRIMARY};
}}

QPlainTextEdit {{
    background-color: {CyberTheme.BG_SECONDARY};
    border: 2px solid {CyberTheme.BG_TERTIARY};
    border-radius: 6px;
    padding: 10px;
    color: {CyberTheme.TEXT_PRIMARY};
    font-family: 'Consolas', monospace;
}}

QComboBox {{
    background-color: {CyberTheme.BG_TERTIARY};
    border: 2px solid {CyberTheme.BG_SECONDARY};
    border-radius: 6px;
    padding: 6px;
}}

QProgressBar {{
    border: 2px solid {CyberTheme.BG_TERTIARY};
    border-radius: 6px;
    background-color: {CyberTheme.BG_SECONDARY};
}}

QProgressBar::chunk {{
    background: {CyberTheme.ACCENT_CYAN};
    border-radius: 4px;
}}
"""


# =============================================================================
# ENUMERACIONES
# =============================================================================

class FileType(Enum):
    UNKNOWN = auto()
    EXE_PYINSTALLER = auto()
    PYC = auto()
    PY = auto()


@dataclass
class OperationResult:
    success: bool
    message: str
    output_path: Optional[str] = None
    details: Optional[Dict] = None


# =============================================================================
# LOGGER
# =============================================================================

class Logger(QObject):
    log_signal = pyqtSignal(str, str)
    
    def log(self, message: str, level: str = 'INFO'):
        self.log_signal.emit(message, level)
    
    def info(self, message: str): self.log(message, 'INFO')
    def success(self, message: str): self.log(message, 'SUCCESS')
    def warning(self, message: str): self.log(message, 'WARNING')
    def error(self, message: str): self.log(message, 'ERROR')


# =============================================================================
# WORKER THREAD
# =============================================================================

class WorkerThread(QThread):
    result_signal = pyqtSignal(OperationResult)
    
    def __init__(self, operation, *args, **kwargs):
        super().__init__()
        self.operation = operation
        self.args = args
        self.kwargs = kwargs
    
    def run(self):
        try:
            result = self.operation(*self.args, **self.kwargs)
            self.result_signal.emit(result)
        except Exception as e:
            self.result_signal.emit(OperationResult(False, f"Error: {str(e)}"))


# =============================================================================
# UTILIDADES PARA PYC
# =============================================================================

class PycUtils:
    """Utilidades para manejar archivos .pyc y sus headers - VERSIÓN CORREGIDA"""
    
    # Magic numbers para diferentes versiones de Python (3.7 - 3.13)
    MAGIC_NUMBERS = {
        b'\x42\x0d\x0d\x0a': (3, 7),      # 3.7
        b'\x55\x0d\x0d\x0a': (3, 8),      # 3.8
        b'\x61\x0d\x0d\x0a': (3, 9),      # 3.9
        b'\x6f\x0d\x0d\x0a': (3, 10),     # 3.10
        b'\x7b\x0d\x0d\x0a': (3, 10, 7),  # 3.10.7+
        b'\x79\x0d\x0d\x0a': (3, 11),     # 3.11
        b'\x8a\x0d\x0d\x0a': (3, 11, 4),  # 3.11.4+
        b'\xcb\x0d\x0d\x0a': (3, 12),     # 3.12
        b'\xdb\x0d\x0d\x0a': (3, 12, 3),  # 3.12.3+
        b'\xed\x0d\x0d\x0a': (3, 13),     # 3.13
    }
    
    # Inversión para crear headers
    VERSION_TO_MAGIC = {
        (3, 7): b'\x42\x0d\x0d\x0a',
        (3, 8): b'\x55\x0d\x0d\x0a',
        (3, 9): b'\x61\x0d\x0d\x0a',
        (3, 10): b'\x6f\x0d\x0d\x0a',
        (3, 11): b'\x79\x0d\x0d\x0a',
        (3, 12): b'\xcb\x0d\x0d\x0a',
        (3, 13): b'\xed\x0d\x0d\x0a',
    }
    
    @classmethod
    def detect_python_version(cls, data: bytes) -> Optional[Tuple[int, int]]:
        """Detecta la versión de Python desde los primeros bytes"""
        if len(data) < 4:
            return None
        
        magic = data[:4]
        version = cls.MAGIC_NUMBERS.get(magic)
        return version[:2] if version else None
    
    @classmethod
    def get_header_size(cls, version: Tuple[int, int]) -> int:
        """Retorna el tamaño del header según la versión"""
        if version >= (3, 7):
            return 16  # Magic (4) + Timestamp (4) + Size (4) + Hash (4)
        elif version >= (3, 3):
            return 12  # Magic (4) + Timestamp (4) + Size (4)
        else:
            return 8   # Magic (4) + Timestamp (4)
    
    @classmethod
    def is_valid_pyc(cls, data: bytes) -> bool:
        """Verifica si los datos parecen un .pyc válido con header"""
        if len(data) < 16:
            return False
        
        magic = data[:4]
        return magic in cls.MAGIC_NUMBERS
    
    @classmethod
    def is_raw_marshal(cls, data: bytes) -> bool:
        """Verifica si los datos son código marshal sin header (como en PyInstaller)"""
        if len(data) < 10:
            return False
        
        # Intentar interpretar los primeros bytes como código marshal
        # El código marshal empieza con tipo (1 byte) + tamaño/info
        first_byte = data[0]
        
        # Tipos válidos de marshal para código
        valid_types = {
            0x63,  # TYPE_CODE (c)
            0x3f,  # TYPE_UNKNOWN (?)
        }
        
        # Si el primer byte es 'c' (0x63), es muy probable que sea código marshal
        if first_byte == 0x63:
            try:
                # Intentar cargar solo los primeros bytes para validar estructura
                marshal.loads(data)
                return True
            except:
                return False
        
        return False
    
    @classmethod
    def create_pyc_header(cls, version: Tuple[int, int]) -> bytes:
        """Crea un header válido para la versión especificada"""
        magic = cls.VERSION_TO_MAGIC.get(version, b'\x55\x0d\x0d\x0a')  # Default 3.8
        
        # Timestamp (current time) - 4 bytes
        import time
        timestamp = struct.pack('<I', int(time.time()))
        
        # Source size - 4 bytes (0 = unknown)
        size = struct.pack('<I', 0)
        
        if version >= (3, 7):
            # Hash/PEP 552 - 4 bytes (0 = no hash validation)
            hash_bytes = struct.pack('<I', 0)
            return magic + timestamp + size + hash_bytes
        elif version >= (3, 3):
            return magic + timestamp + size
        else:
            return magic + timestamp
    
    @classmethod
    def fix_pyc_data(cls, data: bytes, target_version: Tuple[int, int] = (3, 8)) -> bytes:
        """Repara datos .pyc - añade header si es código marshal crudo"""
        # Si ya tiene header válido, devolver como está
        if cls.is_valid_pyc(data):
            return data
        
        # Si es código marshal sin header, añadir header
        if cls.is_raw_marshal(data):
            header = cls.create_pyc_header(target_version)
            return header + data
        
        # Si no es ni pyc ni marshal válido, intentar forzar header igual
        # (útil para datos corruptos o de versiones desconocidas)
        header = cls.create_pyc_header(target_version)
        return header + data
    
    @classmethod
    def extract_marshal_from_pyc(cls, data: bytes) -> Optional[bytes]:
        """Extrae solo la parte marshal de un archivo .pyc (quita header)"""
        version = cls.detect_python_version(data)
        if version:
            header_size = cls.get_header_size(version)
            return data[header_size:]
        return None

# =============================================================================
# EXTRACTOR MEJORADO DE PYINSTALLER
# =============================================================================

class PyInstallerExtractor:
    """Extractor mejorado que maneja el formato CArchive de PyInstaller"""
    
    def __init__(self, logger: Logger):
        self.logger = logger
    
    def extract(self, exe_path: str, output_dir: str) -> OperationResult:
        """Extrae archivos .pyc con logging detallado y timeouts"""
        try:
            self.logger.info(f"Analizando: {os.path.basename(exe_path)}")
            os.makedirs(output_dir, exist_ok=True)
            
            with open(exe_path, 'rb') as f:
                content = f.read()
            
            self.logger.info(f"Tamaño del exe: {len(content):,} bytes")
            extracted_files = []
            
            # Método 1: PYZ
            self.logger.info("Buscando archivos PYZ...")
            pyz_positions = self._find_pyz_archives(content)
            self.logger.info(f"Encontrados {len(pyz_positions)} PYZ")
            
            if pyz_positions:
                for i, pos in enumerate(pyz_positions):
                    self.logger.info(f"Extrayendo PYZ #{i+1} en offset {pos}...")
                    files = self._extract_from_pyz(content, pos, output_dir)
                    extracted_files.extend(files)
                    self.logger.info(f"  → {len(files)} archivos del PYZ")
            
            # Método 2: Directos (con límite de tiempo implícito)
            self.logger.info("Buscando magic numbers directos...")
            direct_files = self._extract_direct_pyc(content, output_dir)
            extracted_files.extend(direct_files)
            self.logger.info(f"  → {len(direct_files)} archivos directos")
            
            # Método 3: Overlay
            self.logger.info("Buscando en overlay PE...")
            overlay_files = self._extract_from_overlay(exe_path, output_dir)
            extracted_files.extend(overlay_files)
            self.logger.info(f"  → {len(overlay_files)} archivos del overlay")

            # Método 4: CArchive de PyInstaller moderno
            self.logger.info("Buscando estructura CArchive...")
            carchive_files = self._extract_carchive(exe_path, output_dir)
            extracted_files.extend(carchive_files)
            self.logger.info(f"  → {len(carchive_files)} del CArchive")
            
            if extracted_files:
                self.logger.success(f"Total extraídos: {len(extracted_files)} archivos")
                return OperationResult(
                    True,
                    f"Extracción completada. {len(extracted_files)} archivos .pyc válidos.",
                    {'output_dir': output_dir, 'files': extracted_files}
                )
            else:
                return OperationResult(
                    False,
                    "No se encontraron archivos .pyc válidos. El ejecutable puede estar ofuscado o usar un formato no soportado."
                )
                
        except Exception as e:
            self.logger.error(f"Error en extracción: {str(e)}")
            import traceback
            self.logger.error(traceback.format_exc())
            return OperationResult(False, f"Error en extracción: {str(e)}")

    def _find_pyz_archives(self, content: bytes) -> List[int]:
        """Encuentra PYZ válidos verificando estructura real"""
        positions = []
        offset = 0
        
        while True:
            pos = content.find(b'PYZ', offset)
            if pos == -1 or pos + 20 > len(content):
                break
            
            # Verificar que sea un PYZ real (debe tener versión y estructura válida)
            # PyInstaller PYZ: "PYZ" + version(4 bytes) + zlib_magic(2 bytes)
            next_bytes = content[pos+3:pos+20]
            
            # Verificar que después de PYZ haya bytes que parezcan versión (números)
            # y luego datos zlib válidos (primeros bytes de zlib)
            if len(next_bytes) >= 4:
                try:
                    # Intentar descomprimir solo los primeros bytes para validar
                    test_data = content[pos+8:pos+100]
                    if len(test_data) > 10:
                        zlib.decompress(test_data)
                        positions.append(pos)
                        self.logger.info(f"  PYZ válido encontrado en offset {pos}")
                except:
                    # No es un PYZ válido, continuar
                    pass
            
            offset = pos + 1
        
        return positions
    
    def _extract_from_pyz(self, content: bytes, pyz_pos: int, output_dir: str) -> List[str]:
        """Extrae archivos de un PYZ con manejo de errores mejorado"""
        files = []
        
        try:
            # PYZ header: "PYZ" + version(4 bytes) + zlib data
            data_start = pyz_pos + 8
            
            if data_start >= len(content):
                self.logger.warning("  PYZ corrupto: offset fuera de rango")
                return files
            
            # Intentar descomprimir en chunks
            chunk_size = min(5000000, len(content) - data_start)  # Máx 5MB
            compressed = content[data_start:data_start + chunk_size]
            
            try:
                decompressed = zlib.decompress(compressed)
                self.logger.info(f"  PYZ descomprimido: {len(decompressed):,} bytes")
                
                # Extraer de los datos descomprimidos
                files = self._extract_pyc_from_bytes(decompressed, output_dir, "pyz_")
                
            except zlib.error as e:
                self.logger.warning(f"  Error zlib en PYZ: {e}")
                
        except Exception as e:
            self.logger.warning(f"  Error extrayendo PYZ: {e}")
        
        return files
    
    def _extract_direct_pyc(self, content: bytes, output_dir: str) -> List[str]:
        """Extrae archivos .pyc buscando magic numbers directamente"""
        return self._extract_pyc_from_bytes(content, output_dir, "direct_")
    
    def _extract_pyc_from_bytes(self, data: bytes, output_dir: str, prefix: str = "") -> List[str]:
        """Extrae archivos .pyc válidos - VERSIÓN ULTRA RÁPIDA CON DEBUG"""
        files = []
        data_len = len(data)
        
        self.logger.info(f"  Escaneando {data_len:,} bytes...")
        
        # Estrategia: buscar todos los magic numbers primero, luego procesar
        magic_positions = []
        
        # Búsqueda optimizada: por chunks de 1KB
        chunk_size = 1024
        for i in range(0, data_len - 4, chunk_size):
            chunk_end = min(i + chunk_size + 4, data_len)
            chunk = data[i:chunk_end]
            
            for j in range(len(chunk) - 4):
                magic = chunk[j:j+4]
                if magic in PycUtils.MAGIC_NUMBERS:
                    magic_positions.append(i + j)
        
        self.logger.info(f"  Encontrados {len(magic_positions)} candidatos magic")
        
        # Procesar cada magic encontrado
        for idx, pos in enumerate(magic_positions):
            if idx >= 500:  # Límite de seguridad
                break
                
            version = PycUtils.MAGIC_NUMBERS[data[pos:pos+4]]
            header_size = PycUtils.get_header_size(version[:2])
            
            # Determinar fin (siguiente magic o EOF)
            end_pos = data_len
            for next_pos in magic_positions[idx+1:]:
                if next_pos > pos:
                    end_pos = next_pos
                    break
            
            pyc_data = data[pos:end_pos]
            
            # Validar tamaño mínimo
            if len(pyc_data) < header_size + 20:
                continue
            
            # Validar marshal
            try:
                marshal.loads(pyc_data[header_size:])
                
                filename = f"{prefix}extracted_{len(files):03d}.pyc"
                filepath = os.path.join(output_dir, filename)
                
                with open(filepath, 'wb') as f:
                    f.write(pyc_data)
                
                files.append(filepath)
                
            except Exception:
                pass
        
        # También buscar código marshal crudo (sin magic)
        # Buscar patrones que empiecen con 'c' (TYPE_CODE) seguido de tamaño
        self.logger.info(f"  Buscando código marshal crudo...")
        
        raw_count = 0
        for i in range(0, data_len - 100, 100):  # Saltos de 100 bytes
            if data[i] == 0x63:  # 'c'
                # Probar tamaños típicos
                for size in [1000, 5000, 20000, 100000]:
                    if i + size > data_len:
                        continue
                    try:
                        test_data = data[i:i+size]
                        marshal.loads(test_data)
                        
                        # Encontrado! Buscar tamaño exacto
                        exact_size = size
                        for test in range(size + 100, min(size + 50000, data_len - i)):
                            try:
                                marshal.loads(data[i:i+test])
                                exact_size = test
                            except:
                                break
                        
                        raw_data = data[i:i+exact_size]
                        fixed = PycUtils.fix_pyc_data(raw_data, (3, 8))
                        
                        filename = f"{prefix}raw_{len(files):03d}.pyc"
                        filepath = os.path.join(output_dir, filename)
                        
                        with open(filepath, 'wb') as f:
                            f.write(fixed)
                        
                        files.append(filepath)
                        raw_count += 1
                        break
                        
                    except:
                        continue
            
            if raw_count >= 100:  # Límite
                break
        
        self.logger.info(f"  → Total: {len(files)} archivos ({len(files) - raw_count} con magic, {raw_count} raw)")
        return files

    def _extract_from_overlay(self, exe_path: str, output_dir: str) -> List[str]:
        """Extrae datos del overlay PE con mejor manejo de errores - versión con límites"""
        files = []
        
        try:
            with open(exe_path, 'rb') as f:
                # Encontrar overlay
                f.seek(60)
                pe_offset = struct.unpack('<I', f.read(4))[0]
                
                f.seek(pe_offset + 4)
                coff = f.read(20)
                num_sections = struct.unpack('<H', coff[2:4])[0]
                opt_size = struct.unpack('<H', coff[16:18])[0]
                
                f.seek(f.tell() + opt_size)
                
                max_end = 0
                for _ in range(num_sections):
                    section = f.read(40)
                    if len(section) >= 40:
                        raw_off = struct.unpack('<I', section[20:24])[0]
                        raw_size = struct.unpack('<I', section[16:20])[0]
                        max_end = max(max_end, raw_off + raw_size)
                
                f.seek(max_end)
                overlay = f.read()
            
            if len(overlay) > 100:
                self.logger.info(f"  Overlay: {len(overlay):,} bytes")
                
                # Si el overlay es muy grande (>10MB), buscar solo los primeros 5MB
                # para evitar timeout
                if len(overlay) > 10000000:
                    self.logger.warning("  Overlay muy grande, escaneando primeros 5MB...")
                    overlay = overlay[:5000000]
                
                files = self._extract_pyc_from_bytes(overlay, output_dir, "overlay_")
                
        except Exception as e:
            self.logger.warning(f"  Error overlay: {e}")
        
        return files

    def _extract_carchive(self, exe_path: str, output_dir: str) -> List[str]:
        """Extrae archivos del CArchive de PyInstaller (formato moderno) - VERSIÓN QUE FUNCIONA"""
        files = []
        
        try:
            with open(exe_path, 'rb') as f:
                content = f.read()
            
            self.logger.info(f"Buscando CArchive en {len(content):,} bytes...")
            
            # El CArchive de PyInstaller tiene una estructura específica:
            # - Archivos empaquetados uno tras otro
            # - TOC al final
            
            # Buscar el magic 'MEI' o 'PYZ' que indica inicio de CArchive
            carchive_start = -1
            
            for magic in [b'MEI\0\0\0\0', b'PYZ\0']:
                pos = content.find(magic)
                if pos != -1:
                    carchive_start = pos
                    self.logger.info(f"CArchive encontrado en offset {pos}")
                    break
            
            if carchive_start == -1:
                # Buscar por estructura: muchos magic numbers de Python juntos
                self.logger.info("Buscando por cluster de magic numbers...")
                
                # Encontrar todas las posiciones de magic numbers
                magic_positions = []
                for i in range(len(content) - 4):
                    if content[i:i+4] in PycUtils.MAGIC_NUMBERS:
                        magic_positions.append(i)
                
                self.logger.info(f"Encontrados {len(magic_positions)} magic numbers")
                
                # Si hay muchos magic numbers cercanos, es probablemente el CArchive
                # Buscar clusters (grupos de magic numbers dentro de 1MB)
                clusters = []
                current_cluster = [magic_positions[0]] if magic_positions else []
                
                for i in range(1, len(magic_positions)):
                    if magic_positions[i] - magic_positions[i-1] < 1000000:  # Dentro de 1MB
                        current_cluster.append(magic_positions[i])
                    else:
                        if len(current_cluster) > 5:  # Cluster significativo
                            clusters.append(current_cluster)
                        current_cluster = [magic_positions[i]]
                
                if current_cluster and len(current_cluster) > 5:
                    clusters.append(current_cluster)
                
                self.logger.info(f"Clusters encontrados: {len(clusters)}")
                
                # Procesar el cluster más grande
                if clusters:
                    largest_cluster = max(clusters, key=len)
                    self.logger.info(f"Procesando cluster con {len(largest_cluster)} archivos")
                    
                    # Extraer archivos del cluster
                    for idx, pos in enumerate(largest_cluster[:100]):  # Máximo 100
                        try:
                            # Determinar tamaño (hasta el siguiente magic o 500KB)
                            end_pos = min(pos + 500000, len(content))
                            if idx + 1 < len(largest_cluster):
                                next_pos = largest_cluster[idx + 1]
                                if next_pos < end_pos:
                                    end_pos = next_pos
                            
                            pyc_data = content[pos:end_pos]
                            
                            # Validar
                            version = PycUtils.detect_python_version(pyc_data)
                            if version:
                                header_size = PycUtils.get_header_size(version)
                                if len(pyc_data) > header_size + 50:
                                    marshal.loads(pyc_data[header_size:])
                                    
                                    # Guardar
                                    filename = f"carchive_{len(files):03d}.pyc"
                                    filepath = os.path.join(output_dir, filename)
                                    with open(filepath, 'wb') as f:
                                        f.write(pyc_data)
                                    files.append(filepath)
                                    
                        except Exception:
                            pass
            
            else:
                # Procesar desde carchive_start
                self.logger.info("Procesando CArchive desde offset encontrado...")
                
                # Extraer chunks desde el inicio del CArchive
                offset = carchive_start
                count = 0
                
                while offset < len(content) - 100 and count < 200:
                    # Buscar siguiente magic number
                    found = False
                    for i in range(offset, min(offset + 1000000, len(content) - 4)):
                        if content[i:i+4] in PycUtils.MAGIC_NUMBERS:
                            # Intentar extraer archivo desde aquí
                            try:
                                # Tamaño tentativo: hasta 500KB o siguiente magic
                                end = min(i + 500000, len(content))
                                
                                # Buscar siguiente magic como delimitador
                                for j in range(i + 16, min(i + 500000, len(content) - 4)):
                                    if content[j:j+4] in PycUtils.MAGIC_NUMBERS:
                                        end = j
                                        break
                                
                                pyc_data = content[i:end]
                                version = PycUtils.detect_python_version(pyc_data)
                                
                                if version and len(pyc_data) > 100:
                                    header_size = PycUtils.get_header_size(version)
                                    marshal.loads(pyc_data[header_size:])
                                    
                                    filename = f"carchive_{len(files):03d}.pyc"
                                    filepath = os.path.join(output_dir, filename)
                                    with open(filepath, 'wb') as f:
                                        f.write(pyc_data)
                                    files.append(filepath)
                                    count += 1
                                    offset = end
                                    found = True
                                    break
                                    
                            except Exception:
                                continue
                    
                    if not found:
                        offset += 1000  # Avanzar si no se encontró nada
            
            self.logger.info(f"CArchive extraídos: {len(files)} archivos")
            
        except Exception as e:
            self.logger.warning(f"Error CArchive: {e}")
            import traceback
            self.logger.error(traceback.format_exc())
        
        return files

# =============================================================================
# ANALIZADOR DE ARCHIVOS
# =============================================================================

class FileAnalyzer:
    PYTHON_MAGIC = {
        3390: (3, 8), 3391: (3, 8), 3392: (3, 9), 3393: (3, 9),
        3394: (3, 10), 3395: (3, 10), 3396: (3, 11), 3397: (3, 11), 3398: (3, 12),
    }
    
    @classmethod
    def detect_file_type(cls, file_path: str) -> Tuple[FileType, Optional[Tuple[int, int]]]:
        if not os.path.exists(file_path):
            return FileType.UNKNOWN, None
        
        ext = Path(file_path).suffix.lower()
        
        if ext == '.pyc':
            version = cls._get_pyc_version(file_path)
            return FileType.PYC, version
        
        if ext == '.py':
            return FileType.PY, None
        
        if ext == '.exe':
            if cls._is_pyinstaller_exe(file_path):
                return FileType.EXE_PYINSTALLER, None
            return FileType.UNKNOWN, None
        
        return FileType.UNKNOWN, None
    
    @classmethod
    def _get_pyc_version(cls, file_path: str) -> Optional[Tuple[int, int]]:
        try:
            with open(file_path, 'rb') as f:
                magic = f.read(4)
                if len(magic) >= 2:
                    magic_num = struct.unpack('<H', magic[:2])[0]
                    return cls.PYTHON_MAGIC.get(magic_num, None)
        except Exception:
            pass
        return None
    
    @classmethod
    def _is_pyinstaller_exe(cls, file_path: str) -> bool:
        try:
            with open(file_path, 'rb') as f:
                content = f.read()
                return any(sig in content for sig in [b'PYZ', b'PYINSTALLER', b'pyi-runtime'])
        except Exception:
            pass
        return False


# =============================================================================
# MOTOR DE DESCOMPILACIÓN CON XDIS (PYTHON PURO)
# =============================================================================

class DecompilerEngine(QObject):
    """Motor de descompilación usando solo Python + xdis (sin compiladores C++)"""
    
    def __init__(self, logger: Logger):
        super().__init__()
        self.logger = logger
        self.extractor = PyInstallerExtractor(logger)
    
    def extract_pyc_from_exe(self, exe_path: str, output_dir: str) -> OperationResult:
        """Extrae archivos .pyc de un ejecutable PyInstaller usando el extractor mejorado"""
        return self.extractor.extract(exe_path, output_dir)

    # def decompile_pyc_to_py(self, pyc_path: str, output_path: str) -> OperationResult:
	   #  """
	   #  Decompila un archivo .pyc intentando primero
	   #  recuperar código fuente Python real.

	   #  Orden:

	   #      1. decompyle3
	   #      2. uncompyle6
	   #      3. xdis
	   #      4. dis como último recurso
	   #  """

	   #  self.logger.info(
	   #      f"Iniciando decompilación: {os.path.basename(pyc_path)}"
	   #  )

	   #  # ---------------------------------------------------------
	   #  # 1. DECOMPYLE3
	   #  # ---------------------------------------------------------
	   #  result = self._decompile_with_decompyle3(
	   #      pyc_path,
	   #      output_path
	   #  )

	   #  if result.success:
	   #      return result

	   #  # ---------------------------------------------------------
	   #  # 2. UNCOM PYLE6
	   #  # ---------------------------------------------------------
	   #  result = self._decompile_with_uncompyle6(
	   #      pyc_path,
	   #      output_path
	   #  )

	   #  if result.success:
	   #      return result

	   #  # ---------------------------------------------------------
	   #  # 3. XDIS
	   #  # ---------------------------------------------------------
	   #  self.logger.warning(
	   #      "Los decompiladores no pudieron recuperar "
	   #      "el código fuente. Intentando xdis..."
	   #  )

	   #  result = self._decompile_with_xdis(
	   #      pyc_path,
	   #      output_path
	   #  )

	   #  if result.success:
	   #      return result

	   #  # ---------------------------------------------------------
	   #  # 4. DIS — ÚLTIMO RECURSO
	   #  # ---------------------------------------------------------
	   #  self.logger.warning(
	   #      "xdis tampoco pudo generar código fuente. "
	   #      "Usando desensamblado como último recurso..."
	   #  )

	   #  return self._decompile_with_dis(
	   #      pyc_path,
	   #      output_path
	   #  )

    # def _decompile_with_decompyle3(self, pyc_path: str, output_path: str) -> OperationResult:
	   #  """Decompila .pyc usando decompyle3 y genera código Python legible."""
	   #  try:
	   #      from decompyle3.main import decompile_file
	   #      from io import StringIO

	   #      self.logger.info("Intentando decompilar con decompyle3...")

	   #      buffer = StringIO()

	   #      decompile_file(
	   #          pyc_path,
	   #          outstream=buffer
	   #      )

	   #      source_code = buffer.getvalue()

	   #      if not source_code.strip():
	   #          return OperationResult(
	   #              False,
	   #              "decompyle3 no produjo código fuente"
	   #          )

	   #      with open(output_path, "w", encoding="utf-8") as f:
	   #          f.write("# Decompiled with decompyle3\n")
	   #          f.write(f"# Original: {os.path.basename(pyc_path)}\n\n")
	   #          f.write(source_code)

	   #      self.logger.success(
	   #          f"Decompilación con decompyle3 exitosa: {output_path}"
	   #      )

	   #      return OperationResult(
	   #          True,
	   #          "Código Python legible generado con decompyle3",
	   #          {"output": output_path}
	   #      )

	   #  except Exception as e:
	   #      self.logger.warning(
	   #          f"decompyle3 no pudo decompilar: {e}"
	   #      )

	   #      return OperationResult(
	   #          False,
	   #          f"decompyle3 falló: {str(e)}"
	   #      )

    # def _decompile_with_uncompyle6(self, pyc_path: str, output_path: str) -> OperationResult:
	   #  """Decompila .pyc usando uncompyle6."""
	   #  try:
	   #      import uncompyle6

	   #      self.logger.info("Intentando decompilar con uncompyle6...")

	   #      with open(output_path, "w", encoding="utf-8") as output_file:

	   #          uncompyle6.decompile_file(
	   #              pyc_path,
	   #              output_file
	   #          )

	   #      if not os.path.exists(output_path):
	   #          return OperationResult(
	   #              False,
	   #              "uncompyle6 no generó el archivo de salida"
	   #          )

	   #      if os.path.getsize(output_path) == 0:
	   #          return OperationResult(
	   #              False,
	   #              "uncompyle6 generó un archivo vacío"
	   #          )

	   #      self.logger.success(
	   #          f"Decompilación con uncompyle6 exitosa: {output_path}"
	   #      )

	   #      return OperationResult(
	   #          True,
	   #          "Código Python legible generado con uncompyle6",
	   #          {"output": output_path}
	   #      )

	   #  except Exception as e:
	   #      self.logger.warning(
	   #          f"uncompyle6 no pudo decompilar: {e}"
	   #      )

	   #      return OperationResult(
	   #          False,
	   #          f"uncompyle6 falló: {str(e)}"
	   #      )

    def decompile_pyc_to_py(self, pyc_path: str, output_path: str) -> OperationResult:
        """
        Decompila un archivo .pyc intentando primero
        recuperar código fuente Python real.

        Orden:

            1. decompyle3
            2. uncompyle6
            3. xdis
            4. dis como último recurso
        """

        self.logger.info(
            f"Iniciando decompilación: {os.path.basename(pyc_path)}"
        )

        # ---------------------------------------------------------
        # 1. DECOMPYLE3
        # ---------------------------------------------------------
        result = self._decompile_with_decompyle3(
            pyc_path,
            output_path
        )

        if result.success:
            return result

        # ---------------------------------------------------------
        # 2. UNCOM PYLE6
        # ---------------------------------------------------------
        result = self._decompile_with_uncompyle6(
            pyc_path,
            output_path
        )

        if result.success:
            return result

        # ---------------------------------------------------------
        # 3. XDIS
        # ---------------------------------------------------------
        self.logger.warning(
            "decompyle3 y uncompyle6 no pudieron recuperar "
            "el código fuente. Intentando xdis..."
        )

        result = self._decompile_with_xdis(
            pyc_path,
            output_path
        )

        if result.success:
            return result

        # ---------------------------------------------------------
        # 4. DIS — ÚLTIMO RECURSO
        # ---------------------------------------------------------
        self.logger.warning(
            "xdis tampoco pudo generar código fuente. "
            "Usando desensamblado como último recurso..."
        )

        return self._decompile_with_dis(
            pyc_path,
            output_path
        )


    def _decompile_with_decompyle3(self, pyc_path: str, output_path: str) -> OperationResult:
        """
        Decompila .pyc usando decompyle3 y genera
        código Python fuente legible.
        """
        try:
            from decompyle3.main import decompile_file
            from io import StringIO

            self.logger.info(
                "Intentando decompilar con decompyle3..."
            )

            buffer = StringIO()

            decompile_file(
                pyc_path,
                outstream=buffer
            )

            source_code = buffer.getvalue()

            if not source_code.strip():
                return OperationResult(
                    False,
                    "decompyle3 no produjo código fuente"
                )

            with open(
                output_path,
                "w",
                encoding="utf-8"
            ) as f:

                f.write(
                    "# Decompiled with decompyle3\n"
                )

                f.write(
                    f"# Original: "
                    f"{os.path.basename(pyc_path)}\n\n"
                )

                f.write(source_code)

            self.logger.success(
                "Decompilación con decompyle3 exitosa"
            )

            return OperationResult(
                True,
                "Código Python legible generado con decompyle3",
                {
                    "output": output_path
                }
            )

        except Exception as e:

            self.logger.warning(
                f"decompyle3 no pudo decompilar: {e}"
            )

            return OperationResult(
                False,
                f"decompyle3 falló: {str(e)}"
            )


    def _decompile_with_uncompyle6(self, pyc_path: str, output_path: str) -> OperationResult:
        """
        Decompila .pyc usando uncompyle6.
        """
        try:
            import uncompyle6

            self.logger.info(
                "Intentando decompilar con uncompyle6..."
            )

            with open(
                output_path,
                "w",
                encoding="utf-8"
            ) as output_file:

                uncompyle6.decompile_file(
                    pyc_path,
                    output_file
                )

            if not os.path.exists(output_path):
                return OperationResult(
                    False,
                    "uncompyle6 no generó el archivo de salida"
                )

            if os.path.getsize(output_path) == 0:
                return OperationResult(
                    False,
                    "uncompyle6 generó un archivo vacío"
                )

            self.logger.success(
                "Decompilación con uncompyle6 exitosa"
            )

            return OperationResult(
                True,
                "Código Python legible generado con uncompyle6",
                {
                    "output": output_path
                }
            )

        except Exception as e:

            self.logger.warning(
                f"uncompyle6 no pudo decompilar: {e}"
            )

            return OperationResult(
                False,
                f"uncompyle6 falló: {str(e)}"
            )

    def _decompile_with_xdis(self, pyc_path: str, output_path: str) -> OperationResult:
        """Usa xdis para desensamblar el bytecode"""
        try:
            # Cargar el módulo con xdis
            version, timestamp, magic_int, co, is_pypy, source_size = load_module(pyc_path)
            
            # Desensamblar a string
            from io import StringIO
            output = StringIO()
            
            # Configurar xdis para output
            import xdis
            xdis.disassemble(co, output)
            
            # Guardar resultado
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(f"# Descompilado con xdis (Python {version})\n")
                f.write(f"# Archivo original: {os.path.basename(pyc_path)}\n\n")
                f.write(output.getvalue())
            
            self.logger.success("Descompilación con xdis completada")
            return OperationResult(True, "Descompilación exitosa con xdis", 
                                 {'output': output_path})
        
        except Exception as e:
            self.logger.warning(f"xdis falló: {e}, usando fallback nativo")
            return self._decompile_with_dis(pyc_path, output_path)
    
    def _decompile_with_dis(self, pyc_path: str, output_path: str) -> OperationResult:
        """Fallback usando solo dis de la librería estándar - CORREGIDO"""
        try:
            with open(pyc_path, 'rb') as f:
                data = f.read()
            
            # Detectar versión y header size
            version = PycUtils.detect_python_version(data)
            
            if version:
                header_size = PycUtils.get_header_size(version)
                self.logger.info(f"Detectado Python {version[0]}.{version[1]}, header: {header_size} bytes")
            else:
                # Intentar detectar si es marshal crudo
                if PycUtils.is_raw_marshal(data):
                    header_size = 0  # Sin header
                    self.logger.warning("Código marshal sin header detectado")
                else:
                    header_size = 16  # Default moderno
                    self.logger.warning(f"Usando header default de {header_size} bytes")
            
            # Extraer código marshal
            marshal_data = data[header_size:]
            
            # Cargar código
            code = marshal.loads(marshal_data)
            
            # Desensamblar
            from io import StringIO
            output = StringIO()
            dis.dis(code, file=output)
            
            # Guardar
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(f"# Desensamblado con dis (Python {sys.version_info.major}.{sys.version_info.minor})\n")
                f.write(f"# Archivo original: {os.path.basename(pyc_path)}\n")
                if version:
                    f.write(f"# Versión detectada: Python {version[0]}.{version[1]}\n")
                f.write("\n")
                f.write(output.getvalue())
            
            self.logger.success("Desensamblado completado")
            return OperationResult(True, "Desensamblado exitoso (bytecode legible)", 
                                 {'output': output_path})
        
        except Exception as e:
            return OperationResult(False, f"Error en desensamblado: {str(e)}")

# =============================================================================
# MOTOR DE OFUSCACIÓN
# =============================================================================

class ObfuscationEngine(QObject):
    def __init__(self, logger: Logger):
        super().__init__()
        self.logger = logger

    # -------------------------------------------------------------------------
    # PYARMOR 9.x
    # -------------------------------------------------------------------------
    def obfuscate_with_pyarmor(
        self,
        source_path: str,
        output_dir: str
    ) -> OperationResult:
        """Ofusca usando PyArmor 9.x si está instalado."""

        try:
            os.makedirs(
                output_dir,
                exist_ok=True
            )

            # -------------------------------------------------------------
            # COMPROBAR PYARMOR
            # -------------------------------------------------------------
            self.logger.info(
                "Comprobando disponibilidad de PyArmor..."
            )

            result = subprocess.run(
                [
                    'pyarmor',
                    '--version'
                ],
                stdin=subprocess.DEVNULL,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                creationflags=(
                    subprocess.CREATE_NO_WINDOW
                    if sys.platform.startswith('win')
                    else 0
                )
            )

            if result.returncode != 0:

                self.logger.warning(
                    "PyArmor no está disponible. "
                    "Se utilizará la ofuscación interna."
                )

                return self._obfuscate_custom(
                    source_path,
                    output_dir
                )

            # -------------------------------------------------------------
            # OBTENER VERSIÓN
            # -------------------------------------------------------------
            version_output = (
                result.stdout.strip()
                or result.stderr.strip()
            )

            self.logger.info(
                f"PyArmor detectado: {version_output}"
            )

            # -------------------------------------------------------------
            # COMPROBAR QUE ES PYARMOR 9.x
            # -------------------------------------------------------------
            pyarmor_major = None

            match = re.search(
                r'Pyarmor\s+(\d+)\.',
                version_output,
                re.IGNORECASE
            )

            if match:
                pyarmor_major = int(
                    match.group(1)
                )

            if pyarmor_major != 9:

                self.logger.warning(
                    "La versión detectada de PyArmor "
                    "no corresponde a la rama 9.x."
                )

                self.logger.info(
                    "Activando ofuscación interna "
                    "de PyReverse Pro..."
                )

                return self._obfuscate_custom(
                    source_path,
                    output_dir
                )

            # -------------------------------------------------------------
            # PYARMOR 9.x
            # -------------------------------------------------------------
            self.logger.info(
                "Iniciando ofuscación mediante "
                "PyArmor 9.x..."
            )

            # -------------------------------------------------------------
            # COMANDO PYARMOR 9.x
            #
            # pyarmor gen -O <salida> <archivo.py>
            # -------------------------------------------------------------
            cmd = [
                'pyarmor',
                'gen',
                '-O',
                output_dir,
                source_path
            ]

            self.logger.info(
                "Ejecutando PyArmor 9.x..."
            )

            process = subprocess.run(
                cmd,
                stdin=subprocess.DEVNULL,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                creationflags=(
                    subprocess.CREATE_NO_WINDOW
                    if sys.platform.startswith('win')
                    else 0
                )
            )

            # -------------------------------------------------------------
            # MOSTRAR SALIDA DE PYARMOR
            # -------------------------------------------------------------
            if process.stdout:

                for line in process.stdout.splitlines():

                    line = line.strip()

                    if line:
                        self.logger.info(
                            f"PyArmor: {line}"
                        )

            if process.stderr:

                for line in process.stderr.splitlines():

                    line = line.strip()

                    if line:
                        self.logger.warning(
                            f"PyArmor: {line}"
                        )

            # -------------------------------------------------------------
            # COMPROBAR CÓDIGO DE RETORNO
            # -------------------------------------------------------------
            if process.returncode != 0:

                self.logger.warning(
                    "PyArmor no pudo completar "
                    "la ofuscación."
                )

                self.logger.info(
                    "Activando ofuscación interna "
                    "de PyReverse Pro..."
                )

                return self._obfuscate_custom(
                    source_path,
                    output_dir
                )

            # -------------------------------------------------------------
            # VERIFICAR ARCHIVO GENERADO
            # -------------------------------------------------------------
            source_name = os.path.basename(
                source_path
            )

            generated_path = os.path.join(
                output_dir,
                source_name
            )

            # -------------------------------------------------------------
            # PYARMOR PUEDE GENERAR LA SALIDA EN
            # UNA ESTRUCTURA DIFERENTE.
            #
            # Primero buscamos exactamente el archivo
            # esperado.
            # -------------------------------------------------------------
            if not os.path.isfile(
                generated_path
            ):

                generated_candidates = []

                for root, dirs, files in os.walk(
                    output_dir
                ):

                    for filename in files:

                        if filename == source_name:

                            generated_candidates.append(
                                os.path.join(
                                    root,
                                    filename
                                )
                            )

                if generated_candidates:

                    generated_path = (
                        generated_candidates[0]
                    )

                else:

                    self.logger.warning(
                        "PyArmor terminó sin errores, "
                        "pero no se encontró el archivo "
                        "Python ofuscado generado."
                    )

                    self.logger.info(
                        "Activando ofuscación interna "
                        "de PyReverse Pro..."
                    )

                    return self._obfuscate_custom(
                        source_path,
                        output_dir
                    )

            # -------------------------------------------------------------
            # BUSCAR RUNTIME DE PYARMOR
            # -------------------------------------------------------------
            runtime_dirs = []

            for root, dirs, files in os.walk(
                output_dir
            ):

                for dirname in dirs:

                    if dirname.startswith(
                        'pyarmor_runtime_'
                    ):

                        runtime_dirs.append(
                            os.path.join(
                                root,
                                dirname
                            )
                        )

            # -------------------------------------------------------------
            # INFORMACIÓN DEL RUNTIME
            # -------------------------------------------------------------
            if runtime_dirs:

                for runtime_dir in runtime_dirs:

                    self.logger.info(
                        "Runtime de PyArmor encontrado: "
                        f"{runtime_dir}"
                    )

            else:

                self.logger.warning(
                    "No se encontró un directorio "
                    "pyarmor_runtime_* en la salida."
                )

            # -------------------------------------------------------------
            # ÉXITO
            # -------------------------------------------------------------
            self.logger.success(
                "Ofuscación con PyArmor 9.x "
                "completada correctamente."
            )

            return OperationResult(
                True,
                "Ofuscación con PyArmor "
                "completada",
                {
                    'output': generated_path,
                    'output_dir': output_dir,
                    'method': 'PyArmor 9.x',
                    'source': source_path,
                    'runtime': runtime_dirs
                }
            )

        # -----------------------------------------------------------------
        # PYARMOR NO ENCONTRADO
        # -----------------------------------------------------------------
        except FileNotFoundError:

            self.logger.warning(
                "PyArmor no está instalado "
                "o no está disponible en PATH."
            )

            self.logger.info(
                "Activando ofuscación interna..."
            )

            return self._obfuscate_custom(
                source_path,
                output_dir
            )

        # -----------------------------------------------------------------
        # ERROR GENERAL
        # -----------------------------------------------------------------
        except Exception as e:

            self.logger.warning(
                f"Error ejecutando PyArmor: {str(e)}"
            )

            self.logger.info(
                "Activando ofuscación interna "
                "de PyReverse Pro..."
            )

            return self._obfuscate_custom(
                source_path,
                output_dir
            )

    # -------------------------------------------------------------------------
    # OFUSCACIÓN INTERNA
    # -------------------------------------------------------------------------
    def _obfuscate_custom(
        self,
        source_path: str,
        output_dir: str
    ) -> OperationResult:
        """Ofuscación interna de PyReverse Pro LITE."""

        try:
            self.logger.info(
                "Usando ofuscación interna de PyReverse Pro..."
            )

            os.makedirs(
                output_dir,
                exist_ok=True
            )

            # -------------------------------------------------------------
            # LEER CÓDIGO FUENTE
            # -------------------------------------------------------------
            with open(
                source_path,
                'r',
                encoding='utf-8'
            ) as f:
                code = f.read()

            # -------------------------------------------------------------
            # ELIMINAR CABECERAS DEL DECOMPILADOR
            # -------------------------------------------------------------
            lines = code.splitlines()
            cleaned_lines = []

            for line in lines:

                stripped = line.strip()

                if stripped.startswith(
                    "# Decompiled with"
                ):
                    continue

                if stripped.startswith(
                    "# Original:"
                ):
                    continue

                if stripped.startswith(
                    "# decompyle3 version"
                ):
                    continue

                if stripped.startswith(
                    "# Python bytecode version"
                ):
                    continue

                if stripped.startswith(
                    "# Decompiled from:"
                ):
                    continue

                if stripped.startswith(
                    "# Embedded file name:"
                ):
                    continue

                if (
                    stripped.startswith("# global ")
                    and "Warning:" in stripped
                ):
                    continue

                cleaned_lines.append(
                    line
                )

            code = "\n".join(
                cleaned_lines
            ).strip()

            if not code:

                return OperationResult(
                    False,
                    "No hay código Python válido "
                    "para ofuscar"
                )

            # -------------------------------------------------------------
            # COMPRESIÓN + CODIFICACIÓN
            # -------------------------------------------------------------
            import zlib
            import base64

            compressed = zlib.compress(
                code.encode("utf-8"),
                level=9
            )

            encoded = base64.b85encode(
                compressed
            ).decode("ascii")

            # -------------------------------------------------------------
            # DIVIDIR LA CARGA
            # -------------------------------------------------------------
            chunk_size = 120

            chunks = [
                encoded[i:i + chunk_size]
                for i in range(
                    0,
                    len(encoded),
                    chunk_size
                )
            ]

            chunks_text = ",\n".join(
                f'    "{chunk}"'
                for chunk in chunks
            )

            # -------------------------------------------------------------
            # GENERAR CARGADOR
            # -------------------------------------------------------------
            obfuscated = f'''# =============================================================================
# PyReverse Pro LITE - Obfuscated Source
# =============================================================================

import base64
import zlib

_DATA = (
{chunks_text}
)

exec(
    compile(
        zlib.decompress(
            base64.b85decode("".join(_DATA))
        ).decode("utf-8"),
        "<PyReverse-Pro>",
        "exec"
    )
)
'''

            # -------------------------------------------------------------
            # SALIDA
            # -------------------------------------------------------------
            output_path = os.path.join(
                output_dir,
                os.path.basename(source_path)
            )

            with open(
                output_path,
                'w',
                encoding='utf-8'
            ) as f:
                f.write(
                    obfuscated
                )

            self.logger.success(
                "Ofuscación interna completada "
                "correctamente."
            )

            return OperationResult(
                True,
                "Ofuscación interna completada",
                {
                    'output': output_path,
                    'method': 'PyReverse Pro Internal',
                    'source_size': len(code),
                    'encoded_size': len(encoded)
                }
            )

        except Exception as e:

            self.logger.error(
                f"Error en ofuscación interna: {str(e)}"
            )

            return OperationResult(
                False,
                f"Error en ofuscación: {str(e)}"
            )

##====================================================================================
##--->>> Sugunda Prueva del Codigo para Ofuscar
##====================================================================================

# class ObfuscationEngine(QObject):
#     def __init__(self, logger: Logger):
#         super().__init__()
#         self.logger = logger

#     # -------------------------------------------------------------------------
#     # PYARMOR
#     # -------------------------------------------------------------------------
#     def obfuscate_with_pyarmor(
#         self,
#         source_path: str,
#         output_dir: str
#     ) -> OperationResult:
#         """Ofusca usando PyArmor si está instalado."""

#         try:
#             os.makedirs(output_dir, exist_ok=True)

#             # -------------------------------------------------------------
#             # COMPROBAR PYARMOR
#             # -------------------------------------------------------------
#             self.logger.info("Comprobando disponibilidad de PyArmor...")

#             result = subprocess.run(
#                 ['pyarmor', '--version'],
#                 capture_output=True,
#                 text=True
#             )

#             if result.returncode != 0:
#                 self.logger.warning(
#                     "PyArmor no está disponible. "
#                     "Se utilizará la ofuscación interna."
#                 )

#                 return self._obfuscate_custom(
#                     source_path,
#                     output_dir
#                 )

#             # -------------------------------------------------------------
#             # PYARMOR DISPONIBLE
#             # -------------------------------------------------------------
#             version = result.stdout.strip()

#             self.logger.info(
#                 f"PyArmor detectado: {version}"
#             )

#             self.logger.info(
#                 "Iniciando ofuscación mediante PyArmor..."
#             )

#             cmd = [
#                 'pyarmor',
#                 'obfuscate',
#                 '--output',
#                 output_dir,
#                 source_path
#             ]

#             process = subprocess.run(
#                 cmd,
#                 capture_output=True,
#                 text=True
#             )

#             # -------------------------------------------------------------
#             # ÉXITO
#             # -------------------------------------------------------------
#             if process.returncode == 0:

#                 self.logger.success(
#                     "Ofuscación con PyArmor completada."
#                 )

#                 return OperationResult(
#                     True,
#                     "Ofuscación con PyArmor completada",
#                     {
#                         'output_dir': output_dir,
#                         'method': 'PyArmor',
#                         'source': source_path
#                     }
#                 )

#             # -------------------------------------------------------------
#             # FALLBACK
#             # -------------------------------------------------------------
#             self.logger.warning(
#                 "PyArmor no pudo completar la operación."
#             )

#             if process.stderr:
#                 self.logger.warning(
#                     process.stderr.strip()
#                 )

#             self.logger.info(
#                 "Activando ofuscación interna de PyReverse Pro..."
#             )

#             return self._obfuscate_custom(
#                 source_path,
#                 output_dir
#             )

#         except FileNotFoundError:

#             self.logger.warning(
#                 "PyArmor no está instalado o no está en PATH."
#             )

#             return self._obfuscate_custom(
#                 source_path,
#                 output_dir
#             )

#         except Exception as e:

#             self.logger.warning(
#                 f"Error ejecutando PyArmor: {str(e)}"
#             )

#             self.logger.info(
#                 "Activando ofuscación interna..."
#             )

#             return self._obfuscate_custom(
#                 source_path,
#                 output_dir
#             )

#     # -------------------------------------------------------------------------
#     # OFUSCACIÓN INTERNA
#     # -------------------------------------------------------------------------
#     def _obfuscate_custom(
#         self,
#         source_path: str,
#         output_dir: str
#     ) -> OperationResult:
#         """Ofuscación interna de PyReverse Pro LITE."""

#         try:
#             self.logger.info(
#                 "Usando ofuscación interna de PyReverse Pro..."
#             )

#             os.makedirs(output_dir, exist_ok=True)

#             # -------------------------------------------------------------
#             # LEER CÓDIGO FUENTE
#             # -------------------------------------------------------------
#             with open(
#                 source_path,
#                 'r',
#                 encoding='utf-8'
#             ) as f:
#                 code = f.read()

#             # -------------------------------------------------------------
#             # ELIMINAR CABECERAS DEL DECOMPILADOR
#             # -------------------------------------------------------------
#             lines = code.splitlines()
#             cleaned_lines = []

#             for line in lines:

#                 stripped = line.strip()

#                 if stripped.startswith("# Decompiled with"):
#                     continue

#                 if stripped.startswith("# Original:"):
#                     continue

#                 if stripped.startswith("# decompyle3 version"):
#                     continue

#                 if stripped.startswith("# Python bytecode version"):
#                     continue

#                 if stripped.startswith("# Decompiled from:"):
#                     continue

#                 if stripped.startswith("# Embedded file name:"):
#                     continue

#                 if (
#                     stripped.startswith("# global ")
#                     and "Warning:" in stripped
#                 ):
#                     continue

#                 cleaned_lines.append(line)

#             code = "\n".join(cleaned_lines).strip()

#             if not code:
#                 return OperationResult(
#                     False,
#                     "No hay código Python válido para ofuscar"
#                 )

#             # -------------------------------------------------------------
#             # COMPRESIÓN + CODIFICACIÓN
#             # -------------------------------------------------------------
#             import zlib
#             import base64

#             compressed = zlib.compress(
#                 code.encode("utf-8"),
#                 level=9
#             )

#             encoded = base64.b85encode(
#                 compressed
#             ).decode("ascii")

#             # -------------------------------------------------------------
#             # DIVIDIR LA CARGA
#             # -------------------------------------------------------------
#             chunk_size = 120

#             chunks = [
#                 encoded[i:i + chunk_size]
#                 for i in range(
#                     0,
#                     len(encoded),
#                     chunk_size
#                 )
#             ]

#             chunks_text = ",\n".join(
#                 f'    "{chunk}"'
#                 for chunk in chunks
#             )

#             # -------------------------------------------------------------
#             # GENERAR CARGADOR
#             # -------------------------------------------------------------
#             obfuscated = f'''# =============================================================================
# # PyReverse Pro LITE - Obfuscated Source
# # =============================================================================

# import base64
# import zlib

# _DATA = (
# {chunks_text}
# )

# exec(
#     compile(
#         zlib.decompress(
#             base64.b85decode("".join(_DATA))
#         ).decode("utf-8"),
#         "<PyReverse-Pro>",
#         "exec"
#     )
# )
# '''

#             # -------------------------------------------------------------
#             # SALIDA
#             # -------------------------------------------------------------
#             output_path = os.path.join(
#                 output_dir,
#                 os.path.basename(source_path)
#             )

#             with open(
#                 output_path,
#                 'w',
#                 encoding='utf-8'
#             ) as f:
#                 f.write(obfuscated)

#             self.logger.success(
#                 "Ofuscación interna completada correctamente."
#             )

#             return OperationResult(
#                 True,
#                 "Ofuscación interna completada",
#                 {
#                     'output': output_path,
#                     'method': 'PyReverse Pro Internal',
#                     'source_size': len(code),
#                     'encoded_size': len(encoded)
#                 }
#             )

#         except Exception as e:

#             self.logger.error(
#                 f"Error en ofuscación interna: {str(e)}"
#             )

#             return OperationResult(
#                 False,
#                 f"Error en ofuscación: {str(e)}"
#             )


# =============================================================================
# VENTANA PRINCIPAL
# =============================================================================

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PyReverse Pro LITE - Python Puro")
        ### self.setMinimumSize(1200, 800)
        self.center_on_screen()

        # Icono
        icon_path = Path_Assets.resource_path("Ico\\Ico.ico")
        if os.path.exists(icon_path):
            self.setWindowIcon(QIcon(icon_path))
        
        self.logger = Logger()
        self.decompiler = DecompilerEngine(self.logger)
        self.obfuscator = ObfuscationEngine(self.logger)
        self.current_file = None
        self.current_file_type = FileType.UNKNOWN
        
        self._setup_ui()
        self._connect_signals()
        self._apply_theme()
        self._show_welcome()
        
        # Atajos
        QShortcut(QKeySequence('F1'), self).activated.connect(self.show_app_info)
        # Atajos DE tECLADO
        QShortcut(QKeySequence('Ctrl+K'), self, activated=self.show_shortcuts)

        self.show_app_info()
    
    def _setup_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        
        main_layout = QVBoxLayout(central)
        main_layout.setSpacing(10)
        main_layout.setContentsMargins(5, 5, 5, 5)
        
        # Header
        header = self._create_header()
        main_layout.addWidget(header)
        
        # Splitter
        splitter = QSplitter(Qt.Vertical)
        
        top_panel = self._create_control_panel()
        splitter.addWidget(top_panel)

        top_panel.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Maximum)
        
        log_panel = self._create_log_panel()
        splitter.addWidget(log_panel)
        
        ## splitter.setSizes([450, 300])
        ## main_layout.addWidget(splitter)

        splitter.setSizes([340, 410])
        splitter.setStretchFactor(0, 0)
        splitter.setStretchFactor(1, 1)
        main_layout.addWidget(splitter)
        
        # Status bar
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        status_text = "Python Puro | xdis: " + ("✓" if XDIS_AVAILABLE else "✗")
        self.status_bar.showMessage(f"Listo | {status_text} | Modo: ETHICAL")
        
        self.progress_bar = QProgressBar()
        self.progress_bar.setMaximumWidth(200)
        self.progress_bar.setVisible(False)
        self.status_bar.addPermanentWidget(self.progress_bar)
    
    def _create_header(self):
        header = QFrame()
        header.setStyleSheet(f"""
            QFrame {{
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 {CyberTheme.BG_TERTIARY}, stop:0.5 {CyberTheme.BG_SECONDARY}, stop:1 {CyberTheme.BG_TERTIARY});
                border-radius: 10px;
                padding: 15px;
                border: 2px solid {CyberTheme.ACCENT_CYAN};
            }}
        """)
        
        layout = QHBoxLayout(header)
        
        title = QLabel("◈ PYREVERSE PRO LITE ◈")
        title.setStyleSheet(f"""
            color: {CyberTheme.ACCENT_CYAN};
            font-size: 28px;
            font-weight: bold;
            font-family: 'Consolas', monospace;
        """)
        layout.addWidget(title)
        
        subtitle = QLabel("Python Puro Edition - Sin Compiladores Externos")
        subtitle.setStyleSheet(f"color: {CyberTheme.TEXT_SECONDARY};")
        layout.addWidget(subtitle)
        
        layout.addStretch()
        
        mode = QLabel("🔒 MODO ÉTICO")
        mode.setStyleSheet(f"""
            color: {CyberTheme.SUCCESS};
            font-weight: bold;
            padding: 5px 15px;
            border: 2px solid {CyberTheme.SUCCESS};
            border-radius: 15px;
        """)
        layout.addWidget(mode)
        
        return header
    
    def _create_control_panel(self):
        panel = QWidget()
        layout = QVBoxLayout(panel)
        
        # Archivo
        file_group = QGroupBox("📁 Selección de Archivo")
        file_layout = QGridLayout(file_group)
        
        self.path_input = QLineEdit()
        self.path_input.setPlaceholderText("Selecciona archivo .exe, .pyc o .py...")
        file_layout.addWidget(QLabel("Archivo:"), 0, 0)
        file_layout.addWidget(self.path_input, 0, 1)
        
        self.browse_btn = QPushButton("🔍 Buscar")
        file_layout.addWidget(self.browse_btn, 0, 2)
        
        self.file_info_label = QLabel("Tipo: No detectado | Python: --")
        self.file_info_label.setStyleSheet(f"color: {CyberTheme.ACCENT_PURPLE};")
        file_layout.addWidget(self.file_info_label, 1, 0, 1, 3)
        
        layout.addWidget(file_group)
        
        # Operaciones
        ops_group = QGroupBox("⚙️ Operaciones")
        ops_layout = QGridLayout(ops_group)
        
        self.extract_btn = QPushButton("📦 Extraer .pyc de .exe")
        self.extract_btn.setEnabled(False)
        
        self.decompile_btn = QPushButton("🔓 Descompilar .pyc → .py")
        self.decompile_btn.setEnabled(False)
        
        self.obfuscate_btn = QPushButton("🛡️ Ofuscar Código")
        self.obfuscate_btn.setEnabled(False)
        self.obfuscate_btn.setObjectName("dangerButton")
        
        self.auto_btn = QPushButton("🤖 Modo Automático")
        self.auto_btn.setStyleSheet(f"background: {CyberTheme.ACCENT_GREEN}; color: {CyberTheme.BG_PRIMARY};")
        self.auto_btn.setEnabled(False)
        
        ops_layout.addWidget(self.extract_btn, 0, 0)
        ops_layout.addWidget(self.decompile_btn, 0, 1)
        ops_layout.addWidget(self.obfuscate_btn, 1, 0)
        ops_layout.addWidget(self.auto_btn, 1, 1)
        
        layout.addWidget(ops_group)
        
        # Salida
        out_group = QGroupBox("📂 Directorio de Salida")
        out_layout = QHBoxLayout(out_group)
        
        self.output_input = QLineEdit()
        self.output_input.setText(os.path.join(os.path.expanduser("~"), "PyReverse_Output"))
        out_layout.addWidget(self.output_input)
        
        self.output_browse_btn = QPushButton("📁 Cambiar")
        out_layout.addWidget(self.output_browse_btn)
        
        layout.addWidget(out_group)
        
        # Info
        info = QLabel("""
        <b>ℹ️ Información:</b><br>
        • Esta versión usa <b>xdis</b> para descompilación (Python puro)<br>
        • No requiere decompyle3, uncompyle6 ni pycdc compilado<br>
        """)
        info.setWordWrap(True)
        info.setStyleSheet(f"color: {CyberTheme.TEXT_SECONDARY}; padding: 10px;")
        layout.addWidget(info)
        
        ###layout.addStretch()
        return panel
    
    def _create_log_panel(self):
        panel = QGroupBox("🖥️ Consola")
        layout = QVBoxLayout(panel)
        
        self.log_area = QPlainTextEdit()
        self.log_area.setReadOnly(True)
        self.log_area.setStyleSheet(f"""
            QPlainTextEdit {{
                background-color: {CyberTheme.BG_PRIMARY};
                color: {CyberTheme.TEXT_PRIMARY};
                border: 2px solid {CyberTheme.BG_TERTIARY};
                border-radius: 8px;
                font-family: 'Consolas', monospace;
            }}
        """)
        layout.addWidget(self.log_area)
        
        toolbar = QHBoxLayout()
        self.clear_btn = QPushButton("🗑️ Limpiar")
        self.save_btn = QPushButton("💾 Guardar")
        toolbar.addWidget(self.clear_btn)
        toolbar.addWidget(self.save_btn)
        toolbar.addStretch()
        
        self.op_status = QLabel("Estado: Listo")
        self.op_status.setStyleSheet(f"color: {CyberTheme.TEXT_MUTED};")
        toolbar.addWidget(self.op_status)
        
        layout.addLayout(toolbar)
        return panel
    
    def _connect_signals(self):
        self.browse_btn.clicked.connect(self._browse_file)
        self.output_browse_btn.clicked.connect(self._browse_output)
        self.clear_btn.clicked.connect(self.log_area.clear)
        self.save_btn.clicked.connect(self._save_logs)
        
        self.extract_btn.clicked.connect(self._on_extract)
        self.decompile_btn.clicked.connect(self._on_decompile)
        self.obfuscate_btn.clicked.connect(self._on_obfuscate)
        self.auto_btn.clicked.connect(self._on_auto)
        
        self.path_input.textChanged.connect(self._on_path_changed)
        self.logger.log_signal.connect(self._append_log)
    
    def _apply_theme(self):
        self.setStyleSheet(STYLESHEET)
        self.log_colors = {
            'INFO': QColor(CyberTheme.INFO),
            'SUCCESS': QColor(CyberTheme.SUCCESS),
            'WARNING': QColor(CyberTheme.WARNING),
            'ERROR': QColor(CyberTheme.ERROR),
        }
    
    def _show_welcome(self):
        welcome = f"""
╔══════════════════════════════════════════════════════════════════════╗
║     PYREVERSE PRO LITE v1.2.0 - Python Puro Edition                  ║
╠══════════════════════════════════════════════════════════════════════╣
║  xdis: {'✓ Disponible' if XDIS_AVAILABLE else '✗ Usando dis nativo'}                                                 ║
║  Extractor: PyInstaller CArchive + PYZ support                       ║
║  Sin compiladores externos necesarios                                ║
╚══════════════════════════════════════════════════════════════════════╝
"""
        self.log_area.setPlainText(welcome)
        self.logger.success("Sistema listo - Python Puro v1.2.0")

    def _append_log(self, message, level='INFO'):
        from PyQt5.QtCore import QTime
        timestamp = QTime.currentTime().toString("hh:mm:ss")
        cursor = self.log_area.textCursor()
        cursor.movePosition(QTextCursor.End)
        
        fmt = QTextCharFormat()
        fmt.setForeground(self.log_colors.get(level, QColor(CyberTheme.TEXT_PRIMARY)))
        
        cursor.insertText(f"[{timestamp}] ", fmt)
        fmt.setForeground(QColor(CyberTheme.TEXT_PRIMARY))
        cursor.insertText(f"{message}\n", fmt)
        self.log_area.setTextCursor(cursor)

    def show_app_info(self):
        dialog = app_info(self)
        dialog.exec_()
    
    def show_shortcuts(self):
        dialog_k = key_info(self)
        dialog_k.exec_()

    def keyPressEvent(self, event):

        if event.key() == Qt.Key_Escape:
        	sys.exit()

        event.accept()

    def center_on_screen(self):
        screen = QApplication.primaryScreen().availableGeometry()
        w, h = 900, 700
        x = (screen.width() - w) // 2
        y = (screen.height() - h) // 2 -15
        self.setGeometry(x, y, w, h)
    
    def _browse_file(self):
        path, _ = QFileDialog.getOpenFileName(self, "Seleccionar Archivo", "", 
                                             "Todos (*);;Ejecutables (*.exe);;Python (*.pyc *.py)")
        if path:
            self.path_input.setText(path)
    
    def _browse_output(self):
        path = QFileDialog.getExistingDirectory(self, "Directorio de Salida", self.output_input.text())
        if path:
            self.output_input.setText(path)
    
    def _on_path_changed(self, path):
        if os.path.exists(path):
            self._analyze_file(path)
    
    def _analyze_file(self, path):
        self.current_file = path
        ftype, version = FileAnalyzer.detect_file_type(path)
        self.current_file_type = ftype
        
        names = {FileType.EXE_PYINSTALLER: "Ejecutable PyInstaller",
                 FileType.PYC: "Bytecode Python", FileType.PY: "Código Fuente"}
        
        vstr = f"{version[0]}.{version[1]}" if version else "--"
        self.file_info_label.setText(f"Tipo: {names.get(ftype, 'Desconocido')} | Python: {vstr}")
        
        self.extract_btn.setEnabled(ftype == FileType.EXE_PYINSTALLER)
        self.decompile_btn.setEnabled(ftype == FileType.PYC)
        self.obfuscate_btn.setEnabled(ftype == FileType.PY)
        self.auto_btn.setEnabled(ftype != FileType.UNKNOWN)
        
        self.logger.info(f"Analizado: {os.path.basename(path)}")
    
    def _on_extract(self):
        self.op_status.setText("Extrayendo...")
        self.progress_bar.setVisible(True)
        self.progress_bar.setRange(0, 0)
        
        out_dir = self.output_input.text()
        os.makedirs(out_dir, exist_ok=True)
        
        # USAR PYINSTXTRACTOR (no el extractor nativo que se cuelga)
        self.worker = WorkerThread(self.extract_with_pyinstxtractor, 
                                   self.current_file, out_dir)
        self.worker.result_signal.connect(self._handle_result)
        self.worker.start()
    
    def _on_decompile(self):
        self.op_status.setText("Descompilando...")
        self.progress_bar.setVisible(True)
        
        out_dir = self.output_input.text()
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, f"{Path(self.current_file).stem}_decompiled.py")
        
        self.worker = WorkerThread(self.decompiler.decompile_pyc_to_py,
                                   self.current_file, out_path)
        self.worker.result_signal.connect(self._handle_result)
        self.worker.start()
    
    def _on_obfuscate(self):
        self.op_status.setText("Ofuscando...")
        self.progress_bar.setVisible(True)
        
        out_dir = os.path.join(self.output_input.text(), "obfuscated")
        
        self.worker = WorkerThread(self.obfuscator.obfuscate_with_pyarmor,
                                   self.current_file, out_dir)
        self.worker.result_signal.connect(self._handle_result)
        self.worker.start()
    
    def _on_auto(self):
        if self.current_file_type == FileType.EXE_PYINSTALLER:
            self._on_extract()
        elif self.current_file_type == FileType.PYC:
            self._on_decompile()
        elif self.current_file_type == FileType.PY:
            self.logger.info("Archivo Python detectado - Use el botón Ofuscar")
    
    def _handle_result(self, result):
        self.progress_bar.setVisible(False)
        self.op_status.setText("Listo")
        
        if result.success:
            self.logger.success(result.message)
            
            # AÑADIR ESTO: Si fue extracción, listar archivos por tamaño
            if result.details and 'output_dir' in result.details:
                self._list_extracted_files(result.details['output_dir'])
            
            QMessageBox.information(self, "Éxito", result.message)
        else:
            self.logger.error(result.message)
            QMessageBox.critical(self, "Error", result.message)
    
    def _save_logs(self):
        path, _ = QFileDialog.getSaveFileName(self, "Guardar Logs", "logs.txt", "*.txt")
        if path:
            with open(path, 'w', encoding='utf-8', errors='ignore') as f:
                f.write(self.log_area.toPlainText())
            self.logger.success("Logs guardados")

    # Lista archivos extraídos:
    def _list_extracted_files(self, output_dir):
        """Lista archivos extraídos ordenados por tamaño"""
        files = []
        for f in os.listdir(output_dir):
            if f.endswith('.pyc'):
                size = os.path.getsize(os.path.join(output_dir, f))
                files.append((size, f))
        
        files.sort(reverse=True)  # Más grandes primero
        self.logger.info("Archivos por tamaño (mayor a menor):")
        for size, name in files[:10]:  # Top 10
            self.logger.info(f"  {name}: {size:,} bytes")

    def extract_with_pyinstxtractor(self, exe_path: str, output_dir: str):
        """Extrae usando pyinstxtractor integrado - compatible con EXE compilado"""
        try:
            import glob
            import io
            import os
            import contextlib
            import importlib.util

            # =========================================================
            # OBTENER RUTA DE PYINSTXTRACTOR
            # =========================================================

            pyinst_path = Path_Assets.resource_path("pyinstxtractor.py")

            if not os.path.exists(pyinst_path):
                self.logger.error(
                    f"No se encontró pyinstxtractor.py: {pyinst_path}"
                )
                return OperationResult(
                    False,
                    "pyinstxtractor.py no encontrado"
                )

            self.logger.info(
                f"Usando pyinstxtractor integrado: {pyinst_path}"
            )

            # =========================================================
            # CARGAR PYINSTXTRACTOR DIRECTAMENTE
            #
            # IMPORTANTE:
            # NO usamos sys.executable
            # NO usamos subprocess
            # NO necesitamos Python instalado externamente
            # =========================================================

            spec = importlib.util.spec_from_file_location(
                "pyinstxtractor_embedded",
                pyinst_path
            )

            if spec is None or spec.loader is None:
                self.logger.error(
                    "No se pudo cargar pyinstxtractor.py"
                )
                return OperationResult(
                    False,
                    "No se pudo cargar pyinstxtractor"
                )

            pyinst_module = importlib.util.module_from_spec(spec)

            spec.loader.exec_module(pyinst_module)

            # =========================================================
            # COMPROBAR CLASE PRINCIPAL
            # =========================================================

            if not hasattr(pyinst_module, "PyInstArchive"):
                self.logger.error(
                    "pyinstxtractor.py no contiene PyInstArchive"
                )
                return OperationResult(
                    False,
                    "Versión incompatible de pyinstxtractor"
                )

            # =========================================================
            # EJECUTAR EXTRACTOR DIRECTAMENTE
            # =========================================================

            self.logger.info(
                "Ejecutando pyinstxtractor dentro de PyReverse Pro..."
            )

            # pyinstxtractor trabaja con rutas relativas para crear
            # la carpeta *_extracted, por eso hacemos que su directorio
            # de trabajo sea nuestro output_dir.
            #
            # Guardamos el directorio actual para restaurarlo después.

            previous_cwd = os.getcwd()

            stdout_buffer = io.StringIO()
            stderr_buffer = io.StringIO()

            try:

                os.chdir(output_dir)

                arch = pyinst_module.PyInstArchive(exe_path)

                # -----------------------------------------------------
                # ABRIR ARCHIVO
                # -----------------------------------------------------

                if not arch.open():
                    return OperationResult(
                        False,
                        "pyinstxtractor no pudo abrir el archivo"
                    )

                # -----------------------------------------------------
                # VALIDAR PYINSTALLER
                # -----------------------------------------------------

                if not arch.checkFile():
                    arch.close()

                    return OperationResult(
                        False,
                        "El archivo no parece ser un ejecutable PyInstaller"
                    )

                # -----------------------------------------------------
                # LEER INFORMACIÓN DEL CARCHIVE
                # -----------------------------------------------------

                if not arch.getCArchiveInfo():
                    arch.close()

                    return OperationResult(
                        False,
                        "No se pudo leer el CArchive de PyInstaller"
                    )

                # -----------------------------------------------------
                # EXTRAER
                # -----------------------------------------------------

                with contextlib.redirect_stdout(stdout_buffer), \
                     contextlib.redirect_stderr(stderr_buffer):

                    arch.parseTOC()
                    arch.extractFiles()

                arch.close()

            except Exception:

                try:
                    arch.close()
                except Exception:
                    pass

                raise

            finally:

                # -----------------------------------------------------
                # RESTAURAR DIRECTORIO ORIGINAL
                # -----------------------------------------------------

                os.chdir(previous_cwd)

            # =========================================================
            # MOSTRAR LOG DE PYINSTXTRACTOR
            # =========================================================

            stdout_text = stdout_buffer.getvalue()
            stderr_text = stderr_buffer.getvalue()

            if stdout_text:

                for line in stdout_text.splitlines():

                    if line.strip():
                        self.logger.info(
                            f"  {line.strip()}"
                        )

            if stderr_text:

                for line in stderr_text.splitlines():

                    if line.strip():
                        self.logger.warning(
                            f"  {line.strip()}"
                        )

            # =========================================================
            # BUSCAR DIRECTORIO EXTRAÍDO
            # =========================================================

            exe_name = os.path.basename(exe_path)

            extracted_dir = os.path.join(
                output_dir,
                exe_name + "_extracted"
            )

            if not os.path.exists(extracted_dir):

                possible_dirs = glob.glob(
                    os.path.join(
                        output_dir,
                        "*_extracted"
                    )
                )

                if possible_dirs:

                    extracted_dir = possible_dirs[0]

                else:

                    self.logger.error(
                        "No se encontró carpeta extraída"
                    )

                    return OperationResult(
                        False,
                        "No se encontró carpeta extraída"
                    )

            # =========================================================
            # BUSCAR ARCHIVOS PYC
            # =========================================================

            self.logger.info(
                f"Directorio extraído: {extracted_dir}"
            )

            pyc_files = glob.glob(
                os.path.join(
                    extracted_dir,
                    "**",
                    "*.pyc"
                ),
                recursive=True
            )

            self.logger.success(
                f"Extraídos {len(pyc_files)} archivos .pyc"
            )

            # =========================================================
            # RESULTADO
            # =========================================================

            return OperationResult(
                True,
                (
                    f"Extracción completada. "
                    f"{len(pyc_files)} archivos .pyc "
                    f"en: {extracted_dir}"
                ),
                {
                    'output_dir': extracted_dir,
                    'files': pyc_files
                }
            )

        except Exception as e:

            self.logger.error(
                f"Error pyinstxtractor: {str(e)}"
            )

            return OperationResult(
                False,
                f"Error: {str(e)}"
            )

    # def extract_with_pyinstxtractor(self, exe_path: str, output_dir: str):
    #     """Extrae usando pyinstxtractor - VERSIÓN SIMPLE Y FUNCIONAL"""
    #     try:
    #         import shutil
    #         import glob
            
    #         # Obtener ruta a pyinstxtractor
    #         pyinst_path = Path_Assets.resource_path("pyinstxtractor.py")
            
    #         if not os.path.exists(pyinst_path):
    #             self.logger.error("No se encontró pyinstxtractor.py")
    #             return OperationResult(False, "pyinstxtractor no encontrado")
            
    #         self.logger.info(f"Usando pyinstxtractor: {pyinst_path}")
            
    #         # Ejecutar pyinstxtractor DIRECTAMENTE sobre el archivo
    #         # El truco: ejecutarlo desde el directorio de salida, no desde temp
    #         cmd = [sys.executable, pyinst_path, exe_path]
            
    #         self.logger.info("Ejecutando pyinstxtractor...")
    #         self.logger.info(f"  Comando: {' '.join(cmd)}")
            
    #         # Ejecutar con timeout de 60 segundos
    #         result = subprocess.run(
    #             cmd,
    #             capture_output=True,
    #             text=True,
    #             cwd=output_dir,  # <-- Trabajar directamente en el directorio de salida
    #             timeout=60       # <-- Timeout para evitar que se cuelgue
    #         )
            
    #         # Log de salida
    #         if result.stdout:
    #             for line in result.stdout.split('\n'):
    #                 if line.strip():
    #                     self.logger.info(f"  {line.strip()}")
            
    #         if result.returncode != 0:
    #             error_msg = result.stderr if result.stderr else "Error desconocido"
    #             self.logger.error(f"Error pyinstxtractor: {error_msg}")
    #             return OperationResult(False, f"pyinstxtractor falló: {error_msg[:200]}")
            
    #         # Buscar el directorio extraído que creó pyinstxtractor
    #         exe_name = os.path.basename(exe_path)
    #         extracted_dir = os.path.join(output_dir, exe_name + "_extracted")
            
    #         if not os.path.exists(extracted_dir):
    #             # Buscar cualquier directorio _extracted en el output_dir
    #             possible_dirs = glob.glob(os.path.join(output_dir, "*_extracted"))
    #             if possible_dirs:
    #                 extracted_dir = possible_dirs[0]
    #             else:
    #                 return OperationResult(False, "No se encontró carpeta extraída")
            
    #         self.logger.info(f"Directorio extraído: {extracted_dir}")
            
    #         # Contar archivos .pyc
    #         pyc_files = glob.glob(os.path.join(extracted_dir, "**", "*.pyc"), recursive=True)
            
    #         self.logger.success(f"Extraídos {len(pyc_files)} archivos .pyc")
            
    #         return OperationResult(
    #             True,
    #             f"Extracción completada. {len(pyc_files)} archivos .pyc en: {extracted_dir}",
    #             {'output_dir': extracted_dir, 'files': pyc_files}
    #         )
                
    #     except subprocess.TimeoutExpired:
    #         self.logger.error("pyinstxtractor tardó demasiado (timeout)")
    #         return OperationResult(False, "Timeout: pyinstxtractor tardó más de 60 segundos")
    #     except Exception as e:
    #         self.logger.error(f"Error: {str(e)}")
    #         return OperationResult(False, f"Error: {str(e)}")
##=========================================================================================
##=========================================================================================
class app_info(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.setWindowFlags(
            self.windowFlags() &
            ~Qt.WindowContextHelpButtonHint
        )

        self.setWindowTitle(
            "🔬 PyReverse Pro LITE — Información"
        )

        self.setFixedSize(620, 540)
        self.setModal(True)

        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)

        # =====================================================
        # TÍTULO
        # =====================================================

        title = QLabel(
            "🔬 PyReverse Pro LITE"
        )

        title.setAlignment(Qt.AlignCenter)

        title.setStyleSheet("""
            font-size: 16pt;
            font-weight: bold;
            color: #00c3ff;
        """)

        layout.addWidget(title)

        # =====================================================
        # INFORMACIÓN
        # =====================================================

        info_text = QTextEdit()
        info_text.setReadOnly(True)

        info_text.setText('''
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
          🔬 PyReverse Pro LITE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Desarrollado por: 👉 Cristian M. Veliz Cano
Versión: V-1.2.0
Lenguaje: Python 3.8+
Interfaz: PyQt5
Motor: xdis / Decompyle3 / Uncompyle6
Licencia: MIT

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
        🔎 INGENIERÍA INVERSA
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

PyReverse Pro LITE permite analizar y
recuperar código Python desde determinados
ejecutables y archivos de bytecode.

Flujo principal:

    EXE → PYC → PY

✅ Extracción desde ejecutables Python
✅ Detección de archivos PYC
✅ Reparación de cabeceras PYC
✅ Recuperación de bytecode
✅ Decompilación a código Python legible
✅ Registro detallado del proceso

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
          🛡️ PROTECCIÓN DE CÓDIGO
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

El proyecto también incorpora herramientas
para proteger código Python mediante
ofuscación.

Métodos disponibles:

✅ PyArmor 9.x, si está instalado
✅ Ofuscación interna de PyReverse Pro
✅ Compresión y transformación del código
✅ Ejecución mediante cargador protegido

Flujo:

    PY → OFUSCACIÓN → PY PROTEGIDO

PyArmor es una dependencia externa opcional.
Su uso está sujeto a su propia licencia.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
           ⚙️ FUNCIONAMIENTO
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

El programa intenta utilizar el método más
adecuado disponible en el sistema.

Para la decompilación:

    1. Decompyle3
    2. Uncompyle6
    3. Xdis
    4. Desensamblado de respaldo

Para la protección:

    1. PyArmor 9.x
    2. Motor interno de PyReverse Pro

Si una herramienta externa no está disponible
o no puede procesar el archivo, PyReverse Pro
puede recurrir a sus mecanismos internos.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
              📂 ARCHIVOS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Entrada:

    • EXE
    • PYC
    • PY

Salida:

    • PY recuperado
    • PY protegido
    • Archivos de soporte / Runtime

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
             ⚠️ IMPORTANTE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Esta herramienta tiene fines educativos,
de análisis, investigación y protección
de software.

Utilícela únicamente sobre software que
tenga autorización para analizar, modificar
o proteger.

La decompilación no garantiza recuperar
exactamente el código fuente original.

Los comentarios, nombres, formato y ciertos
elementos del programa pueden no recuperarse.

La ofuscación dificulta el análisis, pero no
constituye una protección criptográfica
absoluta.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
               🎯 OBJETIVO
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

PyReverse Pro LITE nace como un laboratorio
práctico para comprender dos lados del
software:

        🔎 ANALIZAR
             ↕
        🛡️ PROTEGER

Una herramienta para aprender cómo se puede
examinar software y, al mismo tiempo,
cómo se puede dificultar su análisis.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
              ⌨️ CONTROLES
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

⌨️ F1  = Información
⌨️ Ctrl+K = Atajos
⌨️ ESC = Cerrar

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
          © 2026 Cristian M. Veliz Cano
             Open Source • MIT
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
        ''')

        info_text.setStyleSheet("""
            QTextEdit {
                background-color: #111118;
                color: #F1F1F1;
                border: 1px solid #00c3ff;
                border-radius: 5px;
                padding: 8px;
                font-size: 10pt;
            }
        """)

        layout.addWidget(info_text)

        # =====================================================
        # BOTÓN CERRAR
        # =====================================================

        close_button = QPushButton(
            "Cerrar"
        )

        close_button.clicked.connect(
            self.close
        )

        close_button.setStyleSheet("""
            QPushButton {
                background-color: #1a1a2e;
                color: white;
                border: 1px solid #00c3ff;
                border-radius: 5px;
                padding: 8px;
            }

            QPushButton:hover {
                background-color: #00c3ff;
                color: black;
            }
        """)

        layout.addWidget(close_button)

##====================================================================================
## Clase Mostrar la Info, del Soft, en una Ventanita Emergente, enforma de Dialogo
##====================================================================================
class key_info(QDialog):

    def __init__(self, parent=None):
        super().__init__(parent)

        #-> Forma Uno (1)
        self.setWindowFlags(
            self.windowFlags() &
            ~Qt.WindowContextHelpButtonHint
        )

        #-> Forma Dos (2)
        # self.setWindowFlags(
        #     Qt.Dialog | Qt.WindowCloseButtonHint
        # )

        self.setWindowTitle("Atajo de Teclas")
        self.setFixedSize(520, 420)
        self.setModal(True)

        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)

        # --- Título ---
        title = QLabel("⌨️ Atajo de Teclas")
        title.setAlignment(Qt.AlignCenter)

        title.setStyleSheet("""
            QLabel {
                font-size: 16pt;
                font-weight: bold;
                color: #00A3FF;
            }
        """)

        layout.addWidget(title)

        # --- Texto informativo ---
        info_text = QTextEdit()
        info_text.setReadOnly(True)

        info_text.setText("""
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
        ⌨️ ATAJOS DEL TECLADO
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📎 F1
• Mostrar información del software.

📎 CTRL+K
• Mostrar los Atajos del Teclado.

📎 ESC
• Cerrar la ventana actual.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
        📜 LICENCIA
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

MIT License

Copyright (c) 2026
Cristian M. Veliz Cano

Se concede permiso, de forma gratuita, a cualquier
persona que obtenga una copia de este software y de
los archivos de documentación asociados, para utilizar
el Software sin restricción, incluyendo sin limitación
los derechos de uso, copia, modificación, fusión,
publicación, distribución, sublicencia y/o venta de
copias del Software.

EL SOFTWARE SE PROPORCIONA "TAL CUAL",
SIN GARANTÍA DE NINGÚN TIPO.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
      📦 CARACTERÍSTICAS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📦 Gratuito
💼 Portable
🎭 Open-Source
📚 Didáctico
🆓 Free-Code

🛠️ Diseñado para:
   Estudio, aprendizaje y
   administración básica.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
        🛡️ PROTECCIÓN DE CÓDIGO
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

PY → PyArmor / Ofuscador interno
   → PY protegido

📌 Nota:

"La ofuscación dificulta el análisis,
pero no constituye una protección
criptográfica absoluta."

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
          🔬 PROPÓSITO
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

"Una Suite Compacta para Ingeniería
 Inversa y Protección de Código."

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
""")

        info_text.setStyleSheet("""
            QTextEdit {
                background-color: #1E1E1E;
                color: #F1F1F1;
                border: 1px solid #5A5A5A;
                border-radius: 5px;
                padding: 8px;
                font-size: 10.5pt;
            }
        """)

        layout.addWidget(info_text)

        # --- Botón cerrar ---
        close_button = QPushButton("Cerrar")
        close_button.clicked.connect(self.close)
        close_button.setFixedHeight(32)

        layout.addWidget(close_button)

##====================================================================================
##====================================================================================
def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())

##====================================================================================
##====================================================================================

if __name__ == "__main__":
    main()

##====================================================================================
##====================================================================================