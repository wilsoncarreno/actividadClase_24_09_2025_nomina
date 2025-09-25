# Sistema de Nómina - Bottom-Up Testing

Este proyecto implementa un sistema de nómina utilizando la metodología de **Bottom-Up Testing**, donde se prueban primero los módulos base y luego se integran progresivamente.

## 📁 Estructura del Proyecto

```
proyecto_nomina/
├── modulos/                 # Módulos base (se prueban primero)
│   ├── __init__.py
│   ├── calculadora_impuestos.py    # Cálculo de ISR y seguro social
│   ├── calculadora_bonos.py        # Cálculo de bonos por desempeño
│   └── calculadora_deducciones.py  # Cálculo de deducciones
├── drivers/                 # Drivers de prueba
│   ├── __init__.py
│   └── test_driver.py      # Driver para ejecutar pruebas unitarias
├── nomina_sistema.py       # Sistema integrado (se prueba último)
├── test_bottom_up.py       # Pruebas progresivas con pytest
├── run_tests.py           # Ejecutor de pruebas sin dependencias
├── demo_sistema.py        # Demostración del sistema
└── README.md              # Este archivo
```

## 🔧 Componentes del Sistema

### Nivel 1: Módulos Base
- **CalculadoraImpuestos**: Calcula ISR y seguro social
- **TestDriver**: Ejecuta y registra pruebas unitarias

### Nivel 2: Módulos Intermedios
- **CalculadoraBonos**: Calcula bonos por antigüedad y desempeño
- **CalculadoraDeducciones**: Calcula préstamos, ausencias y otras deducciones

### Nivel 3: Sistema Integrado
- **NominaSistema**: Integra todos los módulos para cálculo completo de nómina

## 🧪 Metodología Bottom-Up Testing

### Paso 1: Pruebas de Módulos Base
```bash
# Con pytest (si está instalado)
pytest test_bottom_up.py::TestNivelBase -v

# Con nuestro runner personalizado
python run_tests.py
```

### Paso 2: Pruebas de Módulos Intermedios
```bash
# Con pytest
pytest test_bottom_up.py::TestNivelIntermedio -v
```

### Paso 3: Pruebas de Integración
```bash
# Con pytest
pytest test_bottom_up.py::TestIntegracion -v

# Todas las pruebas
pytest test_bottom_up.py -v
```

### Paso 4: Cobertura de Código
```bash
# Con pytest-cov (si está instalado)
pytest --cov=modulos --cov-report=html
```

## 🚀 Ejecución

### Opción 1: Con Python instalado
```bash
# Ejecutar pruebas
python run_tests.py

# Ejecutar demostración
python demo_sistema.py
```

### Opción 2: Con pytest (recomendado)
```bash
# Instalar dependencias
pip install pytest pytest-cov

# Ejecutar pruebas por niveles
pytest test_bottom_up.py::TestNivelBase -v
pytest test_bottom_up.py::TestNivelIntermedio -v
pytest test_bottom_up.py::TestIntegracion -v

# Todas las pruebas con cobertura
pytest --cov=modulos --cov-report=html
```

## 📊 Ejemplo de Salida Esperada

```
================= test session starts =================
test_bottom_up.py::TestNivelBase::test_isr_salario_bajo PASSED
test_bottom_up.py::TestNivelBase::test_isr_salario_medio PASSED
test_bottom_up.py::TestNivelBase::test_seguro_social PASSED

---------- coverage: platform windows, python 3.x.x ----------
Name                          Stmts   Miss  Cover
-------------------------------------------------
modulos/calculadora_impuestos.py   12      0   100%
modulos/calculadora_bonos.py       25      0   100%
modulos/calculadora_deducciones.py 30      0   100%
-------------------------------------------------
TOTAL                              67      0   100%
```

## 💡 Características del Sistema

### Cálculo de Impuestos
- **ISR**: 5% (≤$10,000), 10% ($10,001-$20,000), 15% (>$20,000)
- **Seguro Social**: 6.25% fijo

### Cálculo de Bonos
- **Por Antigüedad**: 5% (2-4 años), 10% (5+ años)
- **Por Desempeño**: 3% (regular), 8% (bueno), 15% (excelente)

### Deducciones
- Préstamos (cuotas mensuales)
- Ausencias no justificadas
- Seguro de vida, fondo de empleados, otros

## 🎯 Ventajas del Bottom-Up Testing

1. **Detección Temprana**: Los errores se detectan en los módulos base
2. **Integración Progresiva**: Cada nivel se construye sobre módulos ya probados
3. **Confiabilidad**: El sistema final tiene alta confiabilidad
4. **Mantenibilidad**: Fácil localización y corrección de errores
5. **Cobertura**: Garantiza que todos los componentes están probados

## 📈 Flujo de Desarrollo

1. **Implementar** módulos base
2. **Probar** módulos base individualmente
3. **Implementar** módulos intermedios
4. **Probar** integración de módulos intermedios
5. **Implementar** sistema completo
6. **Probar** sistema integrado completo
7. **Verificar** cobertura de código

## 🔍 Casos de Prueba

### Empleado Básico
- Salario: $10,000
- Antigüedad: 1 año
- Desempeño: Regular
- **Resultado**: Salario neto $9,175

### Empleado Senior
- Salario: $20,000
- Antigüedad: 5+ años
- Desempeño: Excelente
- **Resultado**: Incluye bonos significativos

## 📝 Notas de Implementación

- Todos los módulos son independientes y reutilizables
- El sistema usa inyección de dependencias
- Las pruebas siguen el patrón AAA (Arrange, Act, Assert)
- Cobertura de código del 100% en módulos críticos