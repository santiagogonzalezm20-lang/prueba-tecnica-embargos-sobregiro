# Producto de Datos — Monitoreo Diario de Casos Embargo vs. Sobregiro

## 1. Fuentes de datos necesarias

El producto de datos consume la base de datos `sobregiros.db` (SQLite), compuesta
por tres tablas relacionadas mediante `num_cta`:

- **cuentas:** información de la cuenta corriente (código de aplicación, estado,
  cupo de sobregiro disponible).
- **embargos:** órdenes de embargo judicial vigentes o históricas por cuenta,
  incluyendo estado y saldo pendiente.
- **movimientos:** histórico transaccional de cada cuenta (créditos, aplicaciones
  a sobregiro, pagos de embargo), identificado mediante `grupo_movimiento` y
  `naturaleza`.

En producción, esta misma fuente correspondería al extracto diario de depósitos
que alimenta el cierre, disponible antes del proceso de cierre nocturno.

## 2. Campos principales de la tabla resultado (`tabla_resultado.csv`)

| Campo | Descripción |
|---|---|
| `num_cta` | Número de cuenta corriente afectada |
| `fecha_credito` | Fecha en que se recibió la transacción crédito |
| `valor_credito` | Valor del crédito recibido |
| `id_embargo` | Identificador del embargo judicial vigente en la cuenta |
| `saldo_pendiente_embargo` | Saldo pendiente por cubrir del embargo |
| `clasificacion` | **NORMAL** (el crédito se aplicó primero al embargo) o **ALERTA** (se aplicó primero a interés/capital de sobregiro) |
| `valor_aplicado_sobregiro` | Valor que fue aplicado indebidamente al sobregiro antes de cubrir el embargo (0 si el caso es NORMAL) |
| `fecha_aplicacion_sobregiro` | Fecha en que se aplicó el crédito al sobregiro, si aplica |
| `fecha_pago_embargo` | Fecha en que se realizó el pago al embargo (trx 006), si aplica |

## 3. Indicadores propuestos (`indicadores.csv`)

| Indicador | Qué mide |
|---|---|
| `total_casos` | Total de créditos recibidos en cuentas embargadas con sobregiro |
| `total_normal` / `total_alerta` | Conteo de casos por clasificación |
| `pct_alerta` | Porcentaje de casos en alerta sobre el total — mide la severidad del problema |
| `cuentas_unicas_total` / `cuentas_unicas_alerta` | Número de cuentas distintas afectadas (una cuenta puede tener varios créditos) |
| `valor_total_credito` | Suma de los recursos recibidos en los casos analizados |
| `valor_total_aplicado_sobregiro` | Suma del valor aplicado indebidamente al sobregiro — cuantifica el impacto financiero del problema |
| `valor_promedio_alerta` | Valor promedio mal aplicado por caso de alerta |

*(Con el corte de datos analizado, enero–abril 2026, el sistema identificó 4.564
casos, de los cuales 910 (19,94%) quedaron en ALERTA, representando
$130.755.117,22 aplicados indebidamente al sobregiro antes de cubrir el embargo.)*

## 4. Proceso de automatización propuesto

1. **Ejecución diaria, previa al cierre de depósitos:** el producto de datos
   (`python -m src.embargos_sobregiro.main`) se ejecuta como job programado cada
   madrugada, antes del corte del cierre.
2. **Extracción:** `ConectorBD` se conecta a la base de datos del día y expone
   las tablas `cuentas`, `embargos` y `movimientos`.
3. **Clasificación:** `ClasificadorCasos` identifica las cuentas corrientes con
   embargo vigente + sobregiro activo + crédito recibido, y determina si el
   crédito se aplicó primero al sobregiro (ALERTA) o al embargo (NORMAL).
4. **Generación de resultados:** se exportan dos archivos a `data/output/`:
   `tabla_resultado.csv` (detalle por caso) e `indicadores.csv` (indicadores
   agregados para el tablero de seguimiento).
5. **Consumo:** el área de Embargos y la Gerencia de Depósitos consultan estos
   resultados a través del dashboard (Actividad 4) para priorizar la gestión de
   los casos en ALERTA antes del cierre del día.

En una siguiente iteración, este mismo resultado podría alimentar automáticamente
el control diario previo al cierre propuesto en el diseño funcional (Actividad 2),
bloqueando la aplicación al sobregiro en los casos identificados como riesgo.