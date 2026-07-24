from dataclasses import dataclass
from datetime import date


@dataclass
class CasoEmbargoSobregiro:
    """Representa un caso de cuenta embargada que recibió un crédito."""
    num_cta: str
    fecha_credito: str
    valor_credito: float
    id_embargo: int
    saldo_pendiente_embargo: float
    clasificacion: str
    valor_aplicado_sobregiro: float
    fecha_aplicacion_sobregiro: str
    fecha_pago_embargo: str


class ClasificadorCasos:
    """Aplica la regla de negocio: Normal vs Alerta, según el orden de aplicación."""

    def __init__(self, conexion):
        self.conexion = conexion

    def obtener_creditos_en_riesgo(self) -> list:
        """Trae cada cuenta corriente embargada con sobregiro que recibió un crédito."""
        query = """
        SELECT
            c.num_cta,
            m.fecha_movimiento AS fecha_credito,
            m.valor_movimiento AS valor_credito,
            e.id_embargo,
            e.saldo_pendiente_embargo
        FROM cuentas c
        JOIN embargos e ON c.num_cta = e.num_cta
        JOIN movimientos m ON c.num_cta = m.num_cta
        WHERE c.cod_aplicacion = 'CTE'
          AND c.estado != 'INACTIVA'
          AND c.cupo_sobregiro > 0
          AND e.estado_embargo = 'ACTIVO'
          AND m.naturaleza = 'CREDITO'
        ORDER BY c.num_cta, m.fecha_movimiento;
        """
        cursor = self.conexion.cursor()
        cursor.execute(query)
        columnas = [d[0] for d in cursor.description]
        return [dict(zip(columnas, fila)) for fila in cursor.fetchall()]

    def buscar_movimiento_posterior(self, num_cta: str, fecha_credito: str, grupo: str):
        """Busca el primer movimiento de un grupo dado, en o después de la fecha del crédito."""
        query = """
        SELECT fecha_movimiento, valor_movimiento
        FROM movimientos
        WHERE num_cta = ?
          AND grupo_movimiento = ?
          AND fecha_movimiento >= ?
        ORDER BY fecha_movimiento
        LIMIT 1;
        """
        cursor = self.conexion.cursor()
        cursor.execute(query, (num_cta, grupo, fecha_credito))
        return cursor.fetchone()

    def clasificar(self) -> list:
        """Recorre cada crédito en riesgo y arma el caso clasificado (Normal / Alerta)."""
        casos = []
        for credito in self.obtener_creditos_en_riesgo():
            aplicacion_sobregiro = self.buscar_movimiento_posterior(
                credito["num_cta"], credito["fecha_credito"], "APLICACION_SOBREGIRO"
            )
            pago_embargo = self.buscar_movimiento_posterior(
                credito["num_cta"], credito["fecha_credito"], "PAGO_EMBARGO"
            )

            fecha_aplicacion = aplicacion_sobregiro[0] if aplicacion_sobregiro else None
            valor_aplicacion = aplicacion_sobregiro[1] if aplicacion_sobregiro else 0
            fecha_pago = pago_embargo[0] if pago_embargo else None

            if fecha_aplicacion and (not fecha_pago or fecha_aplicacion < fecha_pago):
                clasificacion = "ALERTA"
            else:
                clasificacion = "NORMAL"

            casos.append(CasoEmbargoSobregiro(
                num_cta=credito["num_cta"],
                fecha_credito=credito["fecha_credito"],
                valor_credito=credito["valor_credito"],
                id_embargo=credito["id_embargo"],
                saldo_pendiente_embargo=credito["saldo_pendiente_embargo"],
                clasificacion=clasificacion,
                valor_aplicado_sobregiro=valor_aplicacion,
                fecha_aplicacion_sobregiro=fecha_aplicacion,
                fecha_pago_embargo=fecha_pago,
            ))
        return casos