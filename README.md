# Energy Executive AI Copilot - ZYMA 360

App robusta, operacional, financiera y ejecutiva para gestionar energia, continuidad operacional, activos criticos, presupuesto, riesgos y decisiones.

## Objetivo
Conectar produccion, planta, mantenimiento, bodega, finanzas y gerencia en una sola vista ejecutiva, mostrando donde se pierde valor, cuanto cuesta, quien debe actuar y que decision tomar.

## Logica de decision
Plan vs real -> desviacion -> causa -> impacto financiero -> responsable -> accion correctiva.

## Modulos
- Gerencia General: plan, desviacion, impacto financiero, decisiones y responsables.
- Operaciones: cumplimiento operativo, disponibilidad de activos, restricciones y alertas.
- Planta / Procesamiento energetico: generacion, disponibilidad, calidad de servicio, consumo interno.
- Finanzas: presupuesto, costo, perdida por detenciones, inventario y forecast.
- Ejecutivo / Directorio: metas, riesgos, proyeccion, decisiones criticas y retorno.
- Transversal: ROI, costo de no visibilidad, costo de inaccion y ahorro potencial.

## Ejecucion local
```bash
cd Energy_AI_Copilot
pip install -r requirements.txt
python app.py
```
Abrir: http://127.0.0.1:5000

---

## Versión interactiva agregada

Esta versión incluye una interfaz más didáctica e interactiva:

- Botones para simular SAP, MII, ME, CAP y BTP.
- Preguntas dinámicas por perfil con respuesta automática.
- Pantallas responsivas para escritorio, tablet y celular.
- Scroll horizontal para explorar simuladores y escenarios.
- Centro de acciones con alertas, responsables y recomendaciones.
- Endpoints de simulación y escenarios de negocio.

Ejecutar:

```bash
pip install -r requirements.txt
python app.py
```

Abrir:

```text
http://127.0.0.1:5000
```


## Versión interactiva con botones en movimiento

Esta versión incorpora botones ejecutables con animación, progreso, simulaciones SAP integradas y respuestas para todas las preguntas asociadas a cada módulo.

Endpoints principales:

```text
/api/buttons
/api/button-execute/dashboard
/api/button-execute/production
/api/button-execute/finance
/api/button-execute/sap
/api/button-execute/mii
/api/button-execute/me
/api/button-execute/cap
/api/button-execute/btp
/api/run-all-buttons
```
