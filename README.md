# Prueba Técnico-Funcional — Analista 2, Evolución y Mejora de Procesos (Bancolombia)

## Caso de negocio

Cuando una cuenta corriente tiene simultáneamente un embargo judicial activo y
sobregiro activo, el sistema aplica los recursos recibidos primero al interés
y capital del sobregiro, antes de cubrir el embargo. Esto provoca que la
transacción 006 (débito manual del área de Embargos) quede rechazada en el
cierre. Este repositorio contiene el análisis del problema, el diseño de una
solución funcional implementable en 4 meses, y un producto de datos en Python
que monitorea diariamente estos casos.

## Estructura del repositorio## Requisitos previos

- Python 3.11 o superior instalado.
- Git instalado.

## Instrucciones de ejecución

**1. Clonar el repositorio**

```bash
git clone https://github.com/santiagogonzalezm20-lang/NOMBRE-DEL-REPO.git
cd NOMBRE-DEL-REPO
```

**2. Crear y activar un entorno virtual**

En Windows (PowerShell):
```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```

**3. Instalar las dependencias**

```bash
pip install -r requirements.txt
```

**4. Ejecutar el producto de datos**

```bash
python -m src.embargos_sobregiro.main
```

Esto genera dos archivos en `data/output/`:
- `tabla_resultado.csv`: detalle de cada caso clasificado como NORMAL o ALERTA.
- `indicadores.csv`: indicadores agregados para el tablero de seguimiento.

**5. (Opcional) Regenerar la metadata de la base de datos**

```bash
python -m src.embargos_sobregiro.extraccion
```

Esto regenera `docs/documentos_soporte/modelo_datos.md`.

## Resultados del análisis (corte enero–abril 2026)

- **4.564** casos de cuentas embargadas con sobregiro que recibieron créditos.
- **910** casos (19,9%) clasificados en ALERTA (crédito aplicado al sobregiro
  antes que al embargo).
- **$130.755.117** aplicados indebidamente al sobregiro antes de cubrir el
  embargo, en el período analizado.

## Supuestos y decisiones documentadas

Todos los supuestos, decisiones de diseño y limitaciones se documentan dentro
de cada archivo correspondiente en `docs/documentos_soporte/`, particularmente
en `producto_datos.md` y en `dashboard/descripcion_tablero.md`.