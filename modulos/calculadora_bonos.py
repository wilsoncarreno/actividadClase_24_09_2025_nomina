class CalculadoraBonos:
    """Módulo base para cálculo de bonos"""

    def calcular_bonos(self, empleado):
        """Calcula bonos basados en información del empleado"""
        salario_base = empleado.get('salario_base', 0)
        antiguedad = empleado.get('antiguedad', 0)
        desempeno = empleado.get('desempeno', 'regular')
        
        bono_total = 0
        
        # Bono por antigüedad
        if antiguedad >= 5:
            bono_total += salario_base * 0.10  # 10% por 5+ años
        elif antiguedad >= 2:
            bono_total += salario_base * 0.05  # 5% por 2-4 años
        
        # Bono por desempeño
        if desempeno == 'excelente':
            bono_total += salario_base * 0.15  # 15%
        elif desempeno == 'bueno':
            bono_total += salario_base * 0.08  # 8%
        elif desempeno == 'regular':
            bono_total += salario_base * 0.03  # 3%
        
        return bono_total

    def calcular_bono_navidad(self, salario_base, meses_trabajados):
        """Calcula bono navideño proporcional"""
        if meses_trabajados >= 12:
            return salario_base  # Un salario completo
        else:
            return (salario_base / 12) * meses_trabajados