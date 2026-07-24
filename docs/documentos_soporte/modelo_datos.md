# Metadata de la base de datos sobregiros.db

## Tabla: cuentas

| Campo | Tipo de dato | Obligatorio | Llave primaria |
|---|---|---|---|
| num_cta | TEXT | Sí | Sí |
| cod_aplicacion | TEXT | Sí | No |
| sld_actual | NUMERIC | Sí | No |
| cupo_sobregiro | NUMERIC | Sí | No |
| dias_sobregiro | INTEGER | Sí | No |
| estado | TEXT | Sí | No |
| descri_estado_cta | TEXT | Sí | No |
| fecha_cierre | TEXT | Sí | Sí |

## Tabla: embargos

| Campo | Tipo de dato | Obligatorio | Llave primaria |
|---|---|---|---|
| id_embargo | INTEGER | No | Sí |
| num_cta | TEXT | Sí | No |
| fecha_embargo | TEXT | Sí | No |
| ente_legal | TEXT | Sí | No |
| valor_embargo | NUMERIC | Sí | No |
| saldo_pendiente_embargo | NUMERIC | Sí | No |
| estado_embargo | TEXT | Sí | No |
| fecha_levantamiento | TEXT | No | No |

## Tabla: movimientos

| Campo | Tipo de dato | Obligatorio | Llave primaria |
|---|---|---|---|
| id_movimiento | INTEGER | No | Sí |
| num_cta | TEXT | Sí | No |
| fecha_movimiento | TEXT | Sí | No |
| cod_trn | TEXT | Sí | No |
| naturaleza | TEXT | Sí | No |
| valor_movimiento | NUMERIC | Sí | No |
| grupo_movimiento | TEXT | Sí | No |
| tipo_aplicacion | TEXT | No | No |
| estado_movimiento | TEXT | Sí | No |
| descripcion | TEXT | Sí | No |

