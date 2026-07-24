import sqlite3
from pathlib import Path

ruta = Path(__file__).resolve().parents[2] / "data" / "input" / "sobregiros.db"
conexion = sqlite3.connect(str(ruta))

query = """
SELECT
    c.num_cta,
    c.estado AS estado_cuenta,
    c.cupo_sobregiro,
    e.id_embargo,
    e.estado_embargo,
    e.saldo_pendiente_embargo,
    m.id_movimiento,
    m.fecha_movimiento,
    m.valor_movimiento,
    m.grupo_movimiento,
    m.estado_movimiento
FROM cuentas c
JOIN embargos e ON c.num_cta = e.num_cta
JOIN movimientos m ON c.num_cta = m.num_cta
WHERE c.cod_aplicacion = 'CTE'
  AND c.estado != 'INACTIVA'
  AND c.cupo_sobregiro > 0
  AND e.estado_embargo = 'ACTIVO'
  AND m.naturaleza = 'CREDITO'
ORDER BY c.num_cta, m.fecha_movimiento
LIMIT 20;
"""

cursor = conexion.cursor()
cursor.execute(query)
resultados = cursor.fetchall()

print(f"Filas encontradas: {len(resultados)}\n")
for fila in resultados:
    print(fila)

conexion.close()