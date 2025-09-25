class CalculadoraDeducciones:
    """Módulo base para cálculo de deducciones"""

    def calcular_prestamos(self, empleado):
        """Calcula deducciones por préstamos"""
        prestamos = empleado.get('prestamos', [])
        total_deducciones = 0
        
        for prestamo in prestamos:
            cuota_mensual = prestamo.get('cuota_mensual', 0)
            total_deducciones += cuota_mensual
            
        return total_deducciones

    def calcular_ausencias(self, salario_base, dias_ausencia):
        """Calcula descuentos por ausencias no justificadas"""
        if dias_ausencia <= 0:
            return 0
        
        salario_diario = salario_base / 30  # Asumiendo 30 días por mes
        return salario_diario * dias_ausencia

    def calcular_otras_deducciones(self, empleado):
        """Calcula otras deducciones misceláneas"""
        otras = empleado.get('otras_deducciones', 0)
        seguro_vida = empleado.get('seguro_vida', 0)
        fondo_empleados = empleado.get('fondo_empleados', 0)
        
        return otras + seguro_vida + fondo_empleados

    def calcular_deducciones_totales(self, empleado):
        """Calcula el total de todas las deducciones"""
        prestamos = self.calcular_prestamos(empleado)
        ausencias = self.calcular_ausencias(
            empleado.get('salario_base', 0),
            empleado.get('dias_ausencia', 0)
        )
        otras = self.calcular_otras_deducciones(empleado)
        
        return prestamos + ausencias + otras