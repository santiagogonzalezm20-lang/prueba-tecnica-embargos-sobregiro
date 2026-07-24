# Análisis del Problema — Embargos Judiciales vs. Sobregiro en Cuentas Corrientes

## 1. Problema principal

Cuando una cuenta corriente tiene simultáneamente un **embargo judicial activo** y un
**sobregiro activo (Escenario 2)**, el proceso actual no garantiza que los recursos que
llegan a la cuenta se apliquen primero al embargo, como exige la normativa.

En su lugar, el sistema ejecuta automáticamente, en este orden:
1. Cobro de intereses causados por el sobregiro.
2. Amortización del capital del sobregiro.
3. Solo al día siguiente, el área de Embargos intenta debitar mediante la
   transacción 006 el mismo valor del crédito recibido — pero para ese momento
   una parte (o la totalidad) de esos recursos ya fue consumida por el sobregiro.

Como la transacción 006 no está autorizada para tocar cupo de sobregiro, el débito
queda **rechazado** en el cierre de depósitos, y el valor no llega a aplicarse al
ente legal. La Gerencia de Depósitos debe entonces trasladar contablemente la
cuenta por cobrar (CxC) al área dueña de la transacción, que deberá reintentar la
gestión o asumir la pérdida contra su PYG.

## 2. Riesgos actuales

- **Riesgo regulatorio:** incumplimiento de la normativa de la Superintendencia
  Financiera sobre inembargabilidad y prioridad de las órdenes de embargo judicial.
- **Riesgo legal/reputacional:** el ente legal no recibe el pago dentro de los
  tiempos esperados, lo que puede derivar en sanciones o requerimientos adicionales
  al banco.
- **Riesgo financiero:** cuando el área dueña de la transacción no logra reaplicar
  el valor, la pérdida se traslada directamente al PYG.
- **Riesgo operativo:** el reproceso manual (traslado contable, reintento de
  aplicación) consume tiempo del equipo y no escala si el número de casos aumenta.
- **Riesgo de trazabilidad:** hoy no existe un control automático que identifique
  estos casos *antes* de que ocurra el rechazo; se detectan de forma reactiva.

## 3. Prioridad de aplicación de recursos

Cuando una cuenta corriente embargada recibe una transacción crédito, la prioridad
de aplicación debería ser:

**1º Embargo judicial → 2º Intereses y capital de sobregiro**

**Justificación:**
- La normativa vigilada por la Superintendencia Financiera obliga al banco a
  garantizar la inmovilización de los recursos para atender la orden judicial;
  el sobregiro es un producto comercial ofrecido por el banco, sujeto a la
  disponibilidad del cliente, y no puede tener prelación sobre una obligación
  de origen legal.
- Aplicar primero al sobregiro equivale, en la práctica, a que el banco cobre su
  propia acreencia comercial antes que la orden de un juez — lo cual contradice
  el espíritu de la norma de embargos.
- Esta prioridad además evita el reproceso operativo y contable descrito en el
  punto 2, reduciendo el riesgo financiero y regulatorio de forma estructural.