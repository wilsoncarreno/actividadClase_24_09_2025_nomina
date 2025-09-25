import pytest
from modulos.calculadora_impuestos import CalculadoraImpuestos
from modulos.calculadora_bonos import CalculadoraBonos
from modulos.calculadora_deducciones import CalculadoraDeducciones
from drivers.test_driver import TestDriver
from nomina_sistema import NominaSistema

class TestNivelBase:
    """Nivel 1: Prueba módulos atómicos"""

    def setup_method(self):
        self.calc = CalculadoraImpuestos()
        self.driver = TestDriver(self.calc)

    def test_isr_salario_bajo(self):
        # ARRANGE
        salario = 8000
        # ACT
        resultado = self.calc.calcular_isr(salario)
        # ASSERT
        assert resultado == 400  # 5% de 8000

    def test_isr_salario_medio(self):
        resultado = self.calc.calcular_isr(15000)
        assert resultado == 1500  # 10% de 15000

    def test_isr_salario_alto(self):
        resultado = self.calc.calcular_isr(25000)
        assert resultado == 3750  # 15% de 25000

    def test_seguro_social(self):
        resultado = self.calc.calcular_seguro_social(10000)
        assert resultado == 625  # 6.25% de 10000

    def test_driver_prueba_unitaria(self):
        """Prueba el driver de pruebas"""
        resultado = self.driver.ejecutar_prueba_unitaria(
            'calcular_isr', [8000], 400
        )
        assert resultado == "✓ calcular_isr: OK"
        assert len(self.driver.resultados) == 1
        assert self.driver.resultados[0]['exito'] == True


class TestNivelIntermedio:
    """Nivel 2: Prueba módulos de bonos y deducciones"""

    def setup_method(self):
        self.calc_bonos = CalculadoraBonos()
        self.calc_deducciones = CalculadoraDeducciones()

    def test_bonos_empleado_nuevo(self):
        empleado = {
            'salario_base': 10000,
            'antiguedad': 1,
            'desempeno': 'regular'
        }
        resultado = self.calc_bonos.calcular_bonos(empleado)
        assert resultado == 300  # Solo 3% por desempeño regular

    def test_bonos_empleado_senior(self):
        empleado = {
            'salario_base': 10000,
            'antiguedad': 6,
            'desempeno': 'excelente'
        }
        resultado = self.calc_bonos.calcular_bonos(empleado)
        assert resultado == 2500  # 10% antigüedad + 15% desempeño

    def test_deducciones_prestamos(self):
        empleado = {
            'prestamos': [
                {'cuota_mensual': 500},
                {'cuota_mensual': 300}
            ]
        }
        resultado = self.calc_deducciones.calcular_prestamos(empleado)
        assert resultado == 800

    def test_deducciones_ausencias(self):
        resultado = self.calc_deducciones.calcular_ausencias(15000, 3)
        assert resultado == 1500  # 3 días de 500 cada uno


class TestIntegracion:
    """Nivel 3: Prueba sistema integrado"""

    def setup_method(self):
        self.sistema = NominaSistema()

    def test_nomina_completa_empleado_basico(self):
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
        
        resultado = self.sistema.calcular_nomina_neta(empleado)
        
        # Verificar cálculos
        assert resultado['salario_base'] == 10000
        assert resultado['bonos'] == 300  # 3% desempeño regular
        assert resultado['salario_bruto'] == 10300
        assert resultado['isr'] == 500  # 5% de 10000
        assert resultado['seguro_social'] == 625  # 6.25% de 10000
        assert resultado['otras_deducciones'] == 0
        assert resultado['descuentos_totales'] == 1125
        assert resultado['salario_neto'] == 9175

    def test_nomina_empleado_senior(self):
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
        
        resultado = self.sistema.calcular_nomina_neta(empleado)
        
        # Verificar algunos cálculos clave
        assert resultado['salario_base'] == 20000
        assert resultado['bonos'] == 5000  # 10% antigüedad + 15% desempeño
        assert resultado['isr'] == 2000  # 10% de 20000
        assert resultado['seguro_social'] == 1250  # 6.25% de 20000
        
        # Deducciones: 1000 (préstamo) + 666.67 (ausencia) + 600 (otras)
        expected_deducciones = 1000 + (20000/30) + 600
        assert abs(resultado['otras_deducciones'] - expected_deducciones) < 1

    def test_reporte_multiple_empleados(self):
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
        
        reporte = self.sistema.generar_reporte_nomina(empleados)
        
        assert len(reporte) == 2
        assert reporte[0]['nombre'] == 'Juan Pérez'
        assert reporte[1]['nombre'] == 'María García'
        
        # Verificar totales
        totales = self.sistema.calcular_totales_empresa(empleados)
        assert totales['numero_empleados'] == 2
        assert totales['total_salarios_base'] == 25000