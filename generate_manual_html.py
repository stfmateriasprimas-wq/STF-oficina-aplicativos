# -*- coding: utf-8 -*-
html_content = '''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Manual Oficial de Operaciones, Ingeniería & Gobernanza de Aplicativos · STF GROUP S.A.</title>
  <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&display=swap');

    @page {
      size: A4 portrait;
      margin: 12mm 14mm 14mm 14mm;
      @bottom-right {
        content: counter(page);
        font-family: 'Plus Jakarta Sans', sans-serif;
        font-size: 8pt;
        color: #94a3b8;
      }
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
      -webkit-print-color-adjust: exact !important;
      print-color-adjust: exact !important;
    }

    body {
      font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
      font-size: 9pt;
      line-height: 1.5;
      color: #0f172a;
      background: #ffffff;
    }

    .page-break {
      page-break-before: always;
      break-before: page;
    }

    .no-break {
      page-break-inside: avoid;
      break-inside: avoid;
    }

    /* HEADER CORPORATIVO SUPERIOR PLANO */
    .doc-page-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding-bottom: 8px;
      margin-bottom: 14px;
      border-bottom: 1.5px solid #0f172a;
    }

    .doc-page-header .brand-left {
      display: flex;
      align-items: center;
      gap: 10px;
    }

    .doc-page-header .brand-logo-img {
      height: 20px;
      width: auto;
      display: block;
    }

    .doc-page-header .brand-text {
      font-size: 7.5pt;
      font-weight: 700;
      letter-spacing: 1px;
      text-transform: uppercase;
      color: #475569;
    }

    .doc-page-header .doc-meta-right {
      font-size: 7.5pt;
      font-weight: 600;
      color: #64748b;
      text-align: right;
    }

    /* PORTADA CORPORATIVA PLANA */
    .cover-container {
      min-height: 255mm;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      padding: 15mm 10mm 15mm 10mm;
      page-break-after: always;
      background: #ffffff;
      border: 1px solid #cbd5e1;
      border-radius: 8px;
      position: relative;
    }

    .cover-top-brand {
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      border-bottom: 2px solid #0f172a;
      padding-bottom: 18px;
      margin-bottom: 30px;
    }

    .cover-logo-img {
      height: 52px;
      width: auto;
      display: block;
    }

    .cover-brand-subnames {
      text-align: right;
      font-size: 8.5pt;
      font-weight: 700;
      color: #475569;
      letter-spacing: 2px;
      text-transform: uppercase;
      margin-top: 6px;
    }

    .cover-content {
      flex: 1;
      display: flex;
      flex-direction: column;
      justify-content: center;
      padding: 10px 0;
    }

    .cover-pill {
      display: inline-block;
      padding: 4px 12px;
      background: #f1f5f9;
      border: 1px solid #cbd5e1;
      border-radius: 4px;
      font-size: 8pt;
      font-weight: 800;
      color: #0f172a;
      letter-spacing: 1.5px;
      text-transform: uppercase;
      margin-bottom: 18px;
      width: fit-content;
    }

    .cover-main-title {
      font-size: 27pt;
      font-weight: 800;
      line-height: 1.15;
      color: #0f172a;
      letter-spacing: -0.5px;
      margin-bottom: 14px;
    }

    .cover-subtitle {
      font-size: 11pt;
      color: #334155;
      line-height: 1.6;
      max-width: 680px;
      margin-bottom: 28px;
    }

    .cover-kpi-bar {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 12px;
      margin-bottom: 30px;
    }

    .cover-kpi-box {
      border: 1px solid #e2e8f0;
      border-radius: 6px;
      padding: 12px;
      background: #f8fafc;
    }

    .cover-kpi-box .val {
      font-size: 16pt;
      font-weight: 800;
      color: #0f172a;
      line-height: 1;
      margin-bottom: 4px;
    }

    .cover-kpi-box .lbl {
      font-size: 7.5pt;
      font-weight: 700;
      color: #64748b;
      text-transform: uppercase;
      letter-spacing: 0.5px;
    }

    .cover-footer-meta {
      border-top: 1.5px solid #cbd5e1;
      padding-top: 16px;
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 14px;
      font-size: 8pt;
      color: #475569;
    }

    .cover-footer-meta strong {
      color: #0f172a;
      display: block;
      font-size: 8.5pt;
      margin-bottom: 2px;
    }

    /* ENCABEZADOS DE SECCIÓN */
    .section-title-banner {
      background: #0f172a;
      color: #ffffff;
      padding: 10px 14px;
      border-radius: 6px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 14px;
      page-break-inside: avoid;
    }

    .section-title-banner h2 {
      font-size: 13pt;
      font-weight: 800;
      letter-spacing: -0.2px;
      display: flex;
      align-items: center;
      gap: 10px;
    }

    .section-title-banner .num-tag {
      background: #ffffff;
      color: #0f172a;
      font-size: 9pt;
      font-weight: 800;
      padding: 2px 8px;
      border-radius: 4px;
    }

    .section-title-banner .subtag {
      font-size: 8pt;
      font-weight: 600;
      color: #94a3b8;
      text-transform: uppercase;
      letter-spacing: 0.5px;
    }

    /* BLOQUES DE CONTENIDO */
    .text-box {
      background: #ffffff;
      border: 1px solid #e2e8f0;
      border-radius: 6px;
      padding: 12px 14px;
      margin-bottom: 12px;
    }

    .text-box h4 {
      font-size: 10pt;
      font-weight: 800;
      color: #0f172a;
      margin-bottom: 6px;
    }

    .text-box p {
      font-size: 8.5pt;
      color: #334155;
      line-height: 1.5;
      margin-bottom: 6px;
    }

    .text-box p:last-child {
      margin-bottom: 0;
    }

    /* TARJETAS DE CAPTURA CON ESTILO PLANO */
    .figure-flat-card {
      border: 1px solid #cbd5e1;
      border-radius: 6px;
      background: #ffffff;
      padding: 8px;
      margin-bottom: 12px;
      page-break-inside: avoid;
    }

    .figure-flat-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding: 4px 6px 6px 6px;
      border-bottom: 1px solid #f1f5f9;
      margin-bottom: 6px;
    }

    .figure-flat-title {
      font-size: 9pt;
      font-weight: 800;
      color: #0f172a;
      display: flex;
      align-items: center;
      gap: 6px;
    }

    .figure-flat-badge {
      font-size: 7pt;
      font-weight: 700;
      padding: 2px 7px;
      border-radius: 3px;
      background: #f1f5f9;
      color: #334155;
      border: 1px solid #cbd5e1;
      text-transform: uppercase;
    }

    .figure-img-frame {
      width: 100%;
      border-radius: 4px;
      overflow: hidden;
      border: 1px solid #e2e8f0;
      background: #f8fafc;
    }

    .figure-img-frame img {
      width: 100%;
      height: auto;
      display: block;
    }

    .figure-flat-caption {
      font-size: 7.5pt;
      color: #475569;
      padding: 6px 4px 2px 4px;
      line-height: 1.4;
    }

    .figure-flat-caption strong {
      color: #0f172a;
    }

    /* GUÍAS PASO A PASO PLANAS */
    .steps-flat-grid {
      display: grid;
      grid-template-columns: repeat(2, 1fr);
      gap: 10px;
      margin: 10px 0 14px 0;
      page-break-inside: avoid;
    }

    .step-flat-item {
      border: 1px solid #e2e8f0;
      background: #f8fafc;
      border-radius: 6px;
      padding: 10px 12px;
      display: flex;
      gap: 10px;
    }

    .step-flat-num {
      width: 24px;
      height: 24px;
      border-radius: 4px;
      background: #0f172a;
      color: #ffffff;
      font-size: 8pt;
      font-weight: 800;
      display: flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }

    .step-flat-body h5 {
      font-size: 8.5pt;
      font-weight: 800;
      color: #0f172a;
      margin-bottom: 4px;
    }

    .step-flat-body p {
      font-size: 8pt;
      color: #334155;
      line-height: 1.45;
      margin-bottom: 4px;
    }

    .step-flat-body ul {
      margin-left: 14px;
      font-size: 7.5pt;
      color: #334155;
      line-height: 1.4;
    }

    /* TABLAS PLANAS */
    .flat-table {
      width: 100%;
      border-collapse: collapse;
      margin: 10px 0 14px 0;
      font-size: 8pt;
      page-break-inside: avoid;
    }

    .flat-table th {
      background: #f1f5f9;
      color: #0f172a;
      font-weight: 800;
      text-align: left;
      padding: 6px 8px;
      border: 1px solid #cbd5e1;
      text-transform: uppercase;
      font-size: 7pt;
      letter-spacing: 0.5px;
    }

    .flat-table td {
      padding: 6px 8px;
      border: 1px solid #e2e8f0;
      color: #334155;
    }

    .flat-table tr:nth-child(even) td {
      background: #f8fafc;
    }

    .code-chip {
      font-family: 'JetBrains Mono', monospace;
      font-size: 7.5pt;
      background: #f1f5f9;
      padding: 1px 4px;
      border-radius: 3px;
      border: 1px solid #e2e8f0;
      color: #0f172a;
    }

    .status-badge {
      display: inline-block;
      padding: 2px 6px;
      border-radius: 3px;
      font-size: 6.5pt;
      font-weight: 800;
      text-transform: uppercase;
    }

    .status-green { background: #dcfce7; color: #166534; border: 1px solid #bbf7d0; }
    .status-yellow { background: #fef3c7; color: #92400e; border: 1px solid #fde68a; }
    .status-red { background: #fee2e2; color: #991b1b; border: 1px solid #fecaca; }
    .status-blue { background: #dbeafe; color: #1e40af; border: 1px solid #bfdbfe; }
  </style>
</head>
<body>

  <!-- PORTADA EJECUTIVA PLANA CON LOGO OFICIAL -->
  <div class="cover-container">
    <div class="cover-top-brand">
      <div>
        <img src="assets/stf-group-logo-black.png" alt="STF GROUP S.A." class="cover-logo-img">
      </div>
      <div class="cover-brand-subnames">
        STUDIO F &middot; ELA &middot; STUDIO F MAN<br>
        <span style="font-size: 7.5pt; color: #64748b; letter-spacing: 1px;">DIRECCIÓN DE APLICATIVOS &middot; SEDE CENTRAL</span>
      </div>
    </div>

    <div class="cover-content">
      <div class="cover-pill">Documento Maestro Oficial de Ingeniería &middot; Noviembre 2026</div>
      <h1 class="cover-main-title">
        MANUAL DE OPERACIONES &<br>
        GOBERNANZA DE APLICATIVOS
      </h1>
      <p class="cover-subtitle">
        Manual integral de arquitectura de software, supervisión de aplicativos industriales para planta textil y talleres satélites, estándar del ciclo de vida SDLC de 6 fases, mesa de ayuda con telemetría en vivo y sincronización cloud con Google Sheets.
      </p>

      <div class="cover-kpi-bar">
        <div class="cover-kpi-box">
          <div class="val">7 Sistemas</div>
          <div class="lbl">Portafolio Industrial Activo</div>
        </div>
        <div class="cover-kpi-box">
          <div class="val">56.0%</div>
          <div class="lbl">Avance Ponderado Global</div>
        </div>
        <div class="cover-kpi-box">
          <div class="val">94% SLA</div>
          <div class="lbl">Cumplimiento en Tiempo</div>
        </div>
        <div class="cover-kpi-box">
          <div class="val">6 Fases</div>
          <div class="lbl">Ciclo de Vida SDLC 100%</div>
        </div>
      </div>
    </div>

    <div class="cover-footer-meta">
      <div>
        <strong>Entidad Corporativa</strong>
        STF GROUP S.A. &middot; Nit: 805.022.257-1<br>
        Planta Industrial &amp; Cadena Logística
      </div>
      <div>
        <strong>Unidad de Ingeniería</strong>
        Oficina de Aplicativos &middot; Dirección TI<br>
        Supervisión: Edwin Diaz (Admin)
      </div>
      <div style="text-align: right;">
        <strong>Edición Oficial</strong>
        Versión 4.2 &middot; Noviembre 2026<br>
        Distribución Confidencial
      </div>
    </div>
  </div>

  <!-- HEADER RECURRENTE EN CADA PÁGINA -->
  <!-- CAPÍTULO 0: INTRODUCCIÓN Y PROPÓSITO ESTRATÉGICO -->
  <div class="page-break"></div>
  <div class="doc-page-header">
    <div class="brand-left">
      <img src="assets/stf-group-logo-black.png" alt="STF GROUP" class="brand-logo-img">
      <span class="brand-text">Manual de Operaciones &middot; Oficina de Aplicativos</span>
    </div>
    <div class="doc-meta-right">Capítulo 0: Introducción &middot; STF GROUP S.A.</div>
  </div>

  <div class="section-title-banner">
    <h2><span class="num-tag">0</span> Introducción &amp; Propósito Estratégico del Sistema</h2>
    <span class="subtag">Fundamentos Corporativos &middot; Visión Global</span>
  </div>

  <div class="text-box">
    <h4>¿En qué consiste el sistema?</h4>
    <p>
      La plataforma <strong>Oficina de Aplicativos de STF GROUP</strong> es una solución web corporativa diseñada para unificar, dirigir y auditar la totalidad de desarrollos de software (aplicativos web y SharePoint) que dan soporte a la cadena de valor textil de las marcas <strong>Studio F, Ela y Studio F Man</strong>.
    </p>
    <p>
      El sistema consolida en un centro de mando único el seguimiento de proyectos en planta (Tintorería, Laboratorio, Calidad AQL, Manufactura de Colchas, Torre de Control y Geo Ubicación de Satélites), el control de compromisos semanales (Sprints), la agenda en calendario adaptada a la jornada de 7h/día, el índice de calidad QA y la mesa de ayuda técnica con telemetría en tiempo real desde terminales industriales.
    </p>
  </div>

  <div class="text-box">
    <h4>¿Para qué fue creado? &mdash; Objetivos y Pilares Estratégicos</h4>
    <p>
      La compañía enfrentaba dispersión operativa al gestionar requerimientos en planillas independientes y canales no auditables. El sistema se estructuró sobre 5 pilares estratégicos:
    </p>
    <table class="flat-table">
      <thead>
        <tr>
          <th style="width: 25%;">Pilar Estratégico</th>
          <th>Objetivo Técnico &amp; Operativo</th>
          <th style="width: 25%;">Impacto en STF GROUP</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>1. Centralización Total</strong></td>
          <td>Consolidar en una consola única los 7 aplicativos industriales con sus URLs, líderes, estados y métricas.</td>
          <td>Visibilidad gerencial inmediata y erradicación de silos de información.</td>
        </tr>
        <tr>
          <td><strong>2. Estandarización SDLC</strong></td>
          <td>Implementar un ciclo de vida formal de 6 fases secuenciales ponderadas (10%, 15%, 30%, 25%, 15%, 5%).</td>
          <td>Calidad de software auditada y reducción drástica de fallas en producción.</td>
        </tr>
        <tr>
          <td><strong>3. Sincronización Cloud</strong></td>
          <td>Enlace bidireccional en vivo con 5 hojas maestras de Google Sheets mediante Webhook y Google Apps Script.</td>
          <td>Persistencia total de datos, respaldo continuo y acceso sin servidores costosos.</td>
        </tr>
        <tr>
          <td><strong>4. Control de Tiempos &amp; SLA</strong></td>
          <td>Algoritmo que computa días transcurridos vs deadline en jornada laboral (Lun-Sáb 6am-1pm) y alerta desvíos.</td>
          <td>Cumplimiento del 94% SLA y entrega puntual de módulos a jefes de área.</td>
        </tr>
        <tr>
          <td><strong>5. Soporte en Planta</strong></td>
          <td>Bandeja de tickets en vivo conectada a 7 terminales de planta con auto-enrutamiento al desarrollador responsable.</td>
          <td>Resolución inmediata de incidencias críticas en líneas activas de confección.</td>
        </tr>
      </tbody>
    </table>
  </div>

  <div class="text-box no-break">
    <h4>Tabla de Contenido Oficial del Manual</h4>
    <table class="flat-table">
      <thead>
        <tr>
          <th style="width: 15%;">Sección</th>
          <th style="width: 45%;">Módulo Funcional</th>
          <th>Foco de Gestión &amp; Alcance</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>Sección 1</strong></td>
          <td>Inicio / Dashboard General</td>
          <td>KPIs globales, velocímetro Q4, cuota de sprints y portafolio de sistemas.</td>
        </tr>
        <tr>
          <td><strong>Sección 2</strong></td>
          <td>Aplicativos &amp; Ciclo de Vida SDLC</td>
          <td>Gobernanza de las 6 etapas ponderadas, acordeones modulares y certificación.</td>
        </tr>
        <tr>
          <td><strong>Sección 3</strong></td>
          <td>Tareas &amp; Asignaciones Operativas</td>
          <td>Carpetas individuales por desarrollador, semáforo de tiempos y auditoría directa.</td>
        </tr>
        <tr>
          <td><strong>Sección 4</strong></td>
          <td>Cronograma &amp; Calendario de Entregas</td>
          <td>Vistas mes/semana/día, jornada laboral (6am-1pm), festivos y drag-and-drop.</td>
        </tr>
        <tr>
          <td><strong>Sección 5</strong></td>
          <td>Equipo de Desarrollo &amp; Perfiles</td>
          <td>Directorio de los 5 ingenieros, capacidad asignada, correos y cambio de avatar.</td>
        </tr>
        <tr>
          <td><strong>Sección 6</strong></td>
          <td>Métricas de Calidad, QA &amp; AQL</td>
          <td>Tablero analítico, índice SLA (94%), dictamen AQL (98.5%) y balanceo de carga.</td>
        </tr>
        <tr>
          <td><strong>Sección 7</strong></td>
          <td>Mesa de Ayuda &amp; Soporte Técnico</td>
          <td>Bandeja de tickets de planta, enlace de 7 terminales y auto-enrutamiento a Juan David.</td>
        </tr>
        <tr>
          <td><strong>Sección 8</strong></td>
          <td>Ajustes del Sistema &amp; Motor Cloud</td>
          <td>Ponderaciones SDLC, 5 hojas maestras de Sheets, metas de sprint y bóveda JSON.</td>
        </tr>
        <tr>
          <td><strong>Sección 9</strong></td>
          <td>Credenciales Oficiales &amp; Seguridad</td>
          <td>Matriz RBAC (Admin vs Dev), autenticación blindada y restablecimiento por OTP.</td>
        </tr>
      </tbody>
    </table>
  </div>

  <!-- SECCIÓN 1: INICIO / DASHBOARD GENERAL -->
  <div class="page-break"></div>
  <div class="doc-page-header">
    <div class="brand-left">
      <img src="assets/stf-group-logo-black.png" alt="STF GROUP" class="brand-logo-img">
      <span class="brand-text">Manual de Operaciones &middot; Oficina de Aplicativos</span>
    </div>
    <div class="doc-meta-right">Sección 1: Inicio / Dashboard &middot; STF GROUP S.A.</div>
  </div>

  <div class="section-title-banner">
    <h2><span class="num-tag">1</span> Inicio / Dashboard General</h2>
    <span class="subtag">Consola Ejecutiva de Supervisión &middot; Rol Administrador</span>
  </div>

  <!-- FIGURA 1.1 -->
  <div class="figure-flat-card">
    <div class="figure-flat-header">
      <span class="figure-flat-title">Figura 1.1 &middot; Panel Superior de Resumen Ejecutivo y Barra de Acciones</span>
      <span class="figure-flat-badge">Dashboard &middot; Vista Superior</span>
    </div>
    <div class="figure-img-frame">
      <img src="assets/manual/pdf_assets/dashboard_admin_top.jpg" alt="Dashboard Admin Top">
    </div>
    <div class="figure-flat-caption">
      <strong>Figura 1.1:</strong> Encabezado ejecutivo del sistema mostrando los chips de estado en tiempo real (7 Aplicativos Activos, 0 En Riesgo, Promedio General: 56.1%), buscador contextual (⌘K) y botones de acción superior.
    </div>
  </div>

  <div class="steps-flat-grid">
    <div class="step-flat-item">
      <div class="step-flat-num">01</div>
      <div class="step-flat-body">
        <h5>Barra de Herramientas de Alta Frecuencia</h5>
        <p>Ubicada en la parte superior derecha de la consola:</p>
        <ul>
          <li><strong>+ Nuevo Aplicativo:</strong> Despliega el modal de alta para registrar un nuevo desarrollo en planta.</li>
          <li><strong>Asignar Tarea:</strong> Ventana emergente para asignar compromisos con fecha límite a cualquier ingeniero.</li>
          <li><strong>Reporte Ejecutivo:</strong> Genera la ficha imprimible con resumen gerencial y marca de agua oficial.</li>
          <li><strong>Sheets Conectado:</strong> Chip dinámico verde que valida la sincronización con Google Sheets.</li>
        </ul>
      </div>
    </div>
    <div class="step-flat-item">
      <div class="step-flat-num">02</div>
      <div class="step-flat-body">
        <h5>Buscador y Métricas Clave de Encabezado</h5>
        <p>Control visual centralizado para la Dirección de Aplicativos:</p>
        <ul>
          <li><strong>Buscador Contextual (⌘K / Ctrl+K):</strong> Filtra al instante por nombre de software, módulo o desarrollador.</li>
          <li><strong>7 Aplicativos Activos:</strong> Volumen total de soluciones en desarrollo o producción auditada.</li>
          <li><strong>0 En Riesgo:</strong> Monitor preventivo que verifica que no existan retrasos críticos en entregas de planta.</li>
          <li><strong>Promedio General (56.1%):</strong> Avance porcentual acumulado de todo el portafolio tecnológico.</li>
        </ul>
      </div>
    </div>
  </div>

  <!-- FIGURA 1.2 -->
  <div class="figure-flat-card page-break">
    <div class="figure-flat-header">
      <span class="figure-flat-title">Figura 1.2 &middot; Velocímetro de Metas Semanales y Cuotas de Sprints</span>
      <span class="figure-flat-badge">Dashboard &middot; Métricas Ágiles</span>
    </div>
    <div class="figure-img-frame">
      <img src="assets/manual/pdf_assets/dashboard_admin_sprints.jpg" alt="Dashboard Admin Sprints">
    </div>
    <div class="figure-flat-caption">
      <strong>Figura 1.2:</strong> Velocímetro semicircular de avance trimestral comparado contra la meta Q4 del 85%, tarjeta de velocidad del equipo (25 módulos/mes) y resumen de sprints semanales.
    </div>
  </div>

  <div class="steps-flat-grid">
    <div class="step-flat-item">
      <div class="step-flat-num">03</div>
      <div class="step-flat-body">
        <h5>Velocímetro Semicircular &mdash; Meta Trimestral Q4 (85%)</h5>
        <p>Mide el avance ponderado actual frente al objetivo del 85% establecido para el cierre de año. El puntero interactivo se recalcula automáticamente conforme los desarrolladores completan tareas y el administrador certifica fases SDLC.</p>
      </div>
    </div>
    <div class="step-flat-item">
      <div class="step-flat-num">04</div>
      <div class="step-flat-body">
        <h5>Velocidad del Equipo &mdash; 25 Módulos / Mes</h5>
        <p>Establece el ritmo de ingeniería esperado (8 módulos semanales). Incluye botón interactivo <em>'Ver Desglose'</em> para auditar la cuota proporcional asignada a cada programador según la cantidad de sistemas que lidera.</p>
      </div>
    </div>
  </div>

  <!-- FIGURA 1.3 -->
  <div class="figure-flat-card no-break">
    <div class="figure-flat-header">
      <span class="figure-flat-title">Figura 1.3 &middot; Modal de Auditoría de Velocidad y Cuota Semanal por Desarrollador</span>
      <span class="figure-flat-badge">Dashboard &middot; Modal de Desglose</span>
    </div>
    <div class="figure-img-frame">
      <img src="assets/manual/pdf_assets/dashboard_admin_modal_velocidad.jpg" alt="Dashboard Modal Velocidad">
    </div>
    <div class="figure-flat-caption">
      <strong>Figura 1.3:</strong> Desglose granular de la meta mensual (25 mods/mes) dividida proporcionalmente: Jose Guzman (10 mods), Juan David (6 mods), Jhon Eyder (6 mods) y Esteban Escobar (5 mods).
    </div>
  </div>

  <div class="text-box no-break">
    <h4>Cálculo Proporcional de Metas de Ingeniería</h4>
    <p>
      La Dirección de Aplicativos distribuye la meta de 25 módulos mensuales entre los ingenieros de software ponderando los sistemas activos asignados a cada uno:
    </p>
    <ul style="margin-left: 18px; font-size: 8pt; color: #334155; line-height: 1.5;">
      <li><strong>Jose Guzman (10 Mods/Mes &middot; 40% de cuota):</strong> Lidera 3 sistemas (Geo Ubicación Talleres, Oficina de Aplicativos y Manufactura de Colchas).</li>
      <li><strong>Juan David (6 Mods/Mes &middot; 24% de cuota):</strong> Lidera el sistema Control de Calidad AQL (auditoría en planta de corte y confección).</li>
      <li><strong>Jhon Eyder - Mocho (6 Mods/Mes &middot; 24% de cuota):</strong> Lidera el aplicativo de Tintorería Industrial y control de procesos químicos.</li>
      <li><strong>Esteban Escobar (5 Mods/Mes &middot; 20% de cuota):</strong> Lidera el aplicativo Torre de Control y trazabilidad logística.</li>
    </ul>
  </div>

  <!-- FIGURA 1.4 -->
  <div class="figure-flat-card page-break">
    <div class="figure-flat-header">
      <span class="figure-flat-title">Figura 1.4 &middot; Portafolio Central de Aplicativos y Estado del Ciclo de Vida</span>
      <span class="figure-flat-badge">Dashboard &middot; Portafolio General</span>
    </div>
    <div class="figure-img-frame">
      <img src="assets/manual/pdf_assets/dashboard_admin_table.jpg" alt="Dashboard Admin Table">
    </div>
    <div class="figure-flat-caption">
      <strong>Figura 1.4:</strong> Matriz consolidada de los 7 sistemas industriales de STF GROUP con líder responsable, fase SDLC actual, barra de progreso ponderado y accesos directos.
    </div>
  </div>

  <div class="text-box no-break">
    <h4>Inventario Oficial de los 7 Sistemas Industriales de STF GROUP</h4>
    <table class="flat-table">
      <thead>
        <tr>
          <th>Aplicativo / Sistema</th>
          <th>Líder Responsable</th>
          <th>Fase SDLC Actual</th>
          <th>Progreso</th>
          <th>Área de Impacto en Planta</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>Torre de Control</strong></td>
          <td>Esteban Escobar</td>
          <td><span class="status-badge status-blue">Backend &amp; Lógica</span></td>
          <td><strong>25%</strong></td>
          <td>Supervisión de despachos, logística y satélites.</td>
        </tr>
        <tr>
          <td><strong>Laboratorio Textil</strong></td>
          <td>Edwin Diaz</td>
          <td><span class="status-badge status-yellow">Levantamiento</span></td>
          <td><strong>5%</strong></td>
          <td>Control de pruebas físicas, encogimiento y solidez.</td>
        </tr>
        <tr>
          <td><strong>Geo Ubicación Talleres Satélites</strong></td>
          <td>Jose Guzman</td>
          <td><span class="status-badge status-yellow">Levantamiento</span></td>
          <td><strong>10%</strong></td>
          <td>Georreferenciación de satélites externos de confección.</td>
        </tr>
        <tr>
          <td><strong>Oficina de Aplicativos</strong></td>
          <td>Jose Guzman</td>
          <td><span class="status-badge status-green">Producción (Oficial)</span></td>
          <td><strong>100%</strong></td>
          <td>Consola maestra de supervisión de ingeniería STF.</td>
        </tr>
        <tr>
          <td><strong>Control de Calidad AQL</strong></td>
          <td>Juan David</td>
          <td><span class="status-badge status-blue">Pruebas QA &amp; UAT</span></td>
          <td><strong>80%</strong></td>
          <td>Muestreo estadístico militar de calidad en corte.</td>
        </tr>
        <tr>
          <td><strong>Tintorería Industrial</strong></td>
          <td>Jhon Eyder (Mocho)</td>
          <td><span class="status-badge status-blue">Frontend &amp; UI</span></td>
          <td><strong>75%</strong></td>
          <td>Dosificación de colorantes, recetas y tinas textiles.</td>
        </tr>
        <tr>
          <td><strong>Manufactura de Colchas</strong></td>
          <td>Jose Guzman</td>
          <td><span class="status-badge status-green">Salida a Producción</span></td>
          <td><strong>98%</strong></td>
          <td>Programación de telares y confección de acolchados.</td>
        </tr>
      </tbody>
    </table>
  </div>

  <!-- SECCIÓN 2: APLICATIVOS & CICLO DE VIDA SDLC -->
  <div class="page-break"></div>
  <div class="doc-page-header">
    <div class="brand-left">
      <img src="assets/stf-group-logo-black.png" alt="STF GROUP" class="brand-logo-img">
      <span class="brand-text">Manual de Operaciones &middot; Oficina de Aplicativos</span>
    </div>
    <div class="doc-meta-right">Sección 2: Aplicativos &middot; STF GROUP S.A.</div>
  </div>

  <div class="section-title-banner">
    <h2><span class="num-tag">2</span> Aplicativos &amp; Ciclo de Vida SDLC (6 Fases)</h2>
    <span class="subtag">Estándar de Ingeniería Ponderada &middot; Calidad Auditada</span>
  </div>

  <div class="text-box">
    <h4>El Estándar Oficial de 6 Fases SDLC de STF GROUP</h4>
    <p>
      Todo desarrollo tecnológico en la organización debe cumplir obligatoriamente con el ciclo de vida de 6 etapas. El avance total se calcula automáticamente sumando el peso porcentual de cada fase aprobada formalmente por el Administrador:
    </p>
    <table class="flat-table">
      <thead>
        <tr>
          <th>Fase</th>
          <th>Etapa Oficial</th>
          <th style="width: 12%;">Ponderación</th>
          <th>Entregables Técnicos Obligatorios</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>Fase 1</strong></td>
          <td>Levantamiento &amp; Requisitos</td>
          <td><strong>10 %</strong></td>
          <td>Historias de usuario documentadas, alcance técnico acordado con líderes de planta y criterios de aceptación.</td>
        </tr>
        <tr>
          <td><strong>Fase 2</strong></td>
          <td>Arquitectura &amp; Diseño UI/UX</td>
          <td><strong>15 %</strong></td>
          <td>Diagrama de base de datos, flujos de trabajo validados y prototipos interactivos en Figma.</td>
        </tr>
        <tr>
          <td><strong>Fase 3</strong></td>
          <td>Desarrollo Backend &amp; Lógica Core</td>
          <td><strong>30 %</strong></td>
          <td>Modelado de datos, APIs RESTful, reglas de negocio, validaciones y conexión con servidores.</td>
        </tr>
        <tr>
          <td><strong>Fase 4</strong></td>
          <td>Frontend &amp; Integración de Interfaces</td>
          <td><strong>25 %</strong></td>
          <td>Pantallas conectadas, interacción en planta/oficina, validaciones reactivas y diseño responsive.</td>
        </tr>
        <tr>
          <td><strong>Fase 5</strong></td>
          <td>Pruebas QA, Seguridad &amp; UAT</td>
          <td><strong>15 %</strong></td>
          <td>Pruebas de funcionalidad, corrección de incidencias y validación directa con operarios de planta.</td>
        </tr>
        <tr>
          <td><strong>Fase 6</strong></td>
          <td>Despliegue &amp; Salida a Producción</td>
          <td><strong>5 %</strong></td>
          <td>Pase a producción, capacitación operativa a usuarios y monitoreo técnico inicial en vivo.</td>
        </tr>
      </tbody>
    </table>
  </div>

  <!-- FIGURA 2.1 -->
  <div class="figure-flat-card no-break">
    <div class="figure-flat-header">
      <span class="figure-flat-title">Figura 2.1 &middot; Acordeón Desplegado del Portafolio (Fase 1: Levantamiento)</span>
      <span class="figure-flat-badge">Aplicativos &middot; Acordeón Modular</span>
    </div>
    <div class="figure-img-frame">
      <img src="assets/manual/pdf_assets/aplicativos_admin_etapa1.jpg" alt="Aplicativos Admin Etapa 1">
    </div>
    <div class="figure-flat-caption">
      <strong>Figura 2.1:</strong> Vista expandida de Torre de Control mostrando la tarjeta de Fase 1 con el 10% ponderado, entregables requeridos y botón de auditoría técnica directa.
    </div>
  </div>

  <div class="steps-flat-grid">
    <div class="step-flat-item">
      <div class="step-flat-num">01</div>
      <div class="step-flat-body">
        <h5>Despliegue de Acordeones por Software</h5>
        <p>Al hacer clic en cualquier aplicativo del portafolio se despliegan sus 6 etapas con código de color. Si una fase no ha sido completada, se indica como <em>'Pendiente'</em> y no suma puntaje al porcentaje ponderado.</p>
      </div>
    </div>
    <div class="step-flat-item">
      <div class="step-flat-num">02</div>
      <div class="step-flat-body">
        <h5>Checklist de Requisitos de Levantamiento</h5>
        <p>La Fase 1 exige adjuntar el alcance técnico acordado con los coordinadores de planta textil. Incluye el botón azul <strong>'Auditar Fase'</strong> exclusivo de la Dirección de Aplicativos para certificar el paso.</p>
      </div>
    </div>
  </div>

  <!-- FIGURA 2.2 -->
  <div class="figure-flat-card page-break">
    <div class="figure-flat-header">
      <span class="figure-flat-title">Figura 2.2 &middot; Modal de Auditoría y Certificación de Fases SDLC</span>
      <span class="figure-flat-badge">Aplicativos &middot; Certificación de Calidad</span>
    </div>
    <div class="figure-img-frame">
      <img src="assets/manual/pdf_assets/aplicativos_admin_modal_fases.jpg" alt="Aplicativos Modal Fases">
    </div>
    <div class="figure-flat-caption">
      <strong>Figura 2.2:</strong> Modal interactivo de auditoría técnica exclusivo del Super Administrador para calificar entregables, aprobar formalmente el paso de etapa y emitir observaciones.
    </div>
  </div>

  <div class="steps-flat-grid">
    <div class="step-flat-item">
      <div class="step-flat-num">03</div>
      <div class="step-flat-body">
        <h5>Inspección de Entregables de Ingeniería</h5>
        <p>El Administrador valida que los diagramas de arquitectura, contratos de datos y casos de uso cumplan con los estándares corporativos STF. No es posible certificar una fase sin haber superado las anteriores.</p>
      </div>
    </div>
    <div class="step-flat-item">
      <div class="step-flat-num">04</div>
      <div class="step-flat-body">
        <h5>Aprobación Formal &amp; Sincronización Inmediata</h5>
        <p>Al pulsar <em>'Aprobar y Certificar Fase'</em>, el porcentaje del sistema se actualiza automáticamente sumando el peso de la etapa, reflejándose en Google Sheets y en los velocímetros del Dashboard.</p>
      </div>
    </div>
  </div>

  <!-- FIGURA 2.3 -->
  <div class="figure-flat-card no-break">
    <div class="figure-flat-header">
      <span class="figure-flat-title">Figura 2.3 &middot; Supervisión de Etapas 2 y 3: Lógica Core y Frontend</span>
      <span class="figure-flat-badge">Aplicativos &middot; Desarrollo Avanzado</span>
    </div>
    <div class="figure-img-frame">
      <img src="assets/manual/pdf_assets/aplicativos_admin_etapas2_3.jpg" alt="Aplicativos Admin Etapas 2 y 3">
    </div>
    <div class="figure-flat-caption">
      <strong>Figura 2.3:</strong> Inspección de las fases centrales de construcción: Lógica Core (Backend 30%) y Frontend (25%), acumulando el 55% del esfuerzo técnico total del proyecto.
    </div>
  </div>

  <!-- SECCIÓN 3: TAREAS & ASIGNACIONES OPERATIVAS -->
  <div class="page-break"></div>
  <div class="doc-page-header">
    <div class="brand-left">
      <img src="assets/stf-group-logo-black.png" alt="STF GROUP" class="brand-logo-img">
      <span class="brand-text">Manual de Operaciones &middot; Oficina de Aplicativos</span>
    </div>
    <div class="doc-meta-right">Sección 3: Tareas &middot; STF GROUP S.A.</div>
  </div>

  <div class="section-title-banner">
    <h2><span class="num-tag">3</span> Tareas &amp; Asignaciones Operativas</h2>
    <span class="subtag">Supervisión en Vivo &middot; Carpetas de Desarrolladores &middot; Control SLA</span>
  </div>

  <!-- FIGURA 3.1 -->
  <div class="figure-flat-card">
    <div class="figure-flat-header">
      <span class="figure-flat-title">Figura 3.1 &middot; Vista Consolidada de Carpetas de Desarrolladores</span>
      <span class="figure-flat-badge">Tareas &middot; Carpetas de Equipo</span>
    </div>
    <div class="figure-img-frame">
      <img src="assets/manual/pdf_assets/tareas_admin_carpetas.jpg" alt="Tareas Admin Carpetas">
    </div>
    <div class="figure-flat-caption">
      <strong>Figura 3.1:</strong> Vista agrupada en 5 carpetas por programador: Jose Guzman (0 asignadas), Juan David (3 asignadas &middot; 3 vencidas), Esteban Escobar (2 asignadas &middot; 2 vencidas), Jhon Eyder (2 asignadas &middot; 2 vencidas) y Edwin Diaz (0 asignadas).
    </div>
  </div>

  <div class="steps-flat-grid">
    <div class="step-flat-item">
      <div class="step-flat-num">01</div>
      <div class="step-flat-body">
        <h5>Jerarquía Organizada por Ingeniero</h5>
        <p>Cada desarrollador cuenta con su propia carpeta plegable con fotografía de perfil, rol y contadores automáticos de tareas activas, porcentaje de cumplimiento y advertencias de vencimiento en color rojo.</p>
      </div>
    </div>
    <div class="step-flat-item">
      <div class="step-flat-num">02</div>
      <div class="step-flat-body">
        <h5>Botones de Despliegue Masivo</h5>
        <p>En el extremo superior derecho se encuentran los botones <strong>'Expandir Todo'</strong> y <strong>'Colapsar Todo'</strong> para auditar en un solo vistazo toda la carga de trabajo semanal del departamento de software.</p>
      </div>
    </div>
  </div>

  <div class="text-box no-break">
    <h4>Semáforo Oficial de Estado y Control Dinámico de Tiempos</h4>
    <p>
      El sistema ejecuta un cálculo automático en tiempo real comparando la fecha de asignación, la fecha límite fijada (deadline) y el avance reportado:
    </p>
    <div class="steps-flat-grid">
      <div class="step-flat-item">
        <div class="step-flat-num" style="background: #f59e0b;">AM</div>
        <div class="step-flat-body">
          <h5>Amarillo &mdash; Asignada / En Proceso</h5>
          <p>La tarea se encuentra dentro de los plazos hábiles fijados y el tiempo transcurrido no supera el umbral de riesgo.</p>
        </div>
      </div>
      <div class="step-flat-item">
        <div class="step-flat-num" style="background: #10b981;">VE</div>
        <div class="step-flat-body">
          <h5>Verde &mdash; Auditada / Cumplida</h5>
          <p>La entrega técnica fue verificada y certificada con 100% de cumplimiento por la Dirección de Aplicativos.</p>
        </div>
      </div>
      <div class="step-flat-item">
        <div class="step-flat-num" style="background: #ef4444;">RO</div>
        <div class="step-flat-body">
          <h5>Rojo &mdash; En Riesgo / Vencida</h5>
          <p>La fecha de entrega ha caducado sin completarse el requerimiento, activando alertas automáticas por correo (MailApp).</p>
        </div>
      </div>
      <div class="step-flat-item">
        <div class="step-flat-num" style="background: #6366f1;">AU</div>
        <div class="step-flat-body">
          <h5>Auditoría Técnica Directa</h5>
          <p>El Administrador puede recalificar, modificar la fecha de entrega, cambiar de desarrollador o cerrar la asignación.</p>
        </div>
      </div>
    </div>
  </div>

  <!-- FIGURA 3.2 -->
  <div class="figure-flat-card page-break">
    <div class="figure-flat-header">
      <span class="figure-flat-title">Figura 3.2 &middot; Despliegue de Asignaciones y Control Dinámico de Tiempos</span>
      <span class="figure-flat-badge">Tareas &middot; Tareas Expandidas</span>
    </div>
    <div class="figure-img-frame">
      <img src="assets/manual/pdf_assets/tareas_admin_desplegada.jpg" alt="Tareas Admin Desplegadas">
    </div>
    <div class="figure-flat-caption">
      <strong>Figura 3.2:</strong> Despliegue granular de la carpeta de Juan David (Desarrollador) mostrando 3 tareas asignadas con semáforo rojo por caducidad de fecha límite en el aplicativo Control de Calidad AQL.
    </div>
  </div>

  <!-- SECCIÓN 4: CRONOGRAMA & CALENDARIO DE ENTREGAS -->
  <div class="page-break"></div>
  <div class="doc-page-header">
    <div class="brand-left">
      <img src="assets/stf-group-logo-black.png" alt="STF GROUP" class="brand-logo-img">
      <span class="brand-text">Manual de Operaciones &middot; Oficina de Aplicativos</span>
    </div>
    <div class="doc-meta-right">Sección 4: Calendario &middot; STF GROUP S.A.</div>
  </div>

  <div class="section-title-banner">
    <h2><span class="num-tag">4</span> Cronograma &amp; Calendario de Entregas</h2>
    <span class="subtag">Jornada Oficial STF (Lun-Sáb 6am-1pm &middot; 7h/día) &middot; Planificación Temporal</span>
  </div>

  <div class="text-box">
    <h4>Parámetros de la Jornada Laboral Oficial de STF GROUP</h4>
    <p>
      El calendario interactivo de la plataforma fue construido respetando con exactitud la jornada de trabajo de planta:
    </p>
    <ul style="margin-left: 18px; font-size: 8pt; color: #334155; line-height: 1.5;">
      <li><strong>Horario Oficial:</strong> Lunes a Sábado de 6:00 AM a 1:00 PM (Turno matutino continuo de 7 horas hábiles de ingeniería).</li>
      <li><strong>Días de Descanso:</strong> Domingos no laborables (marcados con patrón gris diagonal en la cuadrícula).</li>
      <li><strong>Festivos Nacionales:</strong> Sombreados en rojo con franjas oblicuas distintivas (sin cómputo de horas hábiles).</li>
      <li><strong>Día Actual en Vivo:</strong> Enmarcado con borde dorado reflectante y etiqueta dorada superior.</li>
      <li><strong>Compromisos y Entregas:</strong> Resaltados con contorno verde esmeralda y badges detallados de horario.</li>
    </ul>
  </div>

  <!-- FIGURA 4.1 -->
  <div class="figure-flat-card no-break">
    <div class="figure-flat-header">
      <span class="figure-flat-title">Figura 4.1 &middot; Vista Mensual Interactiva con Jornada Laboral STF</span>
      <span class="figure-flat-badge">Calendario &middot; Vista Mes</span>
    </div>
    <div class="figure-img-frame">
      <img src="assets/manual/pdf_assets/calendario_admin_mes.jpg" alt="Calendario Admin Mes">
    </div>
    <div class="figure-flat-caption">
      <strong>Figura 4.1:</strong> Malla mensual de Noviembre 2026: festivos nacionales (2 y 16 de noviembre) sombreados en rojo, domingos de descanso en gris y día activo (28 de noviembre) enmarcado en amarillo dorado.
    </div>
  </div>

  <!-- FIGURA 4.2 -->
  <div class="figure-flat-card page-break">
    <div class="figure-flat-header">
      <span class="figure-flat-title">Figura 4.2 &middot; Vista Semanal de Compromisos y Franjas Horarias</span>
      <span class="figure-flat-badge">Calendario &middot; Vista Semana</span>
    </div>
    <div class="figure-img-frame">
      <img src="assets/manual/pdf_assets/calendario_admin_semana.jpg" alt="Calendario Admin Semana">
    </div>
    <div class="figure-flat-caption">
      <strong>Figura 4.2:</strong> Vista semanal horizontal con la distribución de compromisos técnicos agendados estrictamente entre las 6:00 AM y la 1:00 PM para cada programador.
    </div>
  </div>

  <!-- FIGURAS 4.3 Y 4.4 -->
  <div class="figure-flat-card no-break">
    <div class="figure-flat-header">
      <span class="figure-flat-title">Figura 4.3 &middot; Vista Diaria de Operación y Agenda Puntual</span>
      <span class="figure-flat-badge">Calendario &middot; Vista Día</span>
    </div>
    <div class="figure-img-frame">
      <img src="assets/manual/pdf_assets/calendario_admin_dia.jpg" alt="Calendario Admin Día">
    </div>
    <div class="figure-flat-caption">
      <strong>Figura 4.3:</strong> Inspección puntual de la jornada diaria seleccionada (28 de noviembre), mostrando disponibilidad del equipo de ingenieros.
    </div>
  </div>

  <div class="figure-flat-card page-break">
    <div class="figure-flat-header">
      <span class="figure-flat-title">Figura 4.4 &middot; Modal de Creación e Inspección de Tareas en Calendario</span>
      <span class="figure-flat-badge">Calendario &middot; Gestión de Eventos</span>
    </div>
    <div class="figure-img-frame">
      <img src="assets/manual/pdf_assets/calendario_admin_modal_tarea.jpg" alt="Calendario Modal Tarea">
    </div>
    <div class="figure-flat-caption">
      <strong>Figura 4.4:</strong> Modal para agendar nuevos compromisos técnicos directamente desde la cuadrícula del calendario con reprogramación por arrastre (drag-and-drop).
    </div>
  </div>

  <!-- SECCIÓN 5: EQUIPO DE DESARROLLO & PERFILES -->
  <div class="page-break"></div>
  <div class="doc-page-header">
    <div class="brand-left">
      <img src="assets/stf-group-logo-black.png" alt="STF GROUP" class="brand-logo-img">
      <span class="brand-text">Manual de Operaciones &middot; Oficina de Aplicativos</span>
    </div>
    <div class="doc-meta-right">Sección 5: Equipo de Desarrollo &middot; STF GROUP S.A.</div>
  </div>

  <div class="section-title-banner">
    <h2><span class="num-tag">5</span> Equipo de Desarrollo &amp; Perfiles</h2>
    <span class="subtag">Directorio de Talento &middot; Sincronización Hoja USUARIOS &middot; Avatares</span>
  </div>

  <!-- FIGURA 5.1 -->
  <div class="figure-flat-card">
    <div class="figure-flat-header">
      <span class="figure-flat-title">Figura 5.1 &middot; Directorio General de Desarrolladores y KPIs Consolidados</span>
      <span class="figure-flat-badge">Equipo &middot; Directorio General</span>
    </div>
    <div class="figure-img-frame">
      <img src="assets/manual/pdf_assets/desarrolladores.jpg" alt="Directorio de Equipo">
    </div>
    <div class="figure-flat-caption">
      <strong>Figura 5.1:</strong> Directorio consolidado de la Oficina de Aplicativos: las 4 métricas superiores (5 Programadores, 91.8% Cumplimiento, 92.8% Calidad QA, 8.4 Tareas/Sem) y listado oficial sincronizado con Google Sheets.
    </div>
  </div>

  <div class="steps-flat-grid">
    <div class="step-flat-item">
      <div class="step-flat-num">01</div>
      <div class="step-flat-body">
        <h5>Los 4 Indicadores Consolidados de Ingeniería</h5>
        <p>Miden el rendimiento conjunto de toda la oficina de desarrollo:</p>
        <ul>
          <li><strong>Programadores Activos:</strong> 5 Ingenieros asignados al 100% de su capacidad técnica.</li>
          <li><strong>Cumplimiento a Tiempo:</strong> 91.8% (+3.4% de mejora frente al período anterior).</li>
          <li><strong>Índice de Calidad QA:</strong> 92.8% de entregas aprobadas sin fallas críticas en planta.</li>
          <li><strong>Velocidad Promedio:</strong> 8.4 Tareas semanales con cadencia de entrega continua.</li>
        </ul>
      </div>
    </div>
    <div class="step-flat-item">
      <div class="step-flat-num">02</div>
      <div class="step-flat-body">
        <h5>Sincronización en Vivo con Google Sheets</h5>
        <p>El indicador verde <code>● Hoja Sheets: Usuarios (Sincronizado)</code> certifica que los nombres, correos electrónicos corporativos, usuarios (@username) y roles provienen directamente de la hoja maestra <code>USUARIOS</code> sin discrepancias locales.</p>
      </div>
    </div>
  </div>

  <div class="text-box no-break">
    <h4>Nómina Oficial de Ingenieros de la Oficina de Aplicativos &mdash; STF GROUP</h4>
    <table class="flat-table">
      <thead>
        <tr>
          <th>Ingeniero / Programador</th>
          <th>Usuario del Sistema</th>
          <th>Correo Corporativo</th>
          <th>Rol Oficial</th>
          <th>Sistemas a Cargo</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>Jose Guzman</strong></td>
          <td><span class="code-chip">@jose@guzman</span></td>
          <td>joseoneiber711@gmail.com</td>
          <td><span class="status-badge status-blue">Desarrollador</span></td>
          <td>3 Sistemas (Geo Ubicación, Oficina Aplicativos, Colchas)</td>
        </tr>
        <tr>
          <td><strong>Juan David</strong></td>
          <td><span class="code-chip">@juan@david</span></td>
          <td>juan.david@studiof.com.co</td>
          <td><span class="status-badge status-blue">Desarrollador</span></td>
          <td>1 Sistema (Control de Calidad AQL)</td>
        </tr>
        <tr>
          <td><strong>Esteban Escobar</strong></td>
          <td><span class="code-chip">@esteban@escobar</span></td>
          <td>esteban.escobar@studiof.com.co</td>
          <td><span class="status-badge status-blue">Desarrollador</span></td>
          <td>1 Sistema (Torre de Control)</td>
        </tr>
        <tr>
          <td><strong>Jhon Eyder (Mocho)</strong></td>
          <td><span class="code-chip">@jhon@eyder</span></td>
          <td>jhon.eyder@studiof.com.co</td>
          <td><span class="status-badge status-blue">Desarrollador</span></td>
          <td>1 Sistema (Tintorería Industrial)</td>
        </tr>
        <tr>
          <td><strong>Edwin Diaz</strong></td>
          <td><span class="code-chip">@ediaz</span></td>
          <td>edwin.diaz@studiof.com.co</td>
          <td><span class="status-badge status-green">Super Admin &middot; Dirección</span></td>
          <td>1 Sistema (Laboratorio Textil) &middot; Dirección General</td>
        </tr>
      </tbody>
    </table>
  </div>

  <!-- FIGURA 5.2 -->
  <div class="figure-flat-card page-break">
    <div class="figure-flat-header">
      <span class="figure-flat-title">Figura 5.2 &middot; Modal de Actualización de Fotografía de Perfil (Vista Administrador)</span>
      <span class="figure-flat-badge">Equipo &middot; Gestión de Avatar</span>
    </div>
    <div class="figure-img-frame">
      <img src="assets/manual/pdf_assets/equipo_admin_modal_foto.jpg" alt="Equipo Modal Foto Admin">
    </div>
    <div class="figure-flat-caption">
      <strong>Figura 5.2:</strong> Modal interactivo de personalización de foto de perfil para el Administrador (Edwin Diaz &middot; Admin &amp; Desarrollo): vista previa en tiempo real, carga directa de archivos (JPG, PNG, WEBP, GIF), enlace web con botón Probar y selección de avatares oficiales.
    </div>
  </div>

  <div class="steps-flat-grid">
    <div class="step-flat-item">
      <div class="step-flat-num">03</div>
      <div class="step-flat-body">
        <h5>Apertura del Modal de Foto</h5>
        <p>El usuario pulsa el botón <strong>'📷 Cambiar Mi Foto'</strong> en su propia tarjeta del directorio o hace clic directamente sobre su avatar en la esquina superior derecha de la barra principal.</p>
      </div>
    </div>
    <div class="step-flat-item">
      <div class="step-flat-num">04</div>
      <div class="step-flat-body">
        <h5>Los 3 Métodos de Asignación de Fotografía</h5>
        <p>Total flexibilidad para el usuario:</p>
        <ul>
          <li><strong>1. Arrastre / Carga Local:</strong> Admite JPG, PNG, WEBP con auto-recorte cuadrado circular automático.</li>
          <li><strong>2. Enlace Directo URL:</strong> Permite ingresar una dirección web y presionar <em>'Probar'</em>.</li>
          <li><strong>3. Avatares Oficiales:</strong> Galería de 5 avatares predeterminados listos para asignar en un clic.</li>
        </ul>
      </div>
    </div>
  </div>

  <!-- SECCIÓN 6: MÉTRICAS DE CALIDAD, QA & AQL -->
  <div class="page-break"></div>
  <div class="doc-page-header">
    <div class="brand-left">
      <img src="assets/stf-group-logo-black.png" alt="STF GROUP" class="brand-logo-img">
      <span class="brand-text">Manual de Operaciones &middot; Oficina de Aplicativos</span>
    </div>
    <div class="doc-meta-right">Sección 6: Métricas QA &middot; STF GROUP S.A.</div>
  </div>

  <div class="section-title-banner">
    <h2><span class="num-tag">6</span> Métricas de Calidad, QA &amp; Analítica Industrial</h2>
    <span class="subtag">Auditoría AQL &middot; Control de Defectos &middot; Balanceo de Capacidad</span>
  </div>

  <!-- FIGURA 6.1 -->
  <div class="figure-flat-card">
    <div class="figure-flat-header">
      <span class="figure-flat-title">Figura 6.1 &middot; Panel Ejecutivo de Calidad, Macro-KPIs y Cuadrantes Analíticos Superiores</span>
      <span class="figure-flat-badge">Métricas &middot; KPIs en Vivo</span>
    </div>
    <div class="figure-img-frame">
      <img src="assets/manual/pdf_assets/metricas_admin_kpis.jpg" alt="Métricas Admin KPIs">
    </div>
    <div class="figure-flat-caption">
      <strong>Figura 6.1:</strong> Consolidado global de la compañía: selector de filtro de equipo (Todo el Equipo &middot; Consolidado STF), las 4 tarjetas maestras (7 Sistemas, 56.0% Avance, 85 Incidencias QA con 79% subsanadas, 94% Eficiencia SLA) y los dos primeros cuadrantes analíticos.
    </div>
  </div>

  <div class="steps-flat-grid">
    <div class="step-flat-item">
      <div class="step-flat-num">01</div>
      <div class="step-flat-body">
        <h5>Selector de Filtro de Equipo</h5>
        <p>En el encabezado se ubica el selector <strong>'Todo el Equipo (Consolidado STF) ▾'</strong>. Permite auditar las métricas de toda la planta o filtrar por un ingeniero individual (<em>Jose, Juan, Esteban, Jhon, Edwin</em>) para evaluar su aporte técnico.</p>
      </div>
    </div>
    <div class="step-flat-item">
      <div class="step-flat-num">02</div>
      <div class="step-flat-body">
        <h5>Las 4 Tarjetas Maestras de Control</h5>
        <p>Indicadores clave calculados en vivo:</p>
        <ul>
          <li><strong>Sistemas Auditados (7):</strong> Totalidad de macro-sistemas bajo supervisión activa.</li>
          <li><strong>Avance Ponderado (56.0%):</strong> 1 sistema en Producción y 6 en curso.</li>
          <li><strong>Incidencias QA (85):</strong> 67 subsanadas (79% de efectividad).</li>
          <li><strong>Eficiencia SLA (94%):</strong> Cumplimiento estricto en tiempos fijados.</li>
        </ul>
      </div>
    </div>
  </div>

  <div class="text-box no-break">
    <h4>Cuadrante 1: Avance Ponderado por Marca / Categoría (Dona Central 56% Promedio)</h4>
    <p>Desglose exacto del progreso de cada desarrollo industrial en la organización:</p>
    <table class="flat-table">
      <thead>
        <tr>
          <th>Aplicativo</th>
          <th>Líder Técnico</th>
          <th>Avance Real</th>
          <th>Estado de Madurez Tecnológica</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td>Torre de Control</td>
          <td>Esteban Escobar</td>
          <td><strong>25 %</strong></td>
          <td>Lógica Core &amp; Despachos</td>
        </tr>
        <tr>
          <td>Laboratorio Textil</td>
          <td>Edwin Diaz</td>
          <td><strong>5 %</strong></td>
          <td>Levantamiento de Requisitos</td>
        </tr>
        <tr>
          <td>Geo Ubicación Talleres</td>
          <td>Jose Guzman</td>
          <td><strong>10 %</strong></td>
          <td>Diseño de Arquitectura y Mapas</td>
        </tr>
        <tr>
          <td>Oficina de Aplicativos</td>
          <td>Jose Guzman</td>
          <td><strong>100 %</strong></td>
          <td>Producción Oficial &middot; Operativo</td>
        </tr>
        <tr>
          <td>Control de Calidad AQL</td>
          <td>Juan David</td>
          <td><strong>80 %</strong></td>
          <td>Pruebas Piloto en Planta de Corte</td>
        </tr>
        <tr>
          <td>Tintorería Industrial</td>
          <td>Jhon Eyder (Mocho)</td>
          <td><strong>75 %</strong></td>
          <td>Frontend e Integración de Balanzas</td>
        </tr>
        <tr>
          <td>Manufactura de Colchas</td>
          <td>Jose Guzman</td>
          <td><strong>98 %</strong></td>
          <td>Certificación Final de Telares</td>
        </tr>
      </tbody>
    </table>
    <p style="font-size: 7.5pt; color: #475569; margin-top: 4px;">
      <strong>Cuadrante 2 &middot; Pruebas QA:</strong> Se registran 0 Bugs Críticos en Planta y un Dictamen de Auditoría AQL del <strong>98.5%</strong>, certificando la estabilidad de los despliegues.
    </p>
  </div>

  <!-- FIGURA 6.2 -->
  <div class="figure-flat-card page-break">
    <div class="figure-flat-header">
      <span class="figure-flat-title">Figura 6.2 &middot; Gráficas Analíticas Inferiores: Cobertura por Área y Balanceo de Equipo</span>
      <span class="figure-flat-badge">Métricas &middot; Gráficas Comparativas</span>
    </div>
    <div class="figure-img-frame">
      <img src="assets/manual/pdf_assets/metricas_admin_graficas.jpg" alt="Métricas Admin Gráficas">
    </div>
    <div class="figure-flat-caption">
      <strong>Figura 6.2:</strong> Panel inferior de Analítica: Cuadrante 3 (Cobertura de Digitalización por Área de Planta al 69%) y Cuadrante 4 (Balanceo de Capacidad &amp; Carga del Equipo con saturación real de cada ingeniero).
    </div>
  </div>

  <div class="steps-flat-grid">
    <div class="step-flat-item">
      <div class="step-flat-num">03</div>
      <div class="step-flat-body">
        <h5>Cuadrante 3 &mdash; Cobertura de Digitalización por Área (69%)</h5>
        <p>Mide la penetración del software en las instalaciones productivas:</p>
        <ul>
          <li><strong>Manufactura (Colchas):</strong> <code>100%</code> en Producción oficial.</li>
          <li><strong>Aseguramiento de Calidad:</strong> <code>100%</code> en Producción (Corte).</li>
          <li><strong>Torre de Control &amp; Aplicativos:</strong> <code>100%</code> en Producción.</li>
          <li><strong>Planta Textil (Tintorería):</strong> <code>100%</code> en Producción.</li>
          <li><strong>Logística &amp; Satélites:</strong> <code>10%</code> en etapa de Desarrollo.</li>
          <li><strong>Control Textil (Lab):</strong> <code>5%</code> en etapa de Desarrollo.</li>
        </ul>
      </div>
    </div>
    <div class="step-flat-item">
      <div class="step-flat-num">04</div>
      <div class="step-flat-body">
        <h5>Cuadrante 4 &mdash; Balanceo de Capacidad del Equipo</h5>
        <p>Benchmark oficial al 100% de saturación permitida:</p>
        <ul>
          <li><strong>Jose Guzman:</strong> <code>60% Asignado</code> &middot; 3 Sistemas (Carga Óptima).</li>
          <li><strong>Juan David:</strong> <code>45% Asignado</code> &middot; 3 Activas &middot; 1 Sistema (Carga Óptima).</li>
          <li><strong>Esteban Escobar:</strong> <code>30% Asignado</code> &middot; 2 Activas &middot; 1 Sistema (Carga Óptima).</li>
          <li><strong>Jhon Eyder:</strong> <code>30% Asignado</code> &middot; 2 Activas &middot; 1 Sistema (Carga Óptima).</li>
          <li><strong>Edwin Diaz:</strong> <code>20% Asignado</code> &middot; Capacidad Libre &middot; Supervisión.</li>
        </ul>
      </div>
    </div>
  </div>

  <!-- SECCIÓN 7: MESA DE AYUDA & SOPORTE TÉCNICO -->
  <div class="page-break"></div>
  <div class="doc-page-header">
    <div class="brand-left">
      <img src="assets/stf-group-logo-black.png" alt="STF GROUP" class="brand-logo-img">
      <span class="brand-text">Manual de Operaciones &middot; Oficina de Aplicativos</span>
    </div>
    <div class="doc-meta-right">Sección 7: Soporte Técnico &middot; STF GROUP S.A.</div>
  </div>

  <div class="section-title-banner">
    <h2><span class="num-tag">7</span> Mesa de Ayuda &amp; Soporte Técnico</h2>
    <span class="subtag">Telemetría en Vivo &middot; 7 Terminales Conectadas &middot; Auto-Enrutamiento</span>
  </div>

  <!-- FIGURA 7.1 -->
  <div class="figure-flat-card">
    <div class="figure-flat-header">
      <span class="figure-flat-title">Figura 7.1 &middot; Bandeja Global de Soporte, Telemetría de Planta y Dictamen de Solicitudes</span>
      <span class="figure-flat-badge">Soporte &middot; Bandeja de Tickets</span>
    </div>
    <div class="figure-img-frame">
      <img src="assets/manual/pdf_assets/soporte_admin_bandeja.jpg" alt="Soporte Admin Bandeja">
    </div>
    <div class="figure-flat-caption">
      <strong>Figura 7.1:</strong> Consolidado administrativo de soporte: telemetría en vivo (7 terminales conectadas, protocolo SLA activo, botón Dejar en 0), botón '+ Nueva Solicitud (Simular Planta)', las 4 tarjetas de estado (Total 7, Pendientes 1, Aceptadas 4, Rechazadas 2) y solicitud real STF-SUP-8271 auto-enrutada a Juan David.
    </div>
  </div>

  <div class="steps-flat-grid">
    <div class="step-flat-item">
      <div class="step-flat-num">01</div>
      <div class="step-flat-body">
        <h5>Cápsula de Telemetría en Vivo de Planta Textil</h5>
        <p>Ubicada en la franja superior oscura:</p>
        <ul>
          <li><strong>Enlace Planta Industrial STF:</strong> Conexión permanente con terminales de taller y líneas de costura.</li>
          <li><strong>7 Terminales Conectadas:</strong> Estaciones de trabajo industriales activas emitiendo datos.</li>
          <li><strong>Protocolo SLA Activo:</strong> Temporizador oficial de respuesta dentro de las 7h laborales.</li>
          <li><strong>Botón 'Sincronizar Planta':</strong> Actualiza de inmediato las solicitudes desde Google Sheets.</li>
          <li><strong>Botón 'Dejar en 0':</strong> Exclusivo del Administrador para resetear contadores de prueba.</li>
        </ul>
      </div>
    </div>
    <div class="step-flat-item">
      <div class="step-flat-num">02</div>
      <div class="step-flat-body">
        <h5>Simulación y Gestión de Tickets</h5>
        <p>Herramientas de control técnico:</p>
        <ul>
          <li><strong>Botón '+ Nueva Solicitud (Simular Planta)':</strong> Emite un ticket de prueba como si fuera un operario para validar el enrutamiento.</li>
          <li><strong>Tarjetas de Estado:</strong> 7 Registradas en bitácora, 1 Pendiente por dictamen, 4 Aceptadas en solución y 2 Rechazadas justificadas.</li>
          <li><strong>Pestaña 'Eliminadas':</strong> Exclusiva del Administrador para auditar registros descartados.</li>
        </ul>
      </div>
    </div>
  </div>

  <div class="text-box no-break">
    <h4>Caso Real Auditado en Planta &mdash; Ticket STF-SUP-8271</h4>
    <p>
      Muestra de la operación en tiempo real registrada en la consola de soporte:
    </p>
    <table class="flat-table">
      <thead>
        <tr>
          <th>Código de Ticket</th>
          <th>Módulo / Área</th>
          <th>Solicitante Oficial</th>
          <th>Novedad Reportada desde Planta</th>
          <th>Desarrollador Oficial</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>STF-SUP-8271</strong></td>
          <td><span class="status-badge status-blue">CALIDAD</span> &middot; Actualización</td>
          <td><strong>FRANCIA MOSQUERA</strong><br><span style="font-size: 7pt; color: #64748b;">calidadcort@gmail.com</span></td>
          <td><em>"PARA HACER LA SUGERENCIA DE CUANDO ESTEMOS HACIENDO UNA ALEATORIA Y QUE EN EL MUESTREO SALGA RECHAZADO, SE PUEDE QUE AUTOMÁTICAMENTE SE VAYA PARA LLENAR LOS DATOS PARA UNA NUEVA PRECARGA POR QUE CUANDO LE PONEMOS ALEATORIA Y FUE RECHAZADA SE FORMA EL PDF DE UNA."</em></td>
          <td><span class="status-badge status-green">Juan David</span><br><span style="font-size: 7pt; color: #166534;">Asignado a CALIDAD</span></td>
        </tr>
      </tbody>
    </table>
    <p style="font-size: 7.5pt; color: #475569; margin-top: 4px;">
      El administrador dispone de botones para <strong>Rechazar Solicitud</strong>, <strong>Aceptar Solicitud</strong> o <strong>Eliminar</strong>. Al aceptarse, el requerimiento se despacha directamente a la bandeja del ingeniero Juan David con notificación por correo corporativo.
    </p>
  </div>

  <!-- SECCIÓN 8: AJUSTES DEL SISTEMA & MOTOR CLOUD -->
  <div class="page-break"></div>
  <div class="doc-page-header">
    <div class="brand-left">
      <img src="assets/stf-group-logo-black.png" alt="STF GROUP" class="brand-logo-img">
      <span class="brand-text">Manual de Operaciones &middot; Oficina de Aplicativos</span>
    </div>
    <div class="doc-meta-right">Sección 8: Ajustes &middot; STF GROUP S.A.</div>
  </div>

  <div class="section-title-banner">
    <h2><span class="num-tag">8</span> Ajustes del Sistema &amp; Motor Cloud</h2>
    <span class="subtag">Gobernanza SDLC &middot; 5 Hojas Maestras de Sheets &middot; Bóveda JSON</span>
  </div>

  <!-- FIGURA 8.1 -->
  <div class="figure-flat-card">
    <div class="figure-flat-header">
      <span class="figure-flat-title">Figura 8.1 &middot; Gobernanza de Fases SDLC y Motor Cloud Google Sheets &amp; Correos</span>
      <span class="figure-flat-badge">Ajustes &middot; Gobernanza Cloud</span>
    </div>
    <div class="figure-img-frame">
      <img src="assets/manual/pdf_assets/ajustes_admin_gobernanza_sheets.jpg" alt="Ajustes Gobernanza Sheets">
    </div>
    <div class="figure-flat-caption">
      <strong>Figura 8.1:</strong> Panel superior de Ajustes: las 4 tarjetas de diagnóstico (Estándar SDLC 6 Fases 100%, Sincronización 5 Hojas Maestras, Benchmark 25 Mods/Mes, Alertas a 5 Días), Bloque 1 de Gobernanza de Fases y Bloque 2 de Motor Cloud.
    </div>
  </div>

  <div class="steps-flat-grid">
    <div class="step-flat-item">
      <div class="step-flat-num">01</div>
      <div class="step-flat-body">
        <h5>Las 4 Tarjetas de Diagnóstico del Entorno</h5>
        <p>Supervisión ejecutiva de los parámetros maestros:</p>
        <ul>
          <li><strong>Estándar SDLC Auditado:</strong> <code>6 Fases (100%)</code> con calidad mínima del 95% AQL.</li>
          <li><strong>Sincronización Cloud:</strong> <code>5 Hojas Maestras</code> activas con enlace bidireccional permanente.</li>
          <li><strong>Benchmark de Ingeniería:</strong> <code>25 Módulos / Mes</code> (Meta trimestral del 85% &middot; 8 Mods/Sem).</li>
          <li><strong>Motor Preventivo SLA &amp; Correos:</strong> <code>Alerta a 5 Días</code> con notificaciones MailApp y campana activa.</li>
        </ul>
      </div>
    </div>
    <div class="step-flat-item">
      <div class="step-flat-num">02</div>
      <div class="step-flat-body">
        <h5>Bloque 1 &mdash; Calibración de Ponderaciones SDLC</h5>
        <p>Permite a la Dirección de Aplicativos ajustar el peso de cada etapa:</p>
        <ul>
          <li><strong>1. Levantamiento &amp; Requisitos:</strong> <code>10 %</code>.</li>
          <li><strong>2. Arquitectura &amp; Diseño UI/UX:</strong> <code>15 %</code>.</li>
          <li><strong>3. Desarrollo Backend &amp; Lógica Core:</strong> <code>30 %</code>.</li>
          <li><strong>4. Frontend &amp; Integración:</strong> <code>25 %</code>.</li>
          <li><strong>5. Pruebas QA, Seguridad &amp; UAT:</strong> <code>15 %</code>.</li>
          <li><strong>6. Despliegue &amp; Producción:</strong> <code>5 %</code>.</li>
        </ul>
        <p>El indicador superior valida que la suma sea exactamente <strong>100%</strong> antes de pulsar <em>'Aplicar'</em>.</p>
      </div>
    </div>
  </div>

  <div class="text-box no-break">
    <h4>Bloque 2: Motor Cloud Google Sheets &mdash; Las 5 Hojas Maestras Relacionales</h4>
    <table class="flat-table">
      <thead>
        <tr>
          <th>Pestaña en Google Sheets</th>
          <th>Contenido de la Hoja</th>
          <th>Estado en Vivo</th>
          <th>Impacto Operativo</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>USUARIOS</strong></td>
          <td>Credenciales, roles, nombres, correos y contraseñas fijas.</td>
          <td><span class="status-badge status-green">Conectado</span></td>
          <td>Autenticación y directorio de ingenieros.</td>
        </tr>
        <tr>
          <td><strong>PORTAFOLIO_SISTEMAS</strong></td>
          <td>7 Sistemas activos, fases SDLC certificadas y líderes.</td>
          <td><span class="status-badge status-green">Conectado</span></td>
          <td>Alimenta las tablas del Dashboard y Aplicativos.</td>
        </tr>
        <tr>
          <td><strong>SISTEMAS_WEB</strong></td>
          <td>URLs oficiales, enlaces SharePoint y servidores.</td>
          <td><span class="status-badge status-green">Conectado</span></td>
          <td>Redirección directa a plataformas en planta.</td>
        </tr>
        <tr>
          <td><strong>CONTROL_TAREAS</strong></td>
          <td>Integraciones operativas, plazos, horas y estado SLA.</td>
          <td><span class="status-badge status-green">Conectado</span></td>
          <td>Alimenta las carpetas de tareas y calendario.</td>
        </tr>
        <tr>
          <td><strong>BITACORA_HISTORIAL</strong></td>
          <td>Registro cronológico de auditorías, calificaciones y tickets.</td>
          <td><span class="status-badge status-green">Conectado</span></td>
          <td>Trazabilidad inmutable para auditorías externas.</td>
        </tr>
      </tbody>
    </table>
    <p style="font-size: 7.5pt; color: #475569; margin-top: 4px;">
      Incluye switches para <strong>Notificaciones por Correo Corporativo (MailApp)</strong>, <strong>Sincronización Cloud Instantánea (Auto-Sync)</strong> y <strong>Alertas Preventivas en Campana de Supervisión</strong>.
    </p>
  </div>

  <!-- FIGURA 8.2 -->
  <div class="figure-flat-card page-break">
    <div class="figure-flat-header">
      <span class="figure-flat-title">Figura 8.2 &middot; Metas de Sprints, Cuotas de Ingeniería y Bóveda de Respaldo JSON</span>
      <span class="figure-flat-badge">Ajustes &middot; Metas &amp; Bóveda</span>
    </div>
    <div class="figure-img-frame">
      <img src="assets/manual/pdf_assets/ajustes_admin_metas_boveda.jpg" alt="Ajustes Metas Boveda">
    </div>
    <div class="figure-flat-caption">
      <strong>Figura 8.2:</strong> Panel inferior de Ajustes: Bloque 3 (Metas de Sprints, Cuota Mensual Proporcional por Desarrollador y botón Guardar Metas) y Bloque 4 (Bóveda de Respaldo JSON, Exportación a Excel CSV, Restablecimiento de Fábrica y selector de Modo Claro/Oscuro).
    </div>
  </div>

  <div class="steps-flat-grid">
    <div class="step-flat-item">
      <div class="step-flat-num">03</div>
      <div class="step-flat-body">
        <h5>Bloque 3 &mdash; Umbrales Cuantitativos de Sprints</h5>
        <p>Alimentan los velocímetros y gráficas del Dashboard:</p>
        <ul>
          <li><strong>Meta Mensual de Equipo:</strong> <code>25 Módulos / Mes</code>.</li>
          <li><strong>Meta Semanal (Sprint):</strong> <code>8 Módulos / Sem</code>.</li>
          <li><strong>Meta Global Trimestral (Q4):</strong> <code>85 % Avance Global</code>.</li>
          <li><strong>Alerta Preventiva SLA &amp; QA:</strong> <code>5 Días SLA</code> / <code>95 % QA Mín</code>.</li>
          <li><strong>Cuota Mensual Proporcional:</strong> Jose Guzman (10), Juan David (6), Jhon Eyder (6), Esteban Escobar (5).</li>
        </ul>
      </div>
    </div>
    <div class="step-flat-item">
      <div class="step-flat-num">04</div>
      <div class="step-flat-body">
        <h5>Bloque 4 &mdash; Bóveda de Respaldo &amp; Mantenimiento</h5>
        <p>Garantía de continuidad operativa:</p>
        <ul>
          <li><strong>Descargar Respaldo JSON:</strong> Genera un snapshot completo con todos los aplicativos, fases, tareas y usuarios.</li>
          <li><strong>Restaurar / Importar JSON:</strong> Restablece la base de datos completa en caso de contingencia.</li>
          <li><strong>Exportar Inventario a Excel (CSV):</strong> Descarga el archivo tabulado para gerencia y auditoría interna.</li>
          <li><strong>Restablecer Datos Oficiales:</strong> Limpia la caché local y re-descarga la base limpia desde Google Sheets.</li>
        </ul>
      </div>
    </div>
  </div>

  <!-- SECCIÓN 9: CREDENCIALES OFICIALES, SEGURIDAD & ROLES -->
  <div class="page-break"></div>
  <div class="doc-page-header">
    <div class="brand-left">
      <img src="assets/stf-group-logo-black.png" alt="STF GROUP" class="brand-logo-img">
      <span class="brand-text">Manual de Operaciones &middot; Oficina de Aplicativos</span>
    </div>
    <div class="doc-meta-right">Sección 9: Credenciales &middot; STF GROUP S.A.</div>
  </div>

  <div class="section-title-banner">
    <h2><span class="num-tag">9</span> Credenciales Oficiales, Seguridad &amp; Roles</h2>
    <span class="subtag">Matriz de Accesos RBAC &middot; Recuperación por Código OTP en Gmail</span>
  </div>

  <div class="text-box">
    <h4>Matriz Oficial de Permisos y Perfiles de Acceso</h4>
    <p>
      El sistema opera bajo un riguroso esquema de control de acceso basado en roles (RBAC) para preservar la integridad de los datos de planta y de los desarrollos:
    </p>
    <table class="flat-table">
      <thead>
        <tr>
          <th style="width: 25%;">Funcionalidad del Sistema</th>
          <th style="width: 37%;">Super Administrador (Oficina de Aplicativos)</th>
          <th style="width: 38%;">Desarrollador de Software</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>Crear &amp; Editar Aplicativos</strong></td>
          <td><span class="status-badge status-green">Acceso Total</span> Puede crear, renombrar, reasignar líderes y archivar proyectos.</td>
          <td><span class="status-badge status-yellow">Lectura</span> Solo visualiza la ficha técnica de los aplicativos que tiene a su cargo.</td>
        </tr>
        <tr>
          <td><strong>Certificar Fases SDLC</strong></td>
          <td><span class="status-badge status-green">Exclusivo</span> Aprueba formalmente el paso de etapa y emite la calificación porcentual.</td>
          <td><span class="status-badge status-red">Restringido</span> Carga entregables técnicos pero no puede autocalificar sus fases.</td>
        </tr>
        <tr>
          <td><strong>Asignar Tareas en Sprint</strong></td>
          <td><span class="status-badge status-green">Acceso Total</span> Asigna compromisos a cualquier ingeniero y fija deadlines en calendario.</td>
          <td><span class="status-badge status-blue">Gestión Propia</span> Actualiza el avance de sus tareas (En Proceso / Cumplida).</td>
        </tr>
        <tr>
          <td><strong>Bandeja de Soporte de Planta</strong></td>
          <td><span class="status-badge status-green">Bandeja Global</span> Reasigna tickets, acepta soluciones, rechaza o audita eliminadas.</td>
          <td><span class="status-badge status-blue">Bandeja Asignada</span> Resuelve las solicitudes técnicas remitidas a su aplicativo.</td>
        </tr>
        <tr>
          <td><strong>Ajustes del Sistema &amp; Cloud</strong></td>
          <td><span class="status-badge status-green">Exclusivo</span> Calibra ponderaciones, metas de sprint, switches y copias JSON.</td>
          <td><span class="status-badge status-red">Oculto</span> No tiene visibilidad del panel de ajustes globales ni descargas maestras.</td>
        </tr>
      </tbody>
    </table>
  </div>

  <div class="text-box no-break">
    <h4>Mecanismo de Seguridad y Recuperación de Contraseña Olvidada</h4>
    <p>
      Las contraseñas de todos los integrantes se encuentran resguardadas y no se pierden durante las sincronizaciones con Google Sheets. En caso de olvido de clave, la plataforma cuenta con un protocolo blindado de auto-recuperación vía correo corporativo mediante código OTP:
    </p>
    <div class="steps-flat-grid">
      <div class="step-flat-item">
        <div class="step-flat-num">01</div>
        <div class="step-flat-body">
          <h5>Solicitud de Código OTP</h5>
          <p>En la pantalla de inicio de sesión, el usuario hace clic en <em>"¿Olvidaste tu contraseña?"</em> e introduce su nombre de usuario o su correo corporativo STF.</p>
        </div>
      </div>
      <div class="step-flat-item">
        <div class="step-flat-num">02</div>
        <div class="step-flat-body">
          <h5>Despacho Automatizado por MailApp</h5>
          <p>El backend de Google Apps Script genera un token numérico aleatorio de 6 dígitos con vigencia temporal de 15 minutos y lo envía a su Gmail corporativo.</p>
        </div>
      </div>
      <div class="step-flat-item">
        <div class="step-flat-num">03</div>
        <div class="step-flat-body">
          <h5>Validación del Token Numérico</h5>
          <p>El usuario introduce el código recibido de 6 dígitos en el modal interactivo de la plataforma para verificar formalmente su identidad de ingeniero.</p>
        </div>
      </div>
      <div class="step-flat-item">
        <div class="step-flat-num">04</div>
        <div class="step-flat-body">
          <h5>Nueva Contraseña &amp; Sincronización</h5>
          <p>El usuario establece su nueva clave secreta, la cual se sincroniza de forma inmediata en la hoja maestra <code>USUARIOS</code> de Google Sheets y en la sesión local.</p>
        </div>
      </div>
    </div>
  </div>

  <div style="border-top: 1.5px solid #0f172a; padding-top: 10px; margin-top: 20px; display: flex; justify-content: space-between; font-size: 7.5pt; color: #64748b; page-break-inside: avoid;">
    <div>
      <strong>STF GROUP S.A.</strong> &middot; Documento Maestro Oficial de Ingeniería de Software y Operaciones
    </div>
    <div>
      Oficina de Aplicativos &middot; Dirección de Aplicativos &middot; Confecciones &amp; Planta Industrial &middot; Página Final
    </div>
  </div>

</body>
</html>
'''
