"""
Calcula los indicadores de seguimiento a partir de la lista de casos
clasificados por ClasificadorCasos, y los exporta a un CSV plano
(un indicador por fila) para consumo del dashboard.
"""
import csv


class CalculadorIndicadores:
    """Recibe la lista de casos (Normal/Alerta) y calcula indicadores agregados."""

    def __init__(self, casos: list):
        self.casos = casos

    def calcular(self) -> dict:
        total = len(self.casos)
        alertas = [c for c in self.casos if c.clasificacion == "ALERTA"]
        normales = [c for c in self.casos if c.clasificacion == "NORMAL"]

        total_alerta = len(alertas)
        total_normal = len(normales)
        pct_alerta = round((total_alerta / total * 100), 2) if total > 0 else 0

        valor_total_credito = sum(c.valor_credito for c in self.casos)
        valor_total_aplicado_sobregiro = sum(c.valor_aplicado_sobregiro for c in alertas)

        cuentas_unicas_alerta = len(set(c.num_cta for c in alertas))
        cuentas_unicas_total = len(set(c.num_cta for c in self.casos))

        valor_promedio_alerta = (
            round(valor_total_aplicado_sobregiro / total_alerta, 2)
            if total_alerta > 0 else 0
        )

        return {
            "total_casos": total,
            "total_normal": total_normal,
            "total_alerta": total_alerta,
            "pct_alerta": pct_alerta,
            "cuentas_unicas_total": cuentas_unicas_total,
            "cuentas_unicas_alerta": cuentas_unicas_alerta,
            "valor_total_credito": round(valor_total_credito, 2),
            "valor_total_aplicado_sobregiro": round(valor_total_aplicado_sobregiro, 2),
            "valor_promedio_alerta": valor_promedio_alerta,
        }

    def exportar_csv(self, ruta_salida):
        """Guarda los indicadores en un CSV de dos columnas: indicador, valor."""
        indicadores = self.calcular()
        ruta_salida.parent.mkdir(parents=True, exist_ok=True)
        with open(ruta_salida, mode="w", newline="", encoding="utf-8") as archivo_csv:
            escritor = csv.writer(archivo_csv)
            escritor.writerow(["indicador", "valor"])
            for nombre, valor in indicadores.items():
                escritor.writerow([nombre, valor])
        return indicadores