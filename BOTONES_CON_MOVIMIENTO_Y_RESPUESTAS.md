# Botones con movimiento y respuestas asociadas

Esta versión agrega una capa de ejecución interactiva para Energy AI Copilot.

## Qué hace cada botón

Cada botón ejecuta:

1. Animación visual de ejecución.
2. Barra de progreso.
3. Sparkline con movimiento simulado.
4. Consulta de datos simulados.
5. Respuesta a todas las preguntas asociadas al módulo.
6. Acción recomendada.
7. Valor de negocio.
8. Fuente simulada SAP/CSV.

## Botones incluidos

- Panel ejecutivo
- Producción
- Operaciones
- Planta / Procesamiento
- Finanzas
- Ejecutivo / Directorio
- ROI / Valor
- Comercial
- SAP ERP
- SAP MII
- SAP ME
- SAP CAP
- SAP BTP
- Downtime
- Energía
- Inventario
- HSE / Riesgo
- Contratos
- Todas las preguntas

## Endpoints nuevos

```text
/api/buttons
/api/button-execute/<button_id>
/api/run-all-buttons
```

## Resultado esperado

Al presionar un botón, la app muestra movimiento, ejecuta la simulación y despliega respuestas didácticas de todas las preguntas asociadas.
