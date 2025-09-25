#!/usr/bin/env python3
"""
Simple test runner for bottom-up testing without pytest dependency
"""

import sys
import traceback
from modulos.calculadora_impuestos import CalculadoraImpuestos
from modulos.calculadora_bonos import CalculadoraBonos
from modulos.calculadora_deducciones import CalculadoraDeducciones
from drivers.test_driver import TestDriver
from nomina_sistema import NominaSistema

class SimpleTestRunner:
    def __init__(self):
        self.tests_passed = 0
        self.tests_failed = 0
        self.failures = []

    def run_test(self, test_name, test_func):
        """Ejecuta una prueba individual"""
        try:
            test_func()
            print(f"✓ {test_name}: PASSED")
            self.tests_passed += 1
        except Exception as e:
            print(f"✗ {test_name}: FAILED - {str(e)}")
            self.tests_failed += 1
            self.failures.append((test_name, str(e), traceback.format_exc()))

    def print_summary(self):
        """Imprime resumen de resultados"""
        total = self.tests_passed + self.tests_failed
        print(f"\n{'='*50}")
        print(f"RESUMEN DE PRUEBAS")
        print(f"{'='*50}")
        print(f"Total de pruebas: {total}")
        print(f"Pasaron: {self.tests_passed}")
        print(f"Fallaron: {self.tests_failed}")
        
        if self.failures:
            print(f"\nFALLOS DETALLADOS:")
            for name, error, trace in self.failures:
                print(f"\n{name}:")
                print(f"  Error: {error}")

def test_nivel_base():
    """Nivel 1: Prueba módulos atómicos"""
    print("\n" + "="*50)
    print("NIVEL 1: PRUEBAS DE MÓDULOS BASE")
    print("="*50)
    
    runner = SimpleTestRunner()
    calc = CalculadoraImpuestos()
    driver = TestDriver(calc)

    # Test ISR salario bajo
    def test_isr_salario_bajo():
        resultado = calc.calcular_isr(8000)
        assert resultado == 400, f"Esperado 400, obtenido {resultado}"
    
    # Test ISR salario medio
    def test_isr_salario_medio():
        resultado = calc.calcular_isr(15000)
        assert resultado == 1500, f"Esperado 1500, obtenido {resultado}"
    
    # Test ISR salario alto
    def test_isr_salario_alto():
        resultado = calc.calcular_isr(25000)
        assert resultado == 3750, f"Esperado 3750, obtenido {resultado}"
    
    # Test seguro social
    def test_seguro_social():
        resultado = calc.calcular_seguro_social(10000)
        assert resultado == 625, f"Esperado 625, obtenido {resultado}"
    
    # Test driver
    def test_driver_prueba_unitaria():
        resultado = driver.ejecutar_prueba_unitaria('calcular_isr', [8000], 400)
        assert resultado == "✓ calcular_isr: OK"
        assert len(driver.resultados) == 1
        assert driver.resultados[0]['exito'] == True

    # Ejecutar pruebas
    runner.run_test("ISR Salario Bajo", test_isr_salario_bajo)
    runner.run_test("ISR Salario Medio", test_isr_salario_medio)
    runner.run_test("ISR Salario Alto", test_isr_salario_alto)
    runner.run_test("Seguro Social", test_seguro_social)
    runner.run_test("Driver Prueba Unitaria", test_driver_prueba_unitaria)
    
    runner.print_summary()
    return runner.tests_failed == 0

def test_nivel_intermedio():
    """Nivel 2: Prueba módulos de bonos y deducciones"""
    print("\n" + "="*50)
    print("NIVEL 2: PRUEBAS DE MÓDULOS INTERMEDIOS")
    print("="*50)
    
    runner = SimpleTestRunner()
    calc_bonos = CalculadoraBonos()
    calc_deducciones = CalculadoraDeducciones()

    def test_bonos_empleado_nuevo():
        empleado = {
            'salario_base': 10000,
            'antiguedad': 1,
            'desempeno': 'regular'
        }
        resultado = calc_bonos.calcular_bonos(empleado)
        assert resultado == 300, f"Esperado 300, obtenido {resultado}"

    def test_bonos_empleado_senior():
        empleado = {
            'salario_base': 10000,
            'antiguedad': 6,
            'desempeno': 'excelente'
        }
        resultado = calc_bonos.calcular_bonos(empleado)
        assert resultado == 2500, f"Esperado 2500, obtenido {resultado}"

    def test_deducciones_prestamos():
        empleado = {
            'prestamos': [
                {'cuota_mensual': 500},
                {'cuota_mensual': 300}
            ]
        }
        resultado = calc_deducciones.calcular_prestamos(empleado)
        assert resultado == 800, f"Esperado 800, obtenido {resultado}"

    def test_deducciones_ausencias():
        resultado = calc_deducciones.calcular_ausencias(15000, 3)
        assert resultado == 1500, f"Esperado 1500, obtenido {resultado}"

    # Ejecutar pruebas
    runner.run_test("Bonos Empleado Nuevo", test_bonos_empleado_nuevo)
    runner.run_test("Bonos Empleado Senior", test_bonos_empleado_senior)
    runner.run_test("Deducciones Préstamos", test_deducciones_prestamos)
    runner.run_test("Deducciones Ausencias", test_deducciones_ausencias)
    
    runner.print_summary()
    return runner.tests_failed == 0

def test_integracion():
    """Nivel 3: Prueba sistema integrado"""
    print("\n" + "="*50)
    print("NIVEL 3: PRUEBAS DE INTEGRACIÓN")
    print("="*50)
    
    runner = SimpleTestRunner()
    sistema = NominaSistema()

    def test_nomina_completa_empleado_basico():
        empleado = {
            'salario_base': 10000,
            'antiguedad': 1,
            'desempeno': 'regular',
            'prestamos': [],
            'dias_ausencia': 0,
            'otras_deducciones': 0,
            'seguro_vida': 0,
            'fondo_empleados': 0
        }
        
        resultado = sistema.calcular_nomina_neta(empleado)
        
        assert resultado['salario_base'] == 10000
        assert resultado['bonos'] == 300
        assert resultado['salario_bruto'] == 10300
        assert resultado['isr'] == 500
        assert resultado['seguro_social'] == 625
        assert resultado['otras_deducciones'] == 0
        assert resultado['descuentos_totales'] == 1125
        assert resultado['salario_neto'] == 9175

    def test_nomina_empleado_senior():
        empleado = {
            'salario_base': 20000,
            'antiguedad': 5,
            'desempeno': 'excelente',
            'prestamos': [{'cuota_mensual': 1000}],
            'dias_ausencia': 1,
            'otras_deducciones': 200,
            'seguro_vida': 100,
            'fondo_empleados': 300
        }
        
        resultado = sistema.calcular_nomina_neta(empleado)
        
        assert resultado['salario_base'] == 20000
        assert resultado['bonos'] == 5000
        assert resultado['isr'] == 2000
        assert resultado['seguro_social'] == 1250

    def test_reporte_multiple_empleados():
        empleados = [
            {
                'id': 'E001',
                'nombre': 'Juan Pérez',
                'salario_base': 10000,
                'antiguedad': 2,
                'desempeno': 'bueno',
                'prestamos': [],
                'dias_ausencia': 0,
                'otras_deducciones': 0,
                'seguro_vida': 0,
                'fondo_empleados': 0
            },
            {
                'id': 'E002',
                'nombre': 'María García',
                'salario_base': 15000,
                'antiguedad': 3,
                'desempeno': 'excelente',
                'prestamos': [],
                'dias_ausencia': 0,
                'otras_deducciones': 0,
                'seguro_vida': 0,
                'fondo_empleados': 0
            }
        ]
        
        reporte = sistema.generar_reporte_nomina(empleados)
        
        assert len(reporte) == 2
        assert reporte[0]['nombre'] == 'Juan Pérez'
        assert reporte[1]['nombre'] == 'María García'
        
        totales = sistema.calcular_totales_empresa(empleados)
        assert totales['numero_empleados'] == 2
        assert totales['total_salarios_base'] == 25000

    # Ejecutar pruebas
    runner.run_test("Nómina Empleado Básico", test_nomina_completa_empleado_basico)
    runner.run_test("Nómina Empleado Senior", test_nomina_empleado_senior)
    runner.run_test("Reporte Múltiples Empleados", test_reporte_multiple_empleados)
    
    runner.print_summary()
    return runner.tests_failed == 0

def main():
    """Ejecuta todas las pruebas en orden bottom-up"""
    print("INICIANDO PRUEBAS BOTTOM-UP DEL SISTEMA DE NÓMINA")
    print("="*60)
    
    all_passed = True
    
    # Nivel 1: Módulos base
    if not test_nivel_base():
        print("\n❌ FALLO EN NIVEL BASE - Deteniendo pruebas")
        all_passed = False
        return
    
    # Nivel 2: Módulos intermedios
    if not test_nivel_intermedio():
        print("\n❌ FALLO EN NIVEL INTERMEDIO - Deteniendo pruebas")
        all_passed = False
        return
    
    # Nivel 3: Integración
    if not test_integracion():
        print("\n❌ FALLO EN INTEGRACIÓN")
        all_passed = False
        return
    
    if all_passed:
        print("\n" + "="*60)
        print("🎉 TODAS LAS PRUEBAS PASARON EXITOSAMENTE")
        print("✅ Sistema de nómina implementado correctamente")
        print("="*60)

if __name__ == "__main__":
    main()