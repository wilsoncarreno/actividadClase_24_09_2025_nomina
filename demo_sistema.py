#!/usr/bin/env python3
"""
Demostración del sistema de nómina - Bottom-Up Testing
"""

from modulos.calculadora_impuestos import CalculadoraImpuestos
from modulos.calculadora_bonos import CalculadoraBonos
from modulos.calculadora_deducciones import CalculadoraDeducciones
from nomina_sistema import NominaSistema

def demo_modulos_base():
    """Demostración de módulos base"""
    print("="*60)
    print("DEMOSTRACIÓN: MÓDULOS BASE (NIVEL 1)")
    print("="*60)
    
    calc = CalculadoraImpuestos()
    
    # Pruebas de ISR
    salarios = [8000, 15000, 25000]
    print("\n📊 Cálculo de ISR por diferentes salarios:")
    for salario in salarios:
        isr = calc.calcular_isr(salario)
        porcentaje = (isr / salario) * 100
        print(f"  Salario: ${salario:,} → ISR: ${isr:,.2f} ({porcentaje:.1f}%)")
    
    # Pruebas de Seguro Social
    print("\n🏥 Cálculo de Seguro Social (6.25%):")
    for salario in salarios:
        seguro = calc.calcular_seguro_social(salario)
        print(f"  Salario: ${salario:,} → Seguro: ${seguro:,.2f}")

def demo_modulos_intermedios():
    """Demostración de módulos intermedios"""
    print("\n" + "="*60)
    print("DEMOSTRACIÓN: MÓDULOS INTERMEDIOS (NIVEL 2)")
    print("="*60)
    
    calc_bonos = CalculadoraBonos()
    calc_deducciones = CalculadoraDeducciones()
    
    # Ejemplos de empleados
    empleados_ejemplo = [
        {
            'nombre': 'Juan Nuevo',
            'salario_base': 10000,
            'antiguedad': 1,
            'desempeno': 'regular'
        },
        {
            'nombre': 'María Senior',
            'salario_base': 15000,
            'antiguedad': 6,
            'desempeno': 'excelente'
        },
        {
            'nombre': 'Carlos Intermedio',
            'salario_base': 12000,
            'antiguedad': 3,
            'desempeno': 'bueno'
        }
    ]
    
    print("\n💰 Cálculo de Bonos:")
    for emp in empleados_ejemplo:
        bonos = calc_bonos.calcular_bonos(emp)
        porcentaje = (bonos / emp['salario_base']) * 100
        print(f"  {emp['nombre']}:")
        print(f"    Salario: ${emp['salario_base']:,}")
        print(f"    Antigüedad: {emp['antiguedad']} años")
        print(f"    Desempeño: {emp['desempeno']}")
        print(f"    Bonos: ${bonos:,.2f} ({porcentaje:.1f}%)")
        print()
    
    # Ejemplo de deducciones
    print("📉 Ejemplo de Deducciones:")
    empleado_con_deducciones = {
        'salario_base': 15000,
        'prestamos': [
            {'cuota_mensual': 800},
            {'cuota_mensual': 500}
        ],
        'dias_ausencia': 2,
        'otras_deducciones': 200,
        'seguro_vida': 150,
        'fondo_empleados': 300
    }
    
    prestamos = calc_deducciones.calcular_prestamos(empleado_con_deducciones)
    ausencias = calc_deducciones.calcular_ausencias(15000, 2)
    otras = calc_deducciones.calcular_otras_deducciones(empleado_con_deducciones)
    total_deducciones = calc_deducciones.calcular_deducciones_totales(empleado_con_deducciones)
    
    print(f"  Préstamos: ${prestamos:,.2f}")
    print(f"  Ausencias (2 días): ${ausencias:,.2f}")
    print(f"  Otras deducciones: ${otras:,.2f}")
    print(f"  Total deducciones: ${total_deducciones:,.2f}")

def demo_sistema_integrado():
    """Demostración del sistema integrado"""
    print("\n" + "="*60)
    print("DEMOSTRACIÓN: SISTEMA INTEGRADO (NIVEL 3)")
    print("="*60)
    
    sistema = NominaSistema()
    
    # Empleados de ejemplo
    empleados = [
        {
            'id': 'E001',
            'nombre': 'Ana García',
            'salario_base': 12000,
            'antiguedad': 2,
            'desempeno': 'bueno',
            'prestamos': [{'cuota_mensual': 600}],
            'dias_ausencia': 0,
            'otras_deducciones': 100,
            'seguro_vida': 80,
            'fondo_empleados': 200
        },
        {
            'id': 'E002',
            'nombre': 'Luis Rodríguez',
            'salario_base': 18000,
            'antiguedad': 7,
            'desempeno': 'excelente',
            'prestamos': [],
            'dias_ausencia': 1,
            'otras_deducciones': 0,
            'seguro_vida': 120,
            'fondo_empleados': 400
        },
        {
            'id': 'E003',
            'nombre': 'Carmen López',
            'salario_base': 9000,
            'antiguedad': 1,
            'desempeno': 'regular',
            'prestamos': [{'cuota_mensual': 300}],
            'dias_ausencia': 0,
            'otras_deducciones': 50,
            'seguro_vida': 60,
            'fondo_empleados': 150
        }
    ]
    
    print("\n👥 REPORTE DE NÓMINA INDIVIDUAL:")
    print("-" * 80)
    
    for empleado in empleados:
        resultado = sistema.calcular_nomina_neta(empleado)
        
        print(f"\n🧑‍💼 {empleado['nombre']} (ID: {empleado['id']})")
        print(f"  Salario Base:        ${resultado['salario_base']:>8,}")
        print(f"  Bonos:              +${resultado['bonos']:>8,.2f}")
        print(f"  Salario Bruto:       ${resultado['salario_bruto']:>8,}")
        print(f"  ISR:                -${resultado['isr']:>8,.2f}")
        print(f"  Seguro Social:      -${resultado['seguro_social']:>8,.2f}")
        print(f"  Otras Deducciones:  -${resultado['otras_deducciones']:>8,.2f}")
        print(f"  Total Descuentos:   -${resultado['descuentos_totales']:>8,.2f}")
        print(f"  {'='*40}")
        print(f"  SALARIO NETO:        ${resultado['salario_neto']:>8,.2f}")
    
    # Totales de la empresa
    totales = sistema.calcular_totales_empresa(empleados)
    
    print(f"\n🏢 TOTALES DE LA EMPRESA:")
    print("-" * 50)
    print(f"  Número de empleados:     {totales['numero_empleados']}")
    print(f"  Total salarios base:    ${totales['total_salarios_base']:>10,}")
    print(f"  Total bonos:           +${totales['total_bonos']:>10,.2f}")
    print(f"  Total impuestos:       -${totales['total_impuestos']:>10,.2f}")
    print(f"  Total neto a pagar:     ${totales['total_neto']:>10,.2f}")

def main():
    """Ejecuta la demostración completa"""
    print("🚀 DEMOSTRACIÓN DEL SISTEMA DE NÓMINA")
    print("📋 Implementación Bottom-Up Testing")
    print("="*60)
    
    # Nivel 1: Módulos base
    demo_modulos_base()
    
    # Nivel 2: Módulos intermedios  
    demo_modulos_intermedios()
    
    # Nivel 3: Sistema integrado
    demo_sistema_integrado()
    
    print("\n" + "="*60)
    print("✅ DEMOSTRACIÓN COMPLETADA")
    print("🎯 Sistema probado exitosamente nivel por nivel")
    print("📈 Enfoque Bottom-Up: Base → Intermedio → Integración")
    print("="*60)

if __name__ == "__main__":
    main()