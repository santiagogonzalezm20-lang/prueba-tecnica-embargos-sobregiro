"""
Configuración centralizada del proyecto: rutas de archivos y constantes.
Todas las rutas se calculan a partir de la raíz del proyecto, para que el
código funcione sin importar desde qué carpeta se ejecute.
"""
from pathlib import Path

# Raíz del proyecto (dos niveles arriba de este archivo:
# src/embargos_sobregiro/config.py -> raíz del repo)
RAIZ_PROYECTO = Path(__file__).resolve().parents[2]

# --- Entradas ---
RUTA_DB = RAIZ_PROYECTO / "data" / "input" / "sobregiros.db"

# --- Salidas ---
RUTA_TABLA_RESULTADO = RAIZ_PROYECTO / "data" / "output" / "tabla_resultado.csv"
RUTA_INDICADORES = RAIZ_PROYECTO / "data" / "output" / "indicadores.csv"

# --- Documentación generada automáticamente ---
RUTA_METADATA_MD = RAIZ_PROYECTO / "docs" / "documentos_soporte" / "modelo_datos.md"