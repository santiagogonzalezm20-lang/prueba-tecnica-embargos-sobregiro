import sqlite3
from pathlib import Path


class ConectorBD:
    """Se encarga de conectar a la base de datos y explorar su estructura."""

    def __init__(self, ruta_db: str):
        self.ruta_db = ruta_db
        self.conexion = None

    def conectar(self):
        self.conexion = sqlite3.connect(self.ruta_db)
        return self.conexion

    def cerrar(self):
        if self.conexion:
            self.conexion.close()

    def listar_tablas(self) -> list:
        cursor = self.conexion.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        return [fila[0] for fila in cursor.fetchall()]

    def describir_tabla(self, nombre_tabla: str) -> list:
        """Devuelve la metadata de una tabla: nombre y tipo de cada campo."""
        cursor = self.conexion.cursor()
        cursor.execute(f"PRAGMA table_info({nombre_tabla});")
        columnas = cursor.fetchall()
        # Cada fila viene como: (posicion, nombre_columna, tipo, obligatorio, valor_default, es_pk)
        return columnas

    def generar_metadata(self) -> str:
        """Arma un texto en Markdown con la metadata de todas las tablas."""
        salida = "# Metadata de la base de datos sobregiros.db\n\n"
        for tabla in self.listar_tablas():
            salida += f"## Tabla: {tabla}\n\n"
            salida += "| Campo | Tipo de dato | Obligatorio | Llave primaria |\n"
            salida += "|---|---|---|---|\n"
            for col in self.describir_tabla(tabla):
                _, nombre_campo, tipo, obligatorio, _, es_pk = col
                salida += f"| {nombre_campo} | {tipo} | {'Sí' if obligatorio else 'No'} | {'Sí' if es_pk else 'No'} |\n"
            salida += "\n"
        return salida


if __name__ == "__main__":
    from .config import RUTA_DB, RUTA_METADATA_MD

    conector = ConectorBD(str(RUTA_DB))
    conector.conectar()

    print("Tablas encontradas:", conector.listar_tablas())

    metadata_md = conector.generar_metadata()

    RUTA_METADATA_MD.write_text(metadata_md, encoding="utf-8")
    print(f"\nMetadata guardada en: {RUTA_METADATA_MD}")

    conector.cerrar()