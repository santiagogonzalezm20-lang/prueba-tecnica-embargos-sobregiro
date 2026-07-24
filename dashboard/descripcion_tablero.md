# Descripción del Tablero — Monitoreo Embargos vs. Sobregiro

El mockup propuesto (`mockup_visualizacion.png`) representa un tablero de
seguimiento operativo, pensado para ser consultado cada mañana por el área de
Embargos y la Gerencia de Depósitos, antes del cierre de depósitos del día.

## 1. Indicadores principales del tablero

| Indicador | Por qué está en el tablero |
|---|---|
| **Casos totales procesados** | Da el volumen de trabajo diario/período a gestionar. |
| **Casos en ALERTA (# y %)** | Es el KPI central: cuántos casos requieren intervención antes del cierre. |
| **Valor total mal aplicado al sobregiro** | Traduce el problema a impacto financiero — el número que más le importa a un ejecutivo. |
| **Cuentas únicas afectadas** | Evita sobreestimar el problema contando una misma cuenta varias veces; ayuda a dimensionar la carga operativa real (cuántas cuentas, no cuántas transacciones). |

## 2. Gráficas y vistas propuestas

- **Evolución diaria de casos ALERTA (línea de tiempo):** permite ver si el
  problema está aumentando, disminuyendo o si hay picos puntuales (por ejemplo,
  asociados a fechas de pago de nómina o fin de mes), y sirve para medir si las
  acciones correctivas están funcionando en el tiempo.
- **Top cuentas por valor mal aplicado (barras horizontales):** prioriza la
  gestión — el área de Embargos no debería tratar todos los casos por igual,
  sino atender primero las cuentas con mayor valor comprometido.
- **Distribución Normal vs. Alerta (dona):** da una lectura instantánea de
  qué proporción del total de casos representa un riesgo, sin tener que leer
  la tabla completa.
- **Tabla de casos críticos del día:** el detalle operativo — cuenta, fecha del
  crédito, valor recibido, valor aplicado al sobregiro, saldo pendiente del
  embargo y estado — para que el analista de Embargos pueda actuar directamente
  sobre cada caso (ejecutar la transacción 006 antes del cierre).

Los "rechazos" (transacciones 006 que finalmente no se aplicaron) se
identifican dentro de la misma tabla de casos críticos como aquellos registros
en estado ALERTA sin `fecha_pago_embargo`, ya que estos son los que con mayor
probabilidad terminarán en traslado contable de la CxC si no se gestionan a
tiempo.

## 3. Cómo apoya la gestión de las áreas responsables

- **Área de Embargos:** identifica cada mañana, antes del cierre, exactamente
  qué cuentas requieren la ejecución manual de la transacción 006 con
  prioridad, en vez de descubrir el problema al día siguiente por el rechazo.
- **Gerencia de Depósitos:** monitorea la tendencia del problema en el tiempo
  (línea de evolución diaria) para evaluar si el control funcional propuesto
  (Actividad 2) está reduciendo los casos de alerta, y para dimensionar el
  volumen de traslados contables que se evitan.
- **Dirección / EVC Depósitos:** consulta los indicadores agregados (valor
  total mal aplicado, % de alerta) como evidencia cuantitativa del impacto del
  problema y del avance de la solución funcional frente a los 4 meses de
  implementación propuestos.

## 4. Supuesto de construcción

Este tablero se presenta como **mockup** (imagen de referencia del diseño),
construido con datos representativos del análisis realizado en `tabla_resultado.csv`
e `indicadores.csv`. La cifra de casos totales, alertas y valor mal aplicado
corresponde a los resultados reales del producto de datos (Actividad 3); el top
de cuentas críticas y la evolución diaria se ilustran con datos de ejemplo, ya
que su cálculo exacto dependería de conectar el tablero a una herramienta de
BI (Power BI, Tableau) o a un dashboard en Python (Streamlit/Dash) sobre los
CSV generados — implementación que queda fuera del alcance de tiempo de esta
prueba, pero que se documenta como el paso natural de continuidad.
