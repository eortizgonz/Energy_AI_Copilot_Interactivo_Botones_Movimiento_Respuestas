from flask import Flask, jsonify, render_template, request, Response
import csv, json, os, socket, time, random

app = Flask(__name__)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, 'data')


def rows(name):
    path = os.path.join(DATA_DIR, name)
    with open(path, encoding='utf-8') as f:
        return list(csv.DictReader(f))


def num(v):
    try:
        return float(str(v).replace(',', '.'))
    except Exception:
        return 0.0


def load_questions():
    path = os.path.join(DATA_DIR, 'questions.json')
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def motion(value, pct=0.04):
    base = num(value)
    if base == 0:
        return base
    return round(base * (1 + random.uniform(-pct, pct)), 2)


def risk_summary():
    prod = rows('production_plan.csv')
    assets = rows('critical_assets.csv')
    risks = rows('risks_alerts.csv')
    loss = sum(max(0, num(r.get('financial_impact_usd', 0))) for r in prod)
    loss += sum(num(r.get('financial_risk_usd', 0)) for r in assets if r.get('status', '').lower() != 'operativo')
    critical = [r for r in risks if r.get('priority', '').lower() in ['critica', 'crítica', 'alta']]
    return {
        'executive_risk': 'Alto' if len(critical) >= 3 else 'Medio',
        'visible_loss_usd': round(loss, 2),
        'critical_alerts': len(critical),
        'main_issue': 'INV-07 detenido parcial y TRF-03 con riesgo de continuidad',
        'decision_today': 'Aprobar cuadrilla extraordinaria, redistribuir carga y cerrar permiso critico HSE',
        'updated_at': time.strftime('%H:%M:%S')
    }


def kpis():
    prod = rows('production_plan.csv')
    assets = rows('critical_assets.csv')
    plant = rows('plant_performance.csv')
    risks = rows('risks_alerts.csv')
    plan = sum(num(r.get('planned_mwh', r.get('plan_mwh', 0))) for r in prod)
    actual = sum(num(r.get('actual_mwh', r.get('real_mwh', 0))) for r in prod)
    compliance = round(actual / plan * 100, 1) if plan else 0
    avg_oee = round(sum(num(r.get('oee_pct', r.get('efficiency_pct', 0))) for r in plant) / max(1, len(plant)), 1)
    critical_assets = len([a for a in assets if a.get('status', '').lower() != 'operativo'])
    critical_risks = len([r for r in risks if r.get('priority', '').lower() in ['critica', 'crítica', 'alta']])
    return {
        'production_plan_mwh': round(plan, 2),
        'production_actual_mwh': round(actual, 2),
        'production_compliance_pct': motion(compliance, 0.01),
        'oee_global_pct': motion(avg_oee, 0.02),
        'critical_assets': critical_assets,
        'critical_risks': critical_risks,
        'estimated_loss_usd': motion(risk_summary()['visible_loss_usd'], 0.03),
        'otif_pct': motion(91.3, 0.02),
        'updated_at': time.strftime('%H:%M:%S')
    }


def answer_question(q):
    q_norm = (q or '').lower().strip()
    for item in load_questions():
        item_q = item['question'].lower().strip()
        if item_q == q_norm or item_q in q_norm or q_norm in item_q:
            return enrich_answer(item)
    mapping = [
        ('plan', '¿Estamos cumpliendo el plan de producción diario, semanal y mensual?'),
        ('desviacion', '¿Cuál es la principal desviación del día y cuánto dinero representa?'),
        ('desviación', '¿Cuál es la principal desviación del día y cuánto dinero representa?'),
        ('dinero', '¿Dónde estamos perdiendo más valor: mina, planta, mantenimiento, bodega o energía?'),
        ('activo', '¿Qué activo crítico está poniendo en riesgo la continuidad operacional?'),
        ('cuello', '¿Cuál es el cuello de botella actual de la operación?'),
        ('aprobacion', '¿Qué decisiones requieren mi aprobación hoy?'),
        ('aprobación', '¿Qué decisiones requieren mi aprobación hoy?'),
        ('riesgo', '¿Qué riesgos operacionales, financieros, ambientales o de seguridad pueden escalar?'),
        ('presupuesto', '¿Dónde estamos sobre presupuesto?'),
        ('inventario', '¿Cuánto capital está inmovilizado en inventario de repuestos?'),
        ('sap', 'Estado conexión MII ME CAP BTP'),
        ('mii', 'Estado conexión MII ME CAP BTP'),
        ('me', 'Estado conexión MII ME CAP BTP'),
        ('cap', 'Estado conexión MII ME CAP BTP'),
        ('btp', 'Estado conexión MII ME CAP BTP'),
        ('actuamos', '¿Qué pasa si no actuamos?')
    ]
    qs = load_questions()
    for key, target in mapping:
        if key in q_norm:
            for item in qs:
                if item['question'] == target:
                    return enrich_answer(item)
    return {
        'category': 'Copiloto',
        'question': q,
        'learning': 'Pregunta libre',
        'source': 'Datos simulados',
        'answer': 'No encontré una respuesta exacta. Selecciona una pregunta dinámica del panel por perfil para obtener una respuesta guiada, fuente simulada, valor de negocio y acción recomendada.',
        'business_value': 'Estandariza la conversación ejecutiva y operacional.',
        'recommended_action': 'Usar filtros por perfil y seleccionar una pregunta base.'
    }


def enrich_answer(item):
    out = dict(item)
    out.setdefault('recommended_action', 'Revisar el detalle, asignar responsable y ejecutar acción correctiva desde el centro de acciones.')
    if 'Gerencia' in out.get('category', ''):
        out['recommended_action'] = 'Priorizar decisión ejecutiva, asignar responsable y revisar impacto financiero en el panel.'
    elif 'Operaciones' in out.get('category', '') or 'Planta' in out.get('category', ''):
        out['recommended_action'] = 'Revisar restricción operativa, redistribuir carga y confirmar plan de recuperación del turno.'
    elif 'Finanzas' in out.get('category', ''):
        out['recommended_action'] = 'Validar impacto económico, comparar contra presupuesto y activar plan de ahorro.'
    elif 'SAP' in out.get('category', ''):
        out['recommended_action'] = 'Probar simuladores SAP MII, ME, CAP y BTP desde el panel de integración.'
    return out


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/health')
def health():
    return jsonify({'status': 'ok', 'app': 'Energy Executive AI Copilot Interactive', 'mode': 'simulator', 'time': time.strftime('%H:%M:%S')})


@app.route('/api/kpis')
def api_kpis():
    return jsonify(kpis())


@app.route('/api/dashboard')
def dashboard():
    return jsonify({
        'kpis': kpis(),
        'risk': risk_summary(),
        'production': rows('production_plan.csv'),
        'assets': rows('critical_assets.csv'),
        'budget': rows('budget.csv'),
        'actions': rows('actions.csv'),
        'plant': rows('plant_performance.csv')
    })


@app.route('/api/questions')
def questions():
    area = request.args.get('area', '')
    q = load_questions()
    if area:
        q = [x for x in q if x.get('category') == area]
    return jsonify(q)


@app.route('/api/question-areas')
def question_areas():
    areas = sorted(set(x.get('category', 'General') for x in load_questions()))
    return jsonify(areas)


@app.route('/api/question-answer', methods=['GET', 'POST'])
def qa():
    q = request.args.get('q') if request.method == 'GET' else (request.json or {}).get('question', '')
    return jsonify(answer_question(q))


@app.route('/api/risk')
def risk():
    return jsonify(risk_summary())


@app.route('/api/alerts')
def alerts():
    return jsonify(rows('risks_alerts.csv'))


@app.route('/api/actions')
def actions():
    return jsonify(rows('actions.csv'))


@app.route('/api/financial-impact')
def financial():
    return jsonify(rows('financial_value.csv'))


@app.route('/api/screens')
def screens():
    return jsonify([
        {'id': 'home', 'title': 'Inicio Ejecutivo', 'description': 'KPI de producción, pérdidas, riesgos y decisiones del día.'},
        {'id': 'operations', 'title': 'Operaciones', 'description': 'Plan vs real, activos, planta, restricciones y alertas.'},
        {'id': 'finance', 'title': 'Finanzas', 'description': 'Pérdidas, costos, presupuesto, margen y forecast.'},
        {'id': 'commercial', 'title': 'Comercial', 'description': 'Contratos, clientes, entregas y cumplimiento.'},
        {'id': 'simulators', 'title': 'Simuladores SAP', 'description': 'Botones SAP, MII, ME, CAP y BTP integrados en la app.'},
        {'id': 'questions', 'title': 'Preguntas dinámicas', 'description': 'Exploración por perfil con respuesta didáctica.'}
    ])


@app.route('/api/whatif')
def whatif():
    availability = float(request.args.get('availability_improvement', 10))
    inventory = float(request.args.get('inventory_reduction', 15))
    energy = float(request.args.get('energy_reduction', 8))
    base_loss = sum(num(r.get('loss_usd', 0)) for r in rows('financial_value.csv'))
    inventory_capital = 420000
    savings = base_loss * (availability / 100) + inventory_capital * (inventory / 100) * 0.18 + 12800 * (energy / 100)
    return jsonify({
        'availability_improvement_pct': availability,
        'inventory_reduction_pct': inventory,
        'energy_reduction_pct': energy,
        'estimated_savings_usd': round(savings, 2),
        'message': 'Simulación de ahorro por disponibilidad, inventario y consumo energético.'
    })


@app.route('/api/simulate/<system>')
def simulate_system(system):
    system = system.lower()
    payloads = {
        'sap': {'system': 'SAP ERP', 'status': 'Activo', 'description': 'Simula datos maestros, costos, presupuesto, inventario y ventas.', 'endpoint': '/api/dashboard', 'data': {'orders': 18, 'budget_variance_pct': 7.8, 'inventory_capital_usd': 420000}},
        'mii': {'system': 'SAP MII', 'status': 'Activo', 'description': 'Simula captura de datos de planta, producción, activos y alarmas.', 'endpoint': '/XMII/Illuminator?QueryTemplate=EnergyAI/Production/GetPlanVsActual&Content-Type=text/json', 'data': rows('production_plan.csv')[:4]},
        'me': {'system': 'SAP ME', 'status': 'Activo', 'description': 'Simula ejecución, órdenes, equipos y eventos operativos.', 'endpoint': '/ME/api/production-orders', 'data': rows('me_orders.csv')[:5]},
        'cap': {'system': 'SAP CAP', 'status': 'Activo', 'description': 'Simula servicios OData y lógica de negocio para apps.', 'endpoint': '/cap/odata/v4/energy/ProductionPlan', 'data': rows('cap_entities.csv')},
        'btp': {'system': 'SAP BTP', 'status': 'Activo', 'description': 'Simula destinos, workflows, integración y tareas de aprobación.', 'endpoint': '/btp/workflow/tasks', 'data': rows('actions.csv')[:4]}
    }
    return jsonify(payloads.get(system, {'system': system, 'status': 'No encontrado'}))


@app.route('/api/scenario/<name>')
def scenario(name):
    scenarios = {
        'downtime': {'title': 'Downtime crítico', 'result': 'Activo INV-07 afecta generación y genera pérdida estimada.', 'impact': 'USD 31.500', 'action': 'Activar mantenimiento urgente y redistribuir carga.'},
        'energy': {'title': 'Sobreconsumo energético', 'result': 'Consumo por unidad sobre estándar en planta térmica.', 'impact': 'USD 12.800', 'action': 'Ajustar setpoints, revisar eficiencia y comparar contra presupuesto.'},
        'inventory': {'title': 'Inventario crítico', 'result': 'Repuesto TRF-03 bajo mínimo y puede extender parada.', 'impact': 'Riesgo continuidad', 'action': 'Acelerar compra y activar proveedor alternativo.'},
        'hse': {'title': 'Riesgo HSE', 'result': 'Permiso crítico próximo a vencer y acción correctiva atrasada.', 'impact': 'Riesgo regulatorio', 'action': 'Bloquear actividad hasta regularizar permisos.'},
        'contract': {'title': 'Contrato en riesgo', 'result': 'Cliente estratégico con entrega comprometida y riesgo de incumplimiento.', 'impact': 'Penalidad potencial', 'action': 'Priorizar despacho y confirmar fecha real al cliente.'}
    }
    return jsonify(scenarios.get(name, {'title': name, 'result': 'Escenario no encontrado'}))


@app.route('/simulator/status')
def sim_status():
    return jsonify({'SAP': 'Activo - simulador ERP', 'MII': 'Activo - simulador XMII Illuminator', 'ME': 'Activo - simulador órdenes y activos', 'CAP': 'Activo - OData simulado', 'BTP': 'Activo - Destinations y Workflow simulado'})


@app.route('/XMII/Illuminator')
def xmii():
    qt = request.args.get('QueryTemplate', '')
    if 'Production' in qt:
        data = rows('production_plan.csv')
    elif 'Assets' in qt:
        data = rows('critical_assets.csv')
    elif 'Plant' in qt or 'Performance' in qt:
        data = rows('plant_performance.csv')
    elif 'Financial' in qt:
        data = rows('financial_value.csv')
    elif 'Risk' in qt:
        data = rows('risks_alerts.csv')
    else:
        data = {'available_templates': ['EnergyAI/Production/GetPlanVsActual', 'EnergyAI/Assets/GetCriticalAssets', 'EnergyAI/Plant/GetPerformance', 'EnergyAI/Financial/GetValueLoss', 'EnergyAI/Risk/GetAlerts']}
    return jsonify({'QueryTemplate': qt, 'Rowsets': data})


@app.route('/ME/api/production-orders')
def me_orders():
    return jsonify(rows('me_orders.csv'))


@app.route('/ME/api/equipment-status')
def me_eq():
    return jsonify(rows('critical_assets.csv'))


@app.route('/ME/api/work-orders')
def me_wo():
    return jsonify(rows('actions.csv'))


@app.route('/cap/odata/v4/energy/$metadata')
def cap_meta():
    ents = ''.join([f"<EntitySet Name='{r['entity']}' EntityType='Energy.{r['entity']}'/>" for r in rows('cap_entities.csv')])
    return Response(f"<?xml version='1.0'?><edmx:Edmx><edmx:DataServices><Schema Namespace='Energy'>{ents}</Schema></edmx:DataServices></edmx:Edmx>", mimetype='application/xml')


@app.route('/cap/odata/v4/energy/<entity>')
def cap_entity(entity):
    files = {'ProductionPlan': 'production_plan.csv', 'FinancialValueLoss': 'financial_value.csv', 'CriticalAsset': 'critical_assets.csv', 'SafetyEnvironmentalRisk': 'safety_environment.csv', 'CorrectiveAction': 'actions.csv'}
    return jsonify({'value': rows(files.get(entity, 'cap_entities.csv'))})


@app.route('/btp/destination/status')
def btp_dest():
    return jsonify({'MII_DESTINATION': 'OK simulator', 'ME_DESTINATION': 'OK simulator', 'CAP_SERVICE': 'OK simulator', 'ERP_DESTINATION': 'OK simulator', 'WORKFLOW': 'OK simulator'})


@app.route('/btp/workflow/tasks')
def btp_tasks():
    return jsonify(rows('actions.csv'))


# -----------------------------------------------------------------------------
# Interactive button execution layer
# Each functional button returns movement, simulated execution, associated
# questions, guided answers, KPI changes and recommended actions.
# -----------------------------------------------------------------------------
BUTTON_DEFINITIONS = {
    'dashboard': {
        'label': 'Panel ejecutivo', 'module': 'Resumen', 'color': 'blue',
        'question_keywords': ['plan', 'desviación', 'valor', 'riesgo', 'aprobación'],
        'message': 'Actualiza el resumen ejecutivo con producción, pérdidas, riesgos y decisiones del día.'
    },
    'production': {
        'label': 'Producción', 'module': 'Operaciones', 'color': 'green',
        'question_keywords': ['plan de producción', 'actividad', 'cumplió', 'toneladas', 'volumen'],
        'message': 'Simula plan vs real, unidades con bajo cumplimiento y recuperación del plan operativo.'
    },
    'operations': {
        'label': 'Operaciones', 'module': 'Operaciones', 'color': 'green',
        'question_keywords': ['equipos', 'horas productivas', 'turnos', 'restricciones', 'alertas'],
        'message': 'Ejecuta control operacional de restricciones, continuidad y alertas del turno.'
    },
    'plant': {
        'label': 'Planta / Procesamiento', 'module': 'Planta', 'color': 'cyan',
        'question_keywords': ['planta', 'recuperación', 'energía', 'calidad', 'reactivos'],
        'message': 'Revisa desempeño de planta, recuperación, energía, calidad y variables fuera de rango.'
    },
    'finance': {
        'label': 'Finanzas', 'module': 'Finanzas', 'color': 'orange',
        'question_keywords': ['costo', 'presupuesto', 'dinero', 'capital', 'margen', 'forecast'],
        'message': 'Valoriza pérdidas, desviaciones presupuestarias, capital atrapado y ahorro potencial.'
    },
    'executive': {
        'label': 'Ejecutivo / Directorio', 'module': 'Ejecutivo', 'color': 'purple',
        'question_keywords': ['mensual', 'anual', 'estratégico', 'decisiones críticas', 'ebitda', 'metas'],
        'message': 'Genera visión ejecutiva de metas, riesgo, decisiones críticas y proyección de cierre.'
    },
    'roi': {
        'label': 'ROI / Valor', 'module': 'Transversal', 'color': 'green',
        'question_keywords': ['roi', 'ahorro', 'visibilidad', 'decisiones', 'manuales', '3, 6 o 12 meses'],
        'message': 'Calcula valor potencial por reducción de pérdidas, decisiones tardías y reportes manuales.'
    },
    'commercial': {
        'label': 'Comercial', 'module': 'Comercial', 'color': 'blue',
        'question_keywords': ['cliente', 'contrato', 'cumplimiento', 'entrega', 'mercado'],
        'message': 'Simula riesgo de clientes, contratos, entregas y compromisos comerciales.'
    },
    'sap': {
        'label': 'SAP ERP', 'module': 'SAP', 'color': 'blue',
        'question_keywords': ['sap', 'estado conexión', 'erp'],
        'message': 'Simula conexión ERP para costos, presupuesto, inventario, ventas y datos maestros.'
    },
    'mii': {
        'label': 'SAP MII', 'module': 'SAP', 'color': 'blue',
        'question_keywords': ['mii', 'estado conexión', 'planta'],
        'message': 'Simula captura de datos de planta, producción, activos y alarmas en tiempo real.'
    },
    'me': {
        'label': 'SAP ME', 'module': 'SAP', 'color': 'green',
        'question_keywords': ['me', 'estado conexión', 'órdenes'],
        'message': 'Simula ejecución de órdenes, estado de equipos y trazabilidad operativa.'
    },
    'cap': {
        'label': 'SAP CAP', 'module': 'SAP', 'color': 'orange',
        'question_keywords': ['cap', 'estado conexión', 'odata'],
        'message': 'Simula servicios OData, lógica de negocio y extensión de procesos.'
    },
    'btp': {
        'label': 'SAP BTP', 'module': 'SAP', 'color': 'purple',
        'question_keywords': ['btp', 'estado conexión', 'workflow', 'nube'],
        'message': 'Simula destinations, workflow, integración, aprobaciones y servicios cloud.'
    },
    'downtime': {
        'label': 'Downtime', 'module': 'Escenario', 'color': 'red',
        'question_keywords': ['activo crítico', 'detenido', 'parada', 'continuidad'],
        'message': 'Simula una parada crítica y calcula impacto operacional y financiero.'
    },
    'energy': {
        'label': 'Energía', 'module': 'Escenario', 'color': 'orange',
        'question_keywords': ['energía', 'sobrecosto', 'consumo'],
        'message': 'Simula sobreconsumo energético y recomienda acciones de eficiencia.'
    },
    'inventory': {
        'label': 'Inventario', 'module': 'Escenario', 'color': 'purple',
        'question_keywords': ['inventario', 'repuestos', 'capital'],
        'message': 'Simula capital atrapado, repuestos críticos y riesgo de continuidad.'
    },
    'hse': {
        'label': 'HSE / Riesgo', 'module': 'Escenario', 'color': 'red',
        'question_keywords': ['hse', 'seguridad', 'ambiental', 'riesgo'],
        'message': 'Simula riesgo de seguridad, ambiental o regulatorio con acciones inmediatas.'
    },
    'contract': {
        'label': 'Contratos', 'module': 'Escenario', 'color': 'blue',
        'question_keywords': ['contrato', 'cliente', 'cumplimiento'],
        'message': 'Simula cumplimiento contractual, entregas críticas y riesgo comercial.'
    },
    'all_questions': {
        'label': 'Todas las preguntas', 'module': 'Copiloto', 'color': 'cyan',
        'question_keywords': [],
        'message': 'Carga todas las preguntas base con respuesta, valor y acción recomendada.'
    }
}


def _match_questions_for_button(button_id):
    qs = load_questions()
    if button_id == 'all_questions':
        return qs
    definition = BUTTON_DEFINITIONS.get(button_id, {})
    module = definition.get('module', '').lower()
    keywords = [k.lower() for k in definition.get('question_keywords', [])]
    selected = []
    for q in qs:
        text = (q.get('question', '') + ' ' + q.get('category', '') + ' ' + q.get('learning', '')).lower()
        if module and (module in q.get('category', '').lower()):
            selected.append(q)
        elif any(k in text for k in keywords):
            selected.append(q)
    # Fallback: use top relevant by category or all first 5
    if not selected:
        selected = qs[:5]
    # Deduplicate preserving order
    out = []
    seen = set()
    for q in selected:
        key = q.get('question')
        if key not in seen:
            seen.add(key)
            out.append(enrich_answer(q))
    return out


def _button_motion(button_id):
    k = kpis()
    base_steps = [
        'Inicializando simulador',
        'Leyendo datos simulados',
        'Calculando impacto',
        'Generando respuesta',
        'Recomendando acción'
    ]
    if button_id in ['sap','mii','me','cap','btp']:
        base_steps = ['Conectando destino', 'Consultando servicio', 'Recibiendo payload', 'Validando datos', 'Respuesta lista']
    return {
        'progress_pct': random.randint(82, 100),
        'pulse': True,
        'sparkline': [round(random.uniform(50, 100), 1) for _ in range(12)],
        'kpi_delta': {
            'production_compliance_pct': round(random.uniform(-2.5, 3.8), 1),
            'oee_delta_pct': round(random.uniform(-1.8, 2.6), 1),
            'estimated_loss_delta_usd': round(random.uniform(-14500, 22000), 0),
            'risk_delta': random.choice([-1, 0, 1, 2])
        },
        'steps': [{'step': s, 'status': 'ok' if i < 4 else 'completed', 'time_ms': random.randint(120, 780)} for i, s in enumerate(base_steps)],
        'updated_at': time.strftime('%H:%M:%S'),
        'live_kpis': k
    }


@app.route('/api/buttons')
def buttons():
    return jsonify([{'id': k, **v, 'associated_questions': len(_match_questions_for_button(k))} for k, v in BUTTON_DEFINITIONS.items()])


@app.route('/api/button-execute/<button_id>', methods=['GET','POST'])
def button_execute(button_id):
    button_id = button_id.lower().strip()
    definition = BUTTON_DEFINITIONS.get(button_id)
    if not definition:
        return jsonify({'error': 'Botón no encontrado', 'button_id': button_id, 'available': list(BUTTON_DEFINITIONS.keys())}), 404
    associated = _match_questions_for_button(button_id)
    simulation = None
    scenario_data = None
    if button_id in ['sap','mii','me','cap','btp']:
        with app.test_request_context():
            # Use the same business data as the existing simulator endpoint.
            simulation = simulate_system(button_id).get_json()
    if button_id in ['downtime','energy','inventory','hse','contract']:
        scenario_data = scenario(button_id).get_json()
    return jsonify({
        'button_id': button_id,
        'label': definition['label'],
        'module': definition['module'],
        'color': definition['color'],
        'execution_message': definition['message'],
        'motion': _button_motion(button_id),
        'simulation': simulation,
        'scenario': scenario_data,
        'total_associated_questions': len(associated),
        'associated_questions': associated,
        'summary': {
            'what_happened': 'El botón ejecutó una simulación visual y consultó las preguntas asociadas al módulo.',
            'what_user_gets': 'Movimiento de KPI, trazabilidad del flujo, respuestas didácticas, valor de negocio y acción recomendada.',
            'next_action': associated[0].get('recommended_action') if associated else 'Revisar el panel y seleccionar una pregunta.'
        }
    })


@app.route('/api/run-all-buttons')
def run_all_buttons():
    results = []
    for button_id in BUTTON_DEFINITIONS:
        definition = BUTTON_DEFINITIONS[button_id]
        qs = _match_questions_for_button(button_id)
        results.append({
            'button_id': button_id,
            'label': definition['label'],
            'module': definition['module'],
            'status': 'Ejecutado',
            'questions_answered': len(qs),
            'motion': _button_motion(button_id),
            'first_answer': qs[0] if qs else None
        })
    return jsonify({'total_buttons': len(results), 'total_questions_base': len(load_questions()), 'results': results})



if __name__ == '__main__':
    host = os.environ.get('APP_HOST', '0.0.0.0')
    port = int(os.environ.get('PORT', os.environ.get('APP_PORT', '5000')))
    print('Local: http://127.0.0.1:%s' % port)
    try:
        ip = socket.gethostbyname(socket.gethostname())
        print('Celular misma WiFi: http://%s:%s' % (ip, port))
    except Exception:
        pass
    app.run(host=host, port=port, debug=False)
