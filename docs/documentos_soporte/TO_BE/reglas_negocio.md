# Diseño Funcional de la Solución — Control Diario Previo al Cierre

## 1. Propuesta funcional de alto nivel

Se propone incorporar un **control diario, previo al cierre de depósitos**, que
identifique automáticamente las cuentas corrientes que cumplen simultáneamente:

- Tienen un embargo judicial vigente.
- Tienen sobregiro activo.
- Recibieron una transacción crédito el día anterior.

Para estos casos, el control **bloquea la aplicación automática del crédito a
intereses y/o capital de sobregiro**, dejando los recursos disponibles hasta que
el área de Embargos ejecute la transacción 006 el mismo día. Una vez cubierto el
embargo, si queda remanente, el sistema retoma la aplicación normal al sobregiro.

Esta solución es funcional (no requiere el desarrollo técnico de 3 años) porque
actúa como una capa de control previa al cierre, sin modificar el motor que
prioriza automáticamente el sobregiro.

## 2. Reglas de negocio

- **Regla 1 — Identificación diaria:** todas las mañanas, antes del cierre de
  depósitos, se ejecuta el producto de datos que identifica cuentas corrientes con
  embargo vigente + sobregiro activo + crédito recibido el día anterior.
- **Regla 2 — Bloqueo temporal:** para las cuentas identificadas, se bloquea la
  aplicación del crédito a interés y/o capital de sobregiro hasta que el área de
  Embargos confirme el débito de la transacción 006.
- **Regla 3 — Prioridad de aplicación:** el 100% del valor recibido (o hasta el
  saldo pendiente del embargo, lo que sea menor) se reserva para cubrir el embargo
  antes que cualquier obligación de sobregiro.
- **Regla 4 — Liberación del remanente:** si el crédito recibido supera el saldo
  pendiente del embargo, el excedente se libera para su aplicación normal al
  sobregiro (interés primero, luego capital).
- **Regla 5 — Levantamiento de la medida:** una vez el embargo queda cubierto en
  su totalidad, la cuenta —incluyendo el cupo de sobregiro— vuelve a funcionar con
  total normalidad.

## 3. Excepciones

- **Crédito insuficiente:** si el valor del crédito recibido es menor al saldo
  pendiente del embargo, se aplica el 100% del crédito al embargo y el sobregiro
  no recibe ningún valor ese día (queda a la espera del próximo crédito).
- **Cuenta sin sobregiro activo ese día:** si el sobregiro fue pagado o cancelado
  entre la identificación del caso y el cierre, el control no aplica y el crédito
  sigue el proceso normal (Escenario 1).
- **Más de un embargo vigente:** si la cuenta tiene más de una orden de embargo,
  se prioriza por orden de antigüedad de la medida (el embargo más antiguo se
  cubre primero), salvo que exista una instrucción legal distinta.