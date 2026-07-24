import csv

from .extraccion import ConectorBD
from .reglas import ClasificadorCasos
from .indicadores import CalculadorIndicadores
from .config import RUTA_DB, RUTA_TABLA_RESULTADO, RUTA_INDICADORES


def main():
    RUTA_TABLA_RESULTADO.parent.mkdir(parents=True, exist_ok=True)

    conector = ConectorBD(str(RUTA_DB))
    conexion = conector.conectar()

    clasificador = ClasificadorCasos(conexion)
    casos = clasificador.clasificar()

    conector.cerrar()

    if not casos:
        print("No se encontraron casos que cumplan los criterios.")
        return

    # --- Tabla resultado (detalle por caso) ---
    campos = list(casos[0].__dict__.keys())
    with open(RUTA_TABLA_RESULTADO, mode="w", newline="", encoding="utf-8") as archivo_csv:
        escritor = csv.DictWriter(archivo_csv, fieldnames=campos)
        escritor.writeheader()
        for caso in casos:
            escritor.writerow(caso.__dict__)

    # --- Indicadores agregados ---
    calculador = CalculadorIndicadores(casos)
    indicadores = calculador.exportar_csv(RUTA_INDICADORES)

    print(f"Total de casos procesados: {indicadores['total_casos']}")
    print(f"Casos NORMALES: {indicadores['total_normal']}")
    print(f"Casos en ALERTA: {indicadores['total_alerta']} ({indicadores['pct_alerta']}%)")
    print(f"Valor total mal aplicado al sobregiro: {indicadores['valor_total_aplicado_sobregiro']}")
    print(f"\nResultado guardado en: {RUTA_TABLA_RESULTADO}")
    print(f"Indicadores guardados en: {RUTA_INDICADORES}")


if __name__ == "__main__":
    main()