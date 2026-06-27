# Energy AI Copilot - Versión interactiva

## Objetivo
Convertir la app Energy AI Copilot en una demo más usable, visual e interactiva para cliente, con pantallas responsivas, botones de simulación y preguntas dinámicas con respuesta.

## Mejoras incorporadas

1. **Pantallas ajustables a computador, tablet y celular**
   - Diseño responsive.
   - Menú lateral para escritorio.
   - Barra inferior para celular.
   - Tablas con scroll horizontal en pantallas pequeñas.

2. **Pantallas funcionales**
   - Inicio ejecutivo.
   - Operaciones.
   - Finanzas.
   - Preguntas dinámicas.
   - Simuladores SAP.
   - Centro de acciones.

3. **Botones de simulación**
   - SAP ERP.
   - SAP MII.
   - SAP ME.
   - SAP CAP.
   - SAP BTP.
   - Escenarios de downtime, energía, inventario, HSE y contratos.

4. **Scroll horizontal**
   - Tarjetas de simuladores SAP.
   - Escenarios rápidos.
   - Filtros de preguntas en celular.

5. **Preguntas dinámicas con respuesta**
   - Las preguntas base se cargan desde `data/questions.json`.
   - Cada pregunta entrega respuesta, valor de negocio, fuente simulada y acción recomendada.

6. **Endpoints nuevos**
   - `/api/kpis`
   - `/api/screens`
   - `/api/question-areas`
   - `/api/simulate/sap`
   - `/api/simulate/mii`
   - `/api/simulate/me`
   - `/api/simulate/cap`
   - `/api/simulate/btp`
   - `/api/scenario/downtime`
   - `/api/scenario/energy`
   - `/api/scenario/inventory`
   - `/api/scenario/hse`
   - `/api/scenario/contract`

## Cómo se vende
La app permite que gerencia, operaciones y finanzas exploren datos en tiempo real, prueben escenarios, simulen integraciones SAP y tomen decisiones rápidas desde una sola pantalla.
