# Arquitectura - Energy Executive AI Copilot

## Capas
1. Frontend responsive en HTML/CSS/JS.
2. Backend Flask con APIs ejecutivas.
3. Datos simulados CSV/JSON.
4. Simuladores SAP:
   - MII: endpoints tipo XMII/Illuminator.
   - ME: ordenes, activos y work orders.
   - CAP: servicios OData simulados.
   - BTP: destinations y workflow.
5. Nube: Dockerfile, Procfile, render.yaml y railway.json.

## Flujo de datos
MII/ME/ERP simulado -> CAP de negocio -> API ejecutiva -> preguntas didacticas -> decision gerencial.

## Promesa de valor
La app permite conectar produccion, planta, mantenimiento, bodega y finanzas en una sola vision ejecutiva, mostrando en tiempo real donde se pierde valor, cuanto cuesta, quien debe actuar y que decision tomar.
