# Guia de ejecucion - Energy Executive AI Copilot

## 1. Ejecutar en computador
Descomprimir el ZIP, entrar a la carpeta y ejecutar:

Windows:
```bash
cd Downloads\Energy_AI_Copilot
pip install -r requirements.txt
python app.py
```

Mac / Linux:
```bash
cd ~/Downloads/Energy_AI_Copilot
pip3 install -r requirements.txt
python3 app.py
```

Abrir: http://127.0.0.1:5000

## 2. Simuladores SAP
Los simuladores quedan activos al ejecutar app.py.

### SAP MII
- /XMII/Illuminator?QueryTemplate=EnergyAI/Production/GetPlanVsActual&Content-Type=text/json
- /XMII/Illuminator?QueryTemplate=EnergyAI/Assets/GetCriticalAssets&Content-Type=text/json
- /XMII/Illuminator?QueryTemplate=EnergyAI/Plant/GetPerformance&Content-Type=text/json
- /XMII/Illuminator?QueryTemplate=EnergyAI/Financial/GetValueLoss&Content-Type=text/json
- /XMII/Illuminator?QueryTemplate=EnergyAI/Risk/GetAlerts&Content-Type=text/json

### SAP ME
- /ME/api/production-orders
- /ME/api/equipment-status
- /ME/api/work-orders

### SAP CAP
- /cap/odata/v4/energy/$metadata
- /cap/odata/v4/energy/ProductionPlan
- /cap/odata/v4/energy/FinancialValueLoss
- /cap/odata/v4/energy/CriticalAsset
- /cap/odata/v4/energy/SafetyEnvironmentalRisk
- /cap/odata/v4/energy/CorrectiveAction

### SAP BTP
- /btp/destination/status
- /btp/workflow/tasks

## 3. Celular
Computador y celular deben estar en la misma WiFi.

1. Ejecutar `python app.py`.
2. Buscar IP del computador:
   - Windows: `ipconfig`
   - Mac: `ipconfig getifaddr en0`
3. Abrir en celular: `http://IP-DE-TU-COMPUTADOR:5000`.

## 4. Nube con Render
Subir la carpeta a GitHub y crear Web Service en Render.

Configuracion:
- Build Command: `pip install -r requirements.txt`
- Start Command: `python app.py`
- Health Check Path: `/health`

Variables:
- APP_HOST=0.0.0.0
- APP_PORT=5000
- MII_MODE=simulator
- ME_MODE=simulator
- CAP_MODE=simulator
- BTP_MODE=simulator
