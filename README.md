# libreta-salarial
Calculadora de salario neto y aportes patronales según la ley dominicana (SFS, AFP, ISR, INFOTEP) hecha en Python.

## Que calcula
**Descuentos al empleado**
- SFS (3.04%)
- AFP (2.87%)
- ISR retenido mensual, según la escala anual

**Ingresos adicionales**
- Monto de horas extras con el porcentaje de encargo que indiques

**Aportes patronales**
- SFS (7.09%)
- AFP (7.10%)
- Riesgos laborales (1.3%)
- INFOTEP (1%)

**Resultados**
- Salario neto a recibir
- Costo total para el empleador

## Como usarlo

1. Instala [Python 3] (https://www.python.org/downloads/).
2. Descarga 'calcular_salario_py'
3. Ábrelo en una terminal y ejecuta:

'''bash
python calcular_salario_py
'''
4. El programa te pide:
- Salario bruto mensual (RD$)
- Cantidad de horas extras trabajadas
- Porcentajes de recargo de las horas extras

5. Al final muestra resumen con descuentos, salario neto, aportes patronales y costo total.

## Nota
Las tasas y la escala del ISR pueden cambiar cada año. Verifica los valores vigentes en la DGII y la TSS antes de usarlo con fines reales.

## Autor
Jasvil Sanchez ~ [github.com/jasvil17](https://github.com/jasvil17)
