from modulos.calculadora_impuestos import CalculadoraImpuestos
from modulos.calculadora_bonos import CalculadoraBonos
from modulos.calculadora_deducciones import CalculadoraDeducciones

class NominaSistema:
    """Sistema integrado usando módulos ya probados"""

    def __init__(self):
        # Integrar módulos base (ya probados)
        self.calc_impuestos = CalculadoraImpuestos()
        self.calc_bonos = CalculadoraBonos()
        self.calc_deducciones = CalculadoraDeducciones()

    def calcular_nomina_neta(self, empleado):
        """Calcula la nómina neta de un empleado"""
        salario = empleado['salario_base']

        # Usar módulos ya validados
        isr = self.calc_impuestos.calcular_isr(salario)
        seguro = self.calc_impuestos.calcular_seguro_social(salario)
        bonos = self.calc_bonos.calcular_bonos(empleado)
        deducciones = self.calc_deducciones.calcular_deducciones_totales(empleado)

        # Cálculo final
        salario_bruto = salario + bonos
        descuentos_totales = isr + seguro + deducciones
        salario_neto = salario_bruto - descuentos_totales

        return {
            'salario_base': salario,
            'bonos': bonos,
            'salario_bruto': salario_bruto,
            'isr': isr,
            'seguro_social': seguro,
            'otras_deducciones': deducciones,
            'descuentos_totales': descuentos_totales,
            'salario_neto': salario_neto
        }

    def generar_reporte_nomina(self, empleados):
        """Genera reporte de nómina para múltiples empleados"""
        reporte = []
        
        for empleado in empleados:
            calculo = self.calcular_nomina_neta(empleado)
            calculo['nombre'] = empleado.get('nombre', 'Sin nombre')
            calculo['id'] = empleado.get('id', 'Sin ID')
            reporte.append(calculo)
        
        return reporte

    def calcular_totales_empresa(self, empleados):
        """Calcula totales para la empresa"""
        total_salarios_base = 0
        total_bonos = 0
        total_impuestos = 0
        total_neto = 0
        
        for empleado in empleados:
            calculo = self.calcular_nomina_neta(empleado)
            total_salarios_base += calculo['salario_base']
            total_bonos += calculo['bonos']
            total_impuestos += calculo['descuentos_totales']
            total_neto += calculo['salario_neto']
        
        return {
            'total_salarios_base': total_salarios_base,
            'total_bonos': total_bonos,
            'total_impuestos': total_impuestos,
            'total_neto': total_neto,
            'numero_empleados': len(empleados)
        }