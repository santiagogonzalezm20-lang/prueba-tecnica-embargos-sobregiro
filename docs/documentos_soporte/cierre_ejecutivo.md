# Cierre Ejecutivo — Monitoreo de Embargos Judiciales vs. Sobregiro en Cuentas Corrientes

## Situación identificada

Cuando una cuenta corriente tiene simultáneamente un embargo judicial activo y
sobregiro activo, el sistema aplica automáticamente los recursos recibidos al
interés y capital del sobregiro antes de cubrir el embargo. Esto provoca que la
transacción 006 del área de Embargos quede rechazada al día siguiente, generando
traslados contables y, en algunos casos, pérdida contra el PYG. El análisis del
período enero-abril 2026 identificó 4.564 casos de cuentas embargadas con
sobregiro que recibieron créditos, de los cuales 910 (19,9%) presentaron esta
falla, con $130.755.117 aplicados indebidamente al sobregiro antes de cubrir el
embargo.

## Riesgos mitigados

La solución propuesta —un control diario previo al cierre que bloquea la
aplicación al sobregiro hasta cubrir el embargo— mitiga el riesgo regulatorio
frente a la Superintendencia Financiera, el riesgo financiero de pérdidas
contra el PYG, y el riesgo reputacional de incumplir órdenes judiciales.

## Beneficios esperados

El producto de datos automatiza la identificación diaria de casos críticos,
reduciendo la dependencia de la detección manual y reactiva actual. El
monitoreo continuo permite medir la evolución del problema y cuantificar su
impacto financiero de forma sistemática, no solo puntual.

## Impacto operativo, regulatorio y de trazabilidad

Operativamente, el área de Embargos prioriza su gestión diaria con información
oportuna antes del cierre. Regulatoriamente, se garantiza el cumplimiento de la
prioridad legal del embargo sobre el sobregiro. En trazabilidad, cada caso
queda documentado con cuenta, valores, fechas y clasificación, habilitando
auditoría y seguimiento histórico.

## Recomendación final

Se recomienda avanzar con la implementación de esta solución funcional en el
plazo de 4 meses propuesto, mientras se desarrolla en paralelo el ajuste
técnico definitivo (3 años). Esta solución es de bajo costo de implementación,
no requiere cambios en el motor transaccional, y genera trazabilidad inmediata
sobre un problema que hoy solo se detecta después de ocurrido.