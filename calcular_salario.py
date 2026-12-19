"""Libreta salarial y deducciones ley de Republica Dominicana."""
def calcular_salario():
    """Calcula el salario neto y aportes patronales segun las normas vigentes"""
    print("===Calculo de salario y costos de empleados (RD):===\n")

    salario_bruto = float(input("Ingrese el salario bruto mensual (RD$): "))
    horas_extras = float(input("Ingrese la cantidad de horas extras trabajadas: "))
    porcentaje_horas_extras = float(input("Ingrese cantidad de porcentaje: "))

    horas_extras = 1 + (porcentaje_horas_extras / 100)
    horas_laborales_mensuales = 8 * 23.83
    valor_por_horas = salario_bruto / horas_laborales_mensuales
    monto_horas_extras = valor_por_horas * porcentaje_horas_extras * horas_extras

    sfs_empleado = salario_bruto * 0.0304
    afp_empleado = salario_bruto * 0.0287

    salario_neto_base = salario_bruto - sfs_empleado - afp_empleado
    salario_anual = salario_neto_base * 12

    if salario_anual <= 416220:
        isr_mensual = 0.0
    elif salario_anual <= 624329:
        isr_mensual = ((salario_anual - 416220) * 0.15) / 12
    elif salario_anual <= 867123:
        isr_mensual = (((salario_anual - 624329) * 0.20) + 31232) / 12
    else:
        isr_mensual = (((salario_anual - 867123) * 0.25) + 79776) / 12

    salario_neto_final = salario_neto_base + monto_horas_extras - isr_mensual

    sfs_empleador = salario_bruto * 0.0709
    afp_empleador = salario_bruto * 0.0710
    riesgos_laborales = salario_bruto * 0.013
    infotep = salario_bruto * 0.01

    aportes_patronales = sfs_empleador + afp_empleador + riesgos_laborales + infotep
    costo_total_empleador = salario_bruto + aportes_patronales + monto_horas_extras

    print("\n-----------------------------------------------------------------")
    print("                     RESULTADOS DEL CALCULO                        ")
    print("\n-----------------------------------------------------------------")
    print(f"Salario Bruto                             RD$ {salario_bruto:,.2f}")
    print(f"Monto Horas Extras                        RD$ {monto_horas_extras:,.2f}")
    print("\n--- Descuentos del Empleado ---")
    print(f"sfs Empleado (3.04%):                     RD$ {sfs_empleado:,.2f}")
    print(f"afp Empleado (2.87%):                     RD$ {afp_empleado:,.2f}")
    print(f"isr Retenido Mensual:                     RD$ {isr_mensual:,.2f}")
    print("--------------------------------------------------------------------")
    print(f"SALARIO NETO A RECIBIR                    RD$ {salario_neto_final:,.2f}")
    print("--------------------------------------------------------------------")
    print("\n--- Aportes Patronales ---")
    print(f"sfs Empleador (7.09%):                    RD$ {sfs_empleador:,.2f}")
    print(f"afp Empleador (7.10%):                    RD$ {afp_empleador:,.2f}")
    print(f"Riesgos Laborales (1.3%)                  RD$ {riesgos_laborales:,.2f}")
    print(f"INFOTEP (1%)                              RD$ {infotep:,.2f}")
    print("---------------------------------------------------------------------")
    print(f"COSTO TOTAL EMPLEADOR                     RD$ {costo_total_empleador:,.2f}")
    print("---------------------------------------------------------------------")

if __name__ == "__main__":
    calcular_salario()
