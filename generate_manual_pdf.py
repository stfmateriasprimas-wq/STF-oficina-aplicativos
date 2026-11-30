# -*- coding: utf-8 -*-
"""
STF GROUP · Compilador Oficial del Manual de Operaciones & Ingeniería en PDF (Edición Optimizada)
- Elimina espacios en blanco excesivos reduciendo paddings, márgenes y fijando max-height en imágenes.
- Reemplaza la imagen negra errónea de desarrolladores por la auténtica captura 4K de equipo_directorio.jpg.
- Asegura que cada bloque de trabajo (work-block) contenga su figura + su explicación técnica completa.
- Estilo plano (flat corporate) con membrete y logotipo oficial STF GROUP.
"""

import os
import subprocess
import shutil
import time

html_template = """<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Manual Oficial de Operaciones, Ingeniería & Gobernanza de Aplicativos · STF GROUP S.A.</title>
  <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&display=swap');

    @page {
      size: A4 portrait;
      margin: 10mm 12mm 10mm 12mm;
      @bottom-right {
        content: counter(page);
        font-family: 'Plus Jakarta Sans', sans-serif;
        font-size: 7.5pt;
        color: #64748b;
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
      font-size: 8.5pt;
      line-height: 1.42;
      color: #0f172a;
      background: #ffffff;
    }

    .page-break {
      page-break-before: always;
      break-before: page;
    }

    /* HEADER CORPORATIVO PLANO */
    .doc-page-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding-bottom: 6px;
      margin-bottom: 10px;
      border-bottom: 1.5px solid #0f172a;
    }

    .doc-page-header .brand-left {
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .doc-page-header .brand-logo-img {
      height: 18px;
      width: auto;
      display: block;
    }

    .doc-page-header .brand-text {
      font-size: 7pt;
      font-weight: 700;
      letter-spacing: 0.8px;
      text-transform: uppercase;
      color: #334155;
    }

    .doc-page-header .doc-meta-right {
      font-size: 7pt;
      font-weight: 600;
      color: #64748b;
      text-align: right;
    }

    /* PORTADA CORPORATIVA PLANA */
    .cover-container {
      min-height: 260mm;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      padding: 12mm 10mm;
      page-break-after: always;
      background: #ffffff;
      border: 1px solid #cbd5e1;
      border-radius: 6px;
    }

    .cover-top-brand {
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      border-bottom: 2px solid #0f172a;
      padding-bottom: 14px;
      margin-bottom: 20px;
    }

    .cover-logo-img {
      height: 48px;
      width: auto;
      display: block;
    }

    .cover-brand-subnames {
      text-align: right;
      font-size: 8pt;
      font-weight: 700;
      color: #334155;
      letter-spacing: 2px;
      text-transform: uppercase;
      margin-top: 4px;
    }

    .cover-content {
      flex: 1;
      display: flex;
      flex-direction: column;
      justify-content: center;
    }

    .cover-pill {
      display: inline-block;
      padding: 3px 10px;
      background: #f1f5f9;
      border: 1px solid #cbd5e1;
      border-radius: 4px;
      font-size: 7.5pt;
      font-weight: 800;
      color: #0f172a;
      letter-spacing: 1.2px;
      text-transform: uppercase;
      margin-bottom: 14px;
      width: fit-content;
    }

    .cover-main-title {
      font-size: 25pt;
      font-weight: 800;
      line-height: 1.15;
      color: #0f172a;
      letter-spacing: -0.5px;
      margin-bottom: 12px;
    }

    .cover-subtitle {
      font-size: 10pt;
      color: #334155;
      line-height: 1.5;
      max-width: 650px;
      margin-bottom: 24px;
    }

    .cover-kpi-bar {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 10px;
      margin-bottom: 24px;
    }

    .cover-kpi-box {
      border: 1px solid #e2e8f0;
      border-radius: 6px;
      padding: 10px;
      background: #f8fafc;
    }

    .cover-kpi-box .val {
      font-size: 15pt;
      font-weight: 800;
      color: #0f172a;
      line-height: 1;
      margin-bottom: 3px;
    }

    .cover-kpi-box .lbl {
      font-size: 7pt;
      font-weight: 700;
      color: #64748b;
      text-transform: uppercase;
    }

    .cover-footer-meta {
      border-top: 1.5px solid #cbd5e1;
      padding-top: 12px;
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 12px;
      font-size: 7.5pt;
      color: #475569;
    }

    .cover-footer-meta strong {
      color: #0f172a;
      display: block;
      font-size: 8pt;
      margin-bottom: 1px;
    }

    /* ENCABEZADOS DE SECCIÓN */
    .section-title-banner {
      background: #0f172a;
      color: #ffffff;
      padding: 8px 12px;
      border-radius: 5px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 10px;
      page-break-after: avoid;
    }

    .section-title-banner h2 {
      font-size: 11pt;
      font-weight: 800;
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .section-title-banner .num-tag {
      background: #ffffff;
      color: #0f172a;
      font-size: 8pt;
      font-weight: 800;
      padding: 1px 6px;
      border-radius: 3px;
    }

    .section-title-banner .subtag {
      font-size: 7pt;
      font-weight: 600;
      color: #cbd5e1;
      text-transform: uppercase;
    }

    /* BLOQUE DE TRABAJO COHESIVO (IMAGEN + EXPLICACIÓN + PASOS) */
    .work-block {
      border: 1px solid #cbd5e1;
      border-radius: 6px;
      background: #ffffff;
      padding: 8px 10px;
      margin-bottom: 10px;
      page-break-inside: avoid;
    }

    .work-block-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding-bottom: 4px;
      margin-bottom: 6px;
      border-bottom: 1px solid #f1f5f9;
    }

    .work-block-title {
      font-size: 8.5pt;
      font-weight: 800;
      color: #0f172a;
    }

    .work-block-badge {
      font-size: 6.5pt;
      font-weight: 700;
      padding: 1px 6px;
      border-radius: 3px;
      background: #f1f5f9;
      color: #1e293b;
      border: 1px solid #cbd5e1;
      text-transform: uppercase;
    }

    .work-img-frame {
      width: 100%;
      border-radius: 4px;
      overflow: hidden;
      border: 1px solid #e2e8f0;
      background: #f8fafc;
      margin-bottom: 6px;
      text-align: center;
    }

    .work-img-frame img {
      width: 100%;
      max-height: 250px;
      object-fit: contain;
      display: block;
      margin: 0 auto;
    }

    .work-caption {
      font-size: 7pt;
      color: #475569;
      line-height: 1.35;
      margin-bottom: 6px;
    }

    .work-caption strong {
      color: #0f172a;
    }

    /* GRID DE PASOS PLANOS DENTRO DEL BLOQUE */
    .steps-compact-grid {
      display: grid;
      grid-template-columns: repeat(2, 1fr);
      gap: 6px;
      margin-top: 4px;
    }

    .step-compact-card {
      border: 1px solid #e2e8f0;
      background: #f8fafc;
      border-radius: 4px;
      padding: 6px 8px;
      display: flex;
      gap: 6px;
    }

    .step-compact-num {
      width: 20px;
      height: 20px;
      border-radius: 3px;
      background: #0f172a;
      color: #ffffff;
      font-size: 7pt;
      font-weight: 800;
      display: flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }

    .step-compact-content h5 {
      font-size: 7.5pt;
      font-weight: 800;
      color: #0f172a;
      margin-bottom: 2px;
    }

    .step-compact-content p {
      font-size: 7pt;
      color: #334155;
      line-height: 1.35;
      margin-bottom: 2px;
    }

    .step-compact-content ul {
      margin-left: 12px;
      font-size: 6.8pt;
      color: #334155;
      line-height: 1.35;
    }

    /* TABLAS PLANAS */
    .flat-table {
      width: 100%;
      border-collapse: collapse;
      margin: 6px 0;
      font-size: 7.5pt;
    }

    .flat-table th {
      background: #f1f5f9;
      color: #0f172a;
      font-weight: 800;
      text-align: left;
      padding: 4px 6px;
      border: 1px solid #cbd5e1;
      text-transform: uppercase;
      font-size: 6.5pt;
    }

    .flat-table td {
      padding: 4px 6px;
      border: 1px solid #e2e8f0;
      color: #334155;
    }

    .flat-table tr:nth-child(even) td {
      background: #f8fafc;
    }

    .info-box {
      border: 1px solid #e2e8f0;
      background: #ffffff;
      border-radius: 5px;
      padding: 8px 10px;
      margin-bottom: 8px;
    }

    .info-box h4 {
      font-size: 8.5pt;
      font-weight: 800;
      color: #0f172a;
      margin-bottom: 4px;
    }

    .info-box p {
      font-size: 7.5pt;
      color: #334155;
      line-height: 1.4;
      margin-bottom: 4px;
    }

    .info-box p:last-child {
      margin-bottom: 0;
    }

    .code-chip {
      font-family: 'JetBrains Mono', monospace;
      font-size: 6.8pt;
      background: #f1f5f9;
      padding: 1px 3px;
      border-radius: 2px;
      border: 1px solid #e2e8f0;
      color: #0f172a;
    }

    .status-badge {
      display: inline-block;
      padding: 1px 5px;
      border-radius: 3px;
      font-size: 6pt;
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

  <!-- PORTADA CORPORATIVA PLANA CON LOGO OFICIAL -->
  <div class="cover-container">
    <div class="cover-top-brand">
      <div>
        <img src="assets/stf-group-logo-black.png" alt="STF GROUP S.A." class="cover-logo-img">
      </div>
      <div class="cover-brand-subnames">
        STUDIO F &middot; ELA &middot; STUDIO F MAN<br>
        <span style="font-size: 7pt; color: #64748b; letter-spacing: 1px;">DIRECCIÓN DE APLICATIVOS &middot; SEDE CENTRAL</span>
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
        Oficina de Aplicativos &middot; Dirección de Aplicativos<br>
        Supervisión: Edwin Diaz (Admin)
      </div>
      <div style="text-align: right;">
        <strong>Edición Oficial</strong>
        Versión 4.2 &middot; Noviembre 2026<br>
        Distribución Confidencial
      </div>
    </div>
  </div>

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

  <div class="info-box">
    <h4>¿En qué consiste el sistema?</h4>
    <p>
      La plataforma <strong>Oficina de Aplicativos de STF GROUP</strong> es una solución web corporativa diseñada para unificar, dirigir y auditar la totalidad de desarrollos de software (aplicativos web y SharePoint) que dan soporte a la cadena de valor textil de las marcas <strong>Studio F, Ela y Studio F Man</strong>.
    </p>
    <p>
      El sistema consolida en un centro de mando único el seguimiento de proyectos en planta (Tintorería, Laboratorio, Calidad AQL, Manufactura de Colchas, Torre de Control y Geo Ubicación de Satélites), el control de compromisos semanales (Sprints), la agenda en calendario adaptada a la jornada de 7h/día, el índice de calidad QA y la mesa de ayuda técnica con telemetría en tiempo real desde terminales industriales.
    </p>
  </div>

  <div class="info-box">
    <h4>¿Para qué fue creado? &mdash; Objetivos y Pilares Estratégicos</h4>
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

  <div class="info-box">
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

  <!-- BLOQUE DE TRABAJO 1.1 -->
  <div class="work-block">
    <div class="work-block-header">
      <span class="work-block-title">Figura 1.1 &middot; Panel Superior de Resumen Ejecutivo y Barra de Acciones</span>
      <span class="work-block-badge">Dashboard &middot; Vista Superior</span>
    </div>
    <div class="work-img-frame">
      <img src="assets/manual/pdf_assets/dashboard_admin_top.jpg" alt="Dashboard Admin Top">
    </div>
    <div class="work-caption">
      <strong>Figura 1.1:</strong> Encabezado ejecutivo del sistema mostrando los chips de estado en tiempo real (7 Aplicativos Activos, 0 En Riesgo, Promedio General: 56.1%), buscador contextual (⌘K) y botones de acción superior.
    </div>
    <div class="steps-compact-grid">
      <div class="step-compact-card">
        <div class="step-compact-num">01</div>
        <div class="step-compact-content">
          <h5>Barra de Herramientas Superior</h5>
          <ul>
            <li><strong>+ Nuevo Aplicativo:</strong> Despliega el modal para registrar un nuevo sistema.</li>
            <li><strong>Asignar Tarea:</strong> Ventana emergente para asignar compromisos con deadline.</li>
            <li><strong>Reporte Ejecutivo:</strong> Genera la ficha imprimible con resumen gerencial.</li>
            <li><strong>Sheets Conectado:</strong> Chip verde que valida la sincronización cloud.</li>
          </ul>
        </div>
      </div>
      <div class="step-compact-card">
        <div class="step-compact-num">02</div>
        <div class="step-compact-content">
          <h5>Buscador y Métricas Clave</h5>
          <ul>
            <li><strong>Buscador (⌘K):</strong> Filtra por aplicativo, módulo o desarrollador.</li>
            <li><strong>7 Aplicativos Activos:</strong> Total de soluciones bajo supervisión activa.</li>
            <li><strong>0 En Riesgo:</strong> Monitor preventivo de retrasos críticos.</li>
            <li><strong>Promedio (56.1%):</strong> Avance porcentual acumulado de todo el portafolio.</li>
          </ul>
        </div>
      </div>
    </div>
  </div>

  <!-- BLOQUE DE TRABAJO 1.2 -->
  <div class="work-block">
    <div class="work-block-header">
      <span class="work-block-title">Figura 1.2 &middot; Velocímetro de Metas Semanales y Cuotas de Sprints</span>
      <span class="work-block-badge">Dashboard &middot; Métricas Ágiles</span>
    </div>
    <div class="work-img-frame">
      <img src="assets/manual/pdf_assets/dashboard_admin_sprints.jpg" alt="Dashboard Admin Sprints">
    </div>
    <div class="work-caption">
      <strong>Figura 1.2:</strong> Velocímetro semicircular comparado contra la meta Q4 del 85%, tarjeta de velocidad del equipo (25 módulos/mes) y ritmo semanal esperado de 8 módulos.
    </div>
    <div class="steps-compact-grid">
      <div class="step-compact-card">
        <div class="step-compact-num">03</div>
        <div class="step-compact-content">
          <h5>Velocímetro Semicircular (Meta Q4: 85%)</h5>
          <p>Mide el avance ponderado acumulado frente al objetivo fijado para el cierre de trimestre, actualizándose al certificar fases.</p>
        </div>
      </div>
      <div class="step-compact-card">
        <div class="step-compact-num">04</div>
        <div class="step-compact-content">
          <h5>Velocidad del Equipo (25 Módulos / Mes)</h5>
          <p>Monitorea el ritmo semanal de 8 módulos. Incluye botón <em>'Ver Desglose'</em> para consultar la cuota individual por ingeniero.</p>
        </div>
      </div>
    </div>
  </div>

  <!-- BLOQUE DE TRABAJO 1.3 -->
  <div class="work-block page-break">
    <div class="work-block-header">
      <span class="work-block-title">Figura 1.3 &middot; Modal de Auditoría de Velocidad y Cuota Semanal por Desarrollador</span>
      <span class="work-block-badge">Dashboard &middot; Modal de Desglose</span>
    </div>
    <div class="work-img-frame">
      <img src="assets/manual/pdf_assets/dashboard_admin_modal_velocidad.jpg" alt="Dashboard Modal Velocidad">
    </div>
    <div class="work-caption">
      <strong>Figura 1.3:</strong> Desglose granular de la meta mensual (25 mods/mes) dividida proporcionalmente: Jose Guzman (10 mods), Juan David (6 mods), Jhon Eyder (6 mods) y Esteban Escobar (5 mods).
    </div>
    <div class="info-box">
      <h4>Distribución Proporcional de Metas de Ingeniería STF</h4>
      <p>
        <strong>Jose Guzman (10 Mods/Mes · 40%):</strong> 3 sistemas (Geo Ubicación, Oficina Aplicativos, Colchas).<br>
        <strong>Juan David (6 Mods/Mes · 24%):</strong> Control de Calidad AQL (muestreo en corte y confección).<br>
        <strong>Jhon Eyder - Mocho (6 Mods/Mes · 24%):</strong> Tintorería Industrial (dosificación y recetas químicas).<br>
        <strong>Esteban Escobar (5 Mods/Mes · 20%):</strong> Torre de Control (trazabilidad y logística de despachos).
      </p>
    </div>
  </div>

  <!-- BLOQUE DE TRABAJO 1.4 -->
  <div class="work-block">
    <div class="work-block-header">
      <span class="work-block-title">Figura 1.4 &middot; Portafolio Central de Aplicativos y Estado del Ciclo de Vida</span>
      <span class="work-block-badge">Dashboard &middot; Portafolio General</span>
    </div>
    <div class="work-img-frame">
      <img src="assets/manual/pdf_assets/dashboard_admin_table.jpg" alt="Dashboard Admin Table">
    </div>
    <div class="work-caption">
      <strong>Figura 1.4:</strong> Matriz consolidada de los 7 sistemas industriales de STF GROUP con líder responsable, fase SDLC actual, barra de progreso ponderado y accesos directos.
    </div>
    <table class="flat-table">
      <thead>
        <tr>
          <th>Aplicativo / Sistema</th>
          <th>Líder Responsable</th>
          <th>Fase SDLC Actual</th>
          <th>Progreso</th>
          <th>Área en Planta</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td>Torre de Control</td>
          <td>Esteban Escobar</td>
          <td><span class="status-badge status-blue">Backend &amp; Lógica</span></td>
          <td><strong>25%</strong></td>
          <td>Despachos y logística</td>
        </tr>
        <tr>
          <td>Laboratorio Textil</td>
          <td>Edwin Diaz</td>
          <td><span class="status-badge status-yellow">Levantamiento</span></td>
          <td><strong>5%</strong></td>
          <td>Pruebas de solidez y encogimiento</td>
        </tr>
        <tr>
          <td>Geo Ubicación Talleres</td>
          <td>Jose Guzman</td>
          <td><span class="status-badge status-yellow">Levantamiento</span></td>
          <td><strong>10%</strong></td>
          <td>Georreferenciación de satélites</td>
        </tr>
        <tr>
          <td>Oficina de Aplicativos</td>
          <td>Jose Guzman</td>
          <td><span class="status-badge status-green">Producción Oficial</span></td>
          <td><strong>100%</strong></td>
          <td>Supervisión de ingeniería</td>
        </tr>
        <tr>
          <td>Control de Calidad AQL</td>
          <td>Juan David</td>
          <td><span class="status-badge status-blue">Pruebas QA &amp; UAT</span></td>
          <td><strong>80%</strong></td>
          <td>Auditoría de corte y confección</td>
        </tr>
        <tr>
          <td>Tintorería Industrial</td>
          <td>Jhon Eyder (Mocho)</td>
          <td><span class="status-badge status-blue">Frontend &amp; UI</span></td>
          <td><strong>75%</strong></td>
          <td>Dosificación química textil</td>
        </tr>
        <tr>
          <td>Manufactura de Colchas</td>
          <td>Jose Guzman</td>
          <td><span class="status-badge status-green">Salida a Producción</span></td>
          <td><strong>98%</strong></td>
          <td>Telares y acolchados</td>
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

  <div class="info-box">
    <h4>El Estándar Oficial de 6 Fases SDLC de STF GROUP</h4>
    <table class="flat-table">
      <thead>
        <tr>
          <th>Fase</th>
          <th>Etapa Oficial</th>
          <th style="width: 12%;">Ponderación</th>
          <th>Entregables Obligatorios</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td>Fase 1</td>
          <td>Levantamiento &amp; Requisitos</td>
          <td><strong>10 %</strong></td>
          <td>Historias de usuario documentadas y alcance técnico acordado con planta.</td>
        </tr>
        <tr>
          <td>Fase 2</td>
          <td>Arquitectura &amp; Diseño UI/UX</td>
          <td><strong>15 %</strong></td>
          <td>Diagrama relacional de base de datos y prototipos validados en Figma.</td>
        </tr>
        <tr>
          <td>Fase 3</td>
          <td>Desarrollo Backend &amp; Lógica Core</td>
          <td><strong>30 %</strong></td>
          <td>Modelado de datos, APIs RESTful, reglas de negocio y validaciones.</td>
        </tr>
        <tr>
          <td>Fase 4</td>
          <td>Frontend &amp; Integración de Interfaces</td>
          <td><strong>25 %</strong></td>
          <td>Pantallas conectadas, interacción reactiva y adaptación a tablets de taller.</td>
        </tr>
        <tr>
          <td>Fase 5</td>
          <td>Pruebas QA, Seguridad &amp; UAT</td>
          <td><strong>15 %</strong></td>
          <td>Pruebas de funcionalidad, corrección de bugs y validación con operarios.</td>
        </tr>
        <tr>
          <td>Fase 6</td>
          <td>Despliegue &amp; Salida a Producción</td>
          <td><strong>5 %</strong></td>
          <td>Pase a producción formal, capacitación a usuarios y monitoreo inicial.</td>
        </tr>
      </tbody>
    </table>
  </div>

  <!-- BLOQUE DE TRABAJO 2.1 -->
  <div class="work-block">
    <div class="work-block-header">
      <span class="work-block-title">Figura 2.1 &middot; Acordeón Desplegado del Portafolio (Fase 1: Levantamiento)</span>
      <span class="work-block-badge">Aplicativos &middot; Acordeón Modular</span>
    </div>
    <div class="work-img-frame">
      <img src="assets/manual/pdf_assets/aplicativos_admin_etapa1.jpg" alt="Aplicativos Admin Etapa 1">
    </div>
    <div class="work-caption">
      <strong>Figura 2.1:</strong> Vista expandida de Torre de Control mostrando la tarjeta de Fase 1 con el 10% ponderado, entregables requeridos y botón de auditoría técnica directa.
    </div>
    <div class="steps-compact-grid">
      <div class="step-compact-card">
        <div class="step-compact-num">01</div>
        <div class="step-compact-content">
          <h5>Despliegue de Acordeones</h5>
          <p>Al hacer clic en cualquier sistema se despliegan sus 6 etapas con código de color. Si una fase está incompleta, figura como 'Pendiente' y no suma puntaje.</p>
        </div>
      </div>
      <div class="step-compact-card">
        <div class="step-compact-num">02</div>
        <div class="step-compact-content">
          <h5>Botón 'Auditar Fase'</h5>
          <p>Exclusivo del Administrador para verificar los entregables de alcance y autorizar la transición formal a la siguiente etapa técnica.</p>
        </div>
      </div>
    </div>
  </div>

  <!-- BLOQUE DE TRABAJO 2.2 -->
  <div class="work-block page-break">
    <div class="work-block-header">
      <span class="work-block-title">Figura 2.2 &middot; Modal de Auditoría y Certificación de Fases SDLC</span>
      <span class="work-block-badge">Aplicativos &middot; Certificación de Calidad</span>
    </div>
    <div class="work-img-frame">
      <img src="assets/manual/pdf_assets/aplicativos_admin_modal_fases.jpg" alt="Aplicativos Modal Fases">
    </div>
    <div class="work-caption">
      <strong>Figura 2.2:</strong> Modal interactivo de auditoría técnica exclusivo del Super Administrador para calificar entregables, aprobar formalmente el paso de etapa y emitir observaciones.
    </div>
    <div class="steps-compact-grid">
      <div class="step-compact-card">
        <div class="step-compact-num">03</div>
        <div class="step-compact-content">
          <h5>Inspección de Entregables</h5>
          <p>El Administrador revisa contratos de datos, diagramas y casos de uso antes de otorgar el visto bueno. Es un proceso secuencial obligatorio.</p>
        </div>
      </div>
      <div class="step-compact-card">
        <div class="step-compact-num">04</div>
        <div class="step-compact-content">
          <h5>Aprobación &amp; Sincronización</h5>
          <p>Al pulsar 'Aprobar y Certificar', el porcentaje ponderado se actualiza en tiempo real en Google Sheets y en los velocímetros del Dashboard.</p>
        </div>
      </div>
    </div>
  </div>

  <!-- BLOQUE DE TRABAJO 2.3 -->
  <div class="work-block">
    <div class="work-block-header">
      <span class="work-block-title">Figura 2.3 &middot; Supervisión de Etapas 2 y 3: Lógica Core y Frontend</span>
      <span class="work-block-badge">Aplicativos &middot; Desarrollo Avanzado</span>
    </div>
    <div class="work-img-frame">
      <img src="assets/manual/pdf_assets/aplicativos_admin_etapas2_3.jpg" alt="Aplicativos Admin Etapas 2 y 3">
    </div>
    <div class="work-caption">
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

  <!-- BLOQUE DE TRABAJO 3.1 -->
  <div class="work-block">
    <div class="work-block-header">
      <span class="work-block-title">Figura 3.1 &middot; Vista Consolidada de Carpetas de Desarrolladores</span>
      <span class="work-block-badge">Tareas &middot; Carpetas de Equipo</span>
    </div>
    <div class="work-img-frame">
      <img src="assets/manual/pdf_assets/tareas_admin_carpetas.jpg" alt="Tareas Admin Carpetas">
    </div>
    <div class="work-caption">
      <strong>Figura 3.1:</strong> Vista agrupada en 5 carpetas por programador: Jose Guzman (0 asignadas), Juan David (3 asignadas · 3 vencidas), Esteban Escobar (2 asignadas · 2 vencidas), Jhon Eyder (2 asignadas · 2 vencidas) y Edwin Diaz (0 asignadas).
    </div>
    <div class="steps-compact-grid">
      <div class="step-compact-card">
        <div class="step-compact-num">01</div>
        <div class="step-compact-content">
          <h5>Jerarquía por Ingeniero</h5>
          <p>Cada desarrollador cuenta con su carpeta con avatar, rol y contadores automáticos de tareas activas, cumplimiento y vencimientos en rojo.</p>
        </div>
      </div>
      <div class="step-compact-card">
        <div class="step-compact-num">02</div>
        <div class="step-compact-content">
          <h5>Despliegue Rápido</h5>
          <p>Botones 'Expandir Todo' y 'Colapsar Todo' en el extremo superior para auditar en un solo vistazo toda la carga semanal del equipo.</p>
        </div>
      </div>
    </div>
  </div>

  <!-- BLOQUE DE TRABAJO 3.2 -->
  <div class="work-block">
    <div class="work-block-header">
      <span class="work-block-title">Figura 3.2 &middot; Despliegue de Asignaciones y Control Dinámico de Tiempos</span>
      <span class="work-block-badge">Tareas &middot; Tareas Expandidas</span>
    </div>
    <div class="work-img-frame">
      <img src="assets/manual/pdf_assets/tareas_admin_desplegada.jpg" alt="Tareas Admin Desplegadas">
    </div>
    <div class="work-caption">
      <strong>Figura 3.2:</strong> Despliegue granular de la carpeta de Juan David (Desarrollador) mostrando 3 tareas asignadas con semáforo rojo por caducidad de fecha límite en el aplicativo Control de Calidad AQL.
    </div>
    <div class="info-box">
      <h4>Semáforo Oficial de Estado Temporal</h4>
      <p>
        <span class="status-badge status-yellow">Amarillo: En Proceso</span> Tarea dentro de los plazos hábiles fijados.<br>
        <span class="status-badge status-green">Verde: Cumplida</span> Verificada y certificada con 100% de cumplimiento.<br>
        <span class="status-badge status-red">Rojo: Vencida</span> Fecha límite superada, activando alertas por correo corporativo (MailApp).
      </p>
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

  <div class="info-box">
    <h4>Parámetros de la Jornada Laboral Oficial de STF GROUP</h4>
    <p>
      <strong>Horario Oficial:</strong> Lunes a Sábado de 6:00 AM a 1:00 PM (Turno matutino continuo de 7 horas de ingeniería).<br>
      <strong>Días de Descanso:</strong> Domingos no laborables (marcados con patrón gris diagonal).<br>
      <strong>Festivos Nacionales:</strong> Sombreados en rojo con franjas oblicuas distintivas (sin cómputo de horas hábiles).<br>
      <strong>Día Actual en Vivo:</strong> Enmarcado con borde dorado reflectante y etiqueta dorada superior.
    </p>
  </div>

  <!-- BLOQUE DE TRABAJO 4.1 -->
  <div class="work-block">
    <div class="work-block-header">
      <span class="work-block-title">Figura 4.1 &middot; Vista Mensual Interactiva con Jornada Laboral STF</span>
      <span class="work-block-badge">Calendario &middot; Vista Mes</span>
    </div>
    <div class="work-img-frame">
      <img src="assets/manual/pdf_assets/calendario_admin_mes.jpg" alt="Calendario Admin Mes">
    </div>
    <div class="work-caption">
      <strong>Figura 4.1:</strong> Malla mensual de Noviembre 2026: festivos nacionales (2 y 16 de noviembre) sombreados en rojo, domingos de descanso en gris y día activo (28 de noviembre) enmarcado en amarillo dorado.
    </div>
  </div>

  <!-- BLOQUE DE TRABAJO 4.2 -->
  <div class="work-block page-break">
    <div class="work-block-header">
      <span class="work-block-title">Figura 4.2 &middot; Vista Semanal de Compromisos y Franjas Horarias</span>
      <span class="work-block-badge">Calendario &middot; Vista Semana</span>
    </div>
    <div class="work-img-frame">
      <img src="assets/manual/pdf_assets/calendario_admin_semana.jpg" alt="Calendario Admin Semana">
    </div>
    <div class="work-caption">
      <strong>Figura 4.2:</strong> Vista semanal horizontal con la distribución de compromisos técnicos agendados estrictamente entre las 6:00 AM y la 1:00 PM para cada programador.
    </div>
  </div>

  <!-- BLOQUE DE TRABAJO 4.3 Y 4.4 -->
  <div class="work-block">
    <div class="work-block-header">
      <span class="work-block-title">Figura 4.3 &middot; Vista Diaria de Operación y Agenda Puntual</span>
      <span class="work-block-badge">Calendario &middot; Vista Día</span>
    </div>
    <div class="work-img-frame">
      <img src="assets/manual/pdf_assets/calendario_admin_dia.jpg" alt="Calendario Admin Día">
    </div>
    <div class="work-caption">
      <strong>Figura 4.3:</strong> Inspección puntual de la jornada diaria seleccionada (28 de noviembre), mostrando disponibilidad del equipo de ingenieros.
    </div>
  </div>

  <div class="work-block page-break">
    <div class="work-block-header">
      <span class="work-block-title">Figura 4.4 &middot; Modal de Creación e Inspección de Tareas en Calendario</span>
      <span class="work-block-badge">Calendario &middot; Gestión de Eventos</span>
    </div>
    <div class="work-img-frame">
      <img src="assets/manual/pdf_assets/calendario_admin_modal_tarea.jpg" alt="Calendario Modal Tarea">
    </div>
    <div class="work-caption">
      <strong>Figura 4.4:</strong> Modal para agendar nuevos compromisos técnicos directamente desde la cuadrícula del calendario con reprogramación por arrastre (drag-and-drop).
    </div>
  </div>

  <!-- SECCIÓN 5: EQUIPO DE DESARROLLO & PERFILES (TOTALMENTE REAL Y CORREGIDA) -->
  <div class="page-break"></div>
  <div class="doc-page-header">
    <div class="brand-left">
      <img src="assets/stf-group-logo-black.png" alt="STF GROUP" class="brand-logo-img">
      <span class="brand-text">Manual de Operaciones &middot; Oficina de Aplicativos</span>
    </div>
    <div class="doc-meta-right">Sección 5: Equipo &middot; STF GROUP S.A.</div>
  </div>

  <div class="section-title-banner">
    <h2><span class="num-tag">5</span> Equipo de Desarrollo &amp; Perfiles</h2>
    <span class="subtag">Directorio de Talento &middot; Sincronización Hoja USUARIOS &middot; Avatares</span>
  </div>

  <!-- BLOQUE DE TRABAJO 5.1 (CAPTURA AUTÉNTICA DE EQUIPO DIRECTO) -->
  <div class="work-block">
    <div class="work-block-header">
      <span class="work-block-title">Figura 5.1 &middot; Directorio General de Desarrolladores y KPIs Consolidados</span>
      <span class="work-block-badge">Equipo &middot; Directorio General</span>
    </div>
    <div class="work-img-frame">
      <img src="assets/manual/pdf_assets/equipo_directorio.jpg" alt="Directorio de Equipo STF GROUP">
    </div>
    <div class="work-caption">
      <strong>Figura 5.1:</strong> Directorio consolidado de la Oficina de Aplicativos: las 4 métricas superiores (5 Programadores, 91.8% Cumplimiento, 92.8% Calidad QA, 8.4 Tareas/Sem) y listado oficial sincronizado con Google Sheets.
    </div>
    <div class="steps-compact-grid">
      <div class="step-compact-card">
        <div class="step-compact-num">01</div>
        <div class="step-compact-content">
          <h5>Indicadores de Ingeniería</h5>
          <ul>
            <li><strong>5 Programadores Activos:</strong> 100% capacidad asignada.</li>
            <li><strong>91.8% Cumplimiento:</strong> Entregas puntuales en sprint.</li>
            <li><strong>92.8% Calidad QA:</strong> Sin fallas críticas en planta.</li>
            <li><strong>8.4 Tareas / Sem:</strong> Cadencia sostenida de entregas.</li>
          </ul>
        </div>
      </div>
      <div class="step-compact-card">
        <div class="step-compact-num">02</div>
        <div class="step-compact-content">
          <h5>Sincronización Cloud</h5>
          <p>El indicador <code>● Hoja Sheets: Usuarios (Sincronizado)</code> certifica que nombres, correos corporativos y roles provienen de la hoja <code>USUARIOS</code> sin alteraciones locales.</p>
        </div>
      </div>
    </div>
  </div>

  <div class="info-box">
    <h4>Nómina Oficial de Ingenieros de la Oficina de Aplicativos &mdash; STF GROUP</h4>
    <table class="flat-table">
      <thead>
        <tr>
          <th>Ingeniero / Programador</th>
          <th>Usuario</th>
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

  <!-- BLOQUE DE TRABAJO 5.2 -->
  <div class="work-block page-break">
    <div class="work-block-header">
      <span class="work-block-title">Figura 5.2 &middot; Modal de Actualización de Fotografía de Perfil (Vista Administrador)</span>
      <span class="work-block-badge">Equipo &middot; Gestión de Avatar</span>
    </div>
    <div class="work-img-frame">
      <img src="assets/manual/pdf_assets/equipo_admin_modal_foto.jpg" alt="Equipo Modal Foto Admin">
    </div>
    <div class="work-caption">
      <strong>Figura 5.2:</strong> Modal interactivo de personalización de foto de perfil para el Administrador (Edwin Diaz · Admin &amp; Desarrollo): vista previa en tiempo real, carga directa de archivos (JPG, PNG, WEBP, GIF), enlace web con botón Probar y selección de avatares oficiales.
    </div>
    <div class="steps-compact-grid">
      <div class="step-compact-card">
        <div class="step-compact-num">03</div>
        <div class="step-compact-content">
          <h5>Apertura del Modal</h5>
          <p>El usuario pulsa <strong>'📷 Cambiar Mi Foto'</strong> en su fila del directorio o hace clic en su avatar en la esquina superior derecha.</p>
        </div>
      </div>
      <div class="step-compact-card">
        <div class="step-compact-num">04</div>
        <div class="step-compact-content">
          <h5>Métodos de Carga</h5>
          <ul>
            <li><strong>Carga Local:</strong> JPG, PNG, WEBP con auto-recorte.</li>
            <li><strong>Enlace Web:</strong> Pega la URL y pulsa <em>'Probar'</em>.</li>
            <li><strong>Avatares Oficiales:</strong> 5 avatares listos para asignar.</li>
          </ul>
        </div>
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

  <!-- BLOQUE DE TRABAJO 6.1 -->
  <div class="work-block">
    <div class="work-block-header">
      <span class="work-block-title">Figura 6.1 &middot; Panel Ejecutivo de Calidad, Macro-KPIs y Cuadrantes Analíticos Superiores</span>
      <span class="work-block-badge">Métricas &middot; KPIs en Vivo</span>
    </div>
    <div class="work-img-frame">
      <img src="assets/manual/pdf_assets/metricas_admin_kpis.jpg" alt="Métricas Admin KPIs">
    </div>
    <div class="work-caption">
      <strong>Figura 6.1:</strong> Consolidado global de la compañía: selector de filtro de equipo (Todo el Equipo · Consolidado STF), las 4 tarjetas maestras (7 Sistemas, 56.0% Avance, 85 Incidencias QA con 79% subsanadas, 94% Eficiencia SLA) y los dos primeros cuadrantes analíticos.
    </div>
    <div class="steps-compact-grid">
      <div class="step-compact-card">
        <div class="step-compact-num">01</div>
        <div class="step-compact-content">
          <h5>Selector de Filtro de Equipo</h5>
          <p>Permite auditar el consolidado de planta o filtrar individualmente por Jose, Juan, Esteban, Jhon o Edwin para evaluar su aporte.</p>
        </div>
      </div>
      <div class="step-compact-card">
        <div class="step-compact-num">02</div>
        <div class="step-compact-content">
          <h5>Las 4 Tarjetas Maestras</h5>
          <ul>
            <li><strong>7 Sistemas:</strong> Portafolio completo bajo control.</li>
            <li><strong>56.0% Avance:</strong> 1 en producción, 6 en curso.</li>
            <li><strong>85 Incidencias:</strong> 67 subsanadas formalmente (79%).</li>
            <li><strong>94% SLA:</strong> Cumplimiento estricto en tiempo.</li>
          </ul>
        </div>
      </div>
    </div>
  </div>

  <div class="info-box">
    <h4>Cuadrante 1: Avance Ponderado por Marca / Categoría (Dona Central 56% Promedio)</h4>
    <table class="flat-table">
      <thead>
        <tr>
          <th>Aplicativo</th>
          <th>Líder Técnico</th>
          <th>Avance Real</th>
          <th>Estado de Madurez</th>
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
          <td>Arquitectura y Mapas Satélites</td>
        </tr>
        <tr>
          <td>Oficina de Aplicativos</td>
          <td>Jose Guzman</td>
          <td><strong>100 %</strong></td>
          <td>Producción Oficial Operativa</td>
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
    <p style="font-size: 7pt; color: #475569; margin-top: 4px;">
      <strong>Cuadrante 2 &middot; Pruebas QA:</strong> 0 Bugs Críticos en Planta y un Dictamen de Auditoría AQL del <strong>98.5%</strong>.
    </p>
  </div>

  <!-- BLOQUE DE TRABAJO 6.2 -->
  <div class="work-block page-break">
    <div class="work-block-header">
      <span class="work-block-title">Figura 6.2 &middot; Gráficas Analíticas Inferiores: Cobertura por Área y Balanceo de Equipo</span>
      <span class="work-block-badge">Métricas &middot; Gráficas Comparativas</span>
    </div>
    <div class="work-img-frame">
      <img src="assets/manual/pdf_assets/metricas_admin_graficas.jpg" alt="Métricas Admin Gráficas">
    </div>
    <div class="work-caption">
      <strong>Figura 6.2:</strong> Panel inferior de Analítica: Cuadrante 3 (Cobertura de Digitalización por Área de Planta al 69%) y Cuadrante 4 (Balanceo de Capacidad &amp; Carga del Equipo con saturación real de cada ingeniero).
    </div>
    <div class="steps-compact-grid">
      <div class="step-compact-card">
        <div class="step-compact-num">03</div>
        <div class="step-compact-content">
          <h5>Cobertura por Área (69%)</h5>
          <ul>
            <li><strong>Colchas, Corte, Tintorería, Torre:</strong> 100% en producción.</li>
            <li><strong>Logística:</strong> 10% en desarrollo.</li>
            <li><strong>Laboratorio:</strong> 5% en desarrollo.</li>
          </ul>
        </div>
      </div>
      <div class="step-compact-card">
        <div class="step-compact-num">04</div>
        <div class="step-compact-content">
          <h5>Balanceo de Capacidad</h5>
          <ul>
            <li><strong>Jose Guzman:</strong> 60% asignado (Carga Óptima).</li>
            <li><strong>Juan David:</strong> 45% asignado (Carga Óptima).</li>
            <li><strong>Esteban &amp; Jhon:</strong> 30% asignado cada uno.</li>
            <li><strong>Edwin Diaz:</strong> 20% (Capacidad Libre).</li>
          </ul>
        </div>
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

  <!-- BLOQUE DE TRABAJO 7.1 -->
  <div class="work-block">
    <div class="work-block-header">
      <span class="work-block-title">Figura 7.1 &middot; Bandeja Global de Soporte, Telemetría de Planta y Dictamen de Solicitudes</span>
      <span class="work-block-badge">Soporte &middot; Bandeja de Tickets</span>
    </div>
    <div class="work-img-frame">
      <img src="assets/manual/pdf_assets/soporte_admin_bandeja.jpg" alt="Soporte Admin Bandeja">
    </div>
    <div class="work-caption">
      <strong>Figura 7.1:</strong> Consolidado administrativo de soporte: telemetría en vivo (7 terminales conectadas, protocolo SLA activo, botón Dejar en 0), botón '+ Nueva Solicitud (Simular Planta)', las 4 tarjetas de estado (Total 7, Pendientes 1, Aceptadas 4, Rechazadas 2) y solicitud real STF-SUP-8271 auto-enrutada a Juan David.
    </div>
    <div class="steps-compact-grid">
      <div class="step-compact-card">
        <div class="step-compact-num">01</div>
        <div class="step-compact-content">
          <h5>Cápsula de Telemetría de Planta</h5>
          <ul>
            <li><strong>7 Terminales Conectadas:</strong> Estaciones de taller activas.</li>
            <li><strong>Protocolo SLA Activo:</strong> Temporizador en horas hábiles.</li>
            <li><strong>Botón 'Sincronizar Planta':</strong> Actualiza tickets desde Sheets.</li>
            <li><strong>Botón 'Dejar en 0':</strong> Reseteo de pruebas administrativas.</li>
          </ul>
        </div>
      </div>
      <div class="step-compact-card">
        <div class="step-compact-num">02</div>
        <div class="step-compact-content">
          <h5>Gestión y Enrutamiento</h5>
          <ul>
            <li><strong>+ Nueva Solicitud:</strong> Simula tickets de operarios de taller.</li>
            <li><strong>Tarjetas de Estado:</strong> 7 Total, 1 Pendiente, 4 Aceptadas, 2 Rechazadas.</li>
            <li><strong>Pestaña 'Eliminadas':</strong> Auditoría de descartes.</li>
          </ul>
        </div>
      </div>
    </div>
  </div>

  <div class="info-box">
    <h4>Caso Real Auditado en Planta &mdash; Ticket STF-SUP-8271</h4>
    <table class="flat-table">
      <thead>
        <tr>
          <th>Código</th>
          <th>Módulo</th>
          <th>Solicitante</th>
          <th>Novedad Reportada desde Taller</th>
          <th>Desarrollador</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>STF-SUP-8271</strong></td>
          <td><span class="status-badge status-blue">CALIDAD</span></td>
          <td><strong>FRANCIA MOSQUERA</strong><br><span style="font-size: 6.5pt; color: #64748b;">calidadcort@gmail.com</span></td>
          <td><em>"PARA HACER LA SUGERENCIA DE CUANDO ESTEMOS HACIENDO UNA ALEATORIA Y QUE EN EL MUESTREO SALGA RECHAZADO, SE PUEDE QUE AUTOMÁTICAMENTE SE VAYA PARA LLENAR LOS DATOS PARA UNA NUEVA PRECARGA POR QUE CUANDO LE PONEMOS ALEATORIA Y FUE RECHAZADA SE FORMA EL PDF DE UNA."</em></td>
          <td><span class="status-badge status-green">Juan David</span><br><span style="font-size: 6.5pt; color: #166534;">Asignado a CALIDAD</span></td>
        </tr>
      </tbody>
    </table>
    <p style="font-size: 7pt; color: #475569; margin-top: 4px;">
      El administrador dispone de botones para <strong>Rechazar</strong>, <strong>Aceptar</strong> o <strong>Eliminar</strong>. Al aceptarse, se despacha a la bandeja de Juan David con notificación por correo corporativo.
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

  <!-- BLOQUE DE TRABAJO 8.1 -->
  <div class="work-block">
    <div class="work-block-header">
      <span class="work-block-title">Figura 8.1 &middot; Gobernanza de Fases SDLC y Motor Cloud Google Sheets &amp; Correos</span>
      <span class="work-block-badge">Ajustes &middot; Gobernanza Cloud</span>
    </div>
    <div class="work-img-frame">
      <img src="assets/manual/pdf_assets/ajustes_admin_gobernanza_sheets.jpg" alt="Ajustes Gobernanza Sheets">
    </div>
    <div class="work-caption">
      <strong>Figura 8.1:</strong> Panel superior de Ajustes: las 4 tarjetas de diagnóstico (Estándar SDLC 6 Fases 100%, Sincronización 5 Hojas Maestras, Benchmark 25 Mods/Mes, Alertas a 5 Días), Bloque 1 de Gobernanza de Fases y Bloque 2 de Motor Cloud.
    </div>
    <div class="steps-compact-grid">
      <div class="step-compact-card">
        <div class="step-compact-num">01</div>
        <div class="step-compact-content">
          <h5>Diagnóstico Maestro</h5>
          <ul>
            <li><strong>SDLC 6 Fases (100%):</strong> Calidad mín. 95% AQL.</li>
            <li><strong>5 Hojas Maestras:</strong> Enlace bidireccional permanente.</li>
            <li><strong>25 Módulos / Mes:</strong> Meta trimestral Q4 del 85%.</li>
            <li><strong>Alerta a 5 Días:</strong> Notificaciones activas por MailApp.</li>
          </ul>
        </div>
      </div>
      <div class="step-compact-card">
        <div class="step-compact-num">02</div>
        <div class="step-compact-content">
          <h5>Calibración de Fases SDLC</h5>
          <p>Permite ajustar porcentajes asegurando una suma exacta del 100%: Levantamiento 10%, Diseño 15%, Backend 30%, Frontend 25%, QA 15% y Despliegue 5%.</p>
        </div>
      </div>
    </div>
  </div>

  <div class="info-box">
    <h4>Las 5 Hojas Maestras Relacionales en Google Sheets</h4>
    <table class="flat-table">
      <thead>
        <tr>
          <th>Pestaña Sheets</th>
          <th>Contenido Principal</th>
          <th>Estado</th>
          <th>Impacto Operativo</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>USUARIOS</strong></td>
          <td>Credenciales, roles, nombres, correos y contraseñas fijas.</td>
          <td><span class="status-badge status-green">Conectado</span></td>
          <td>Autenticación y directorio oficial.</td>
        </tr>
        <tr>
          <td><strong>PORTAFOLIO_SISTEMAS</strong></td>
          <td>7 Sistemas activos, fases SDLC certificadas y líderes.</td>
          <td><span class="status-badge status-green">Conectado</span></td>
          <td>Alimenta tablas de Dashboard y Aplicativos.</td>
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
          <td>Alimenta carpetas de tareas y calendario.</td>
        </tr>
        <tr>
          <td><strong>BITACORA_HISTORIAL</strong></td>
          <td>Registro cronológico de auditorías, calificaciones y tickets.</td>
          <td><span class="status-badge status-green">Conectado</span></td>
          <td>Trazabilidad inmutable para auditorías externas.</td>
        </tr>
      </tbody>
    </table>
  </div>

  <!-- BLOQUE DE TRABAJO 8.2 -->
  <div class="work-block page-break">
    <div class="work-block-header">
      <span class="work-block-title">Figura 8.2 &middot; Metas de Sprints, Cuotas de Ingeniería y Bóveda de Respaldo JSON</span>
      <span class="work-block-badge">Ajustes &middot; Metas &amp; Bóveda</span>
    </div>
    <div class="work-img-frame">
      <img src="assets/manual/pdf_assets/ajustes_admin_metas_boveda.jpg" alt="Ajustes Metas Boveda">
    </div>
    <div class="work-caption">
      <strong>Figura 8.2:</strong> Panel inferior de Ajustes: Bloque 3 (Metas de Sprints, Cuota Mensual Proporcional por Desarrollador y botón Guardar Metas) y Bloque 4 (Bóveda de Respaldo JSON, Exportación a Excel CSV, Restablecimiento de Fábrica y selector de Modo Claro/Oscuro).
    </div>
    <div class="steps-compact-grid">
      <div class="step-compact-card">
        <div class="step-compact-num">03</div>
        <div class="step-compact-content">
          <h5>Metas Cuantitativas de Sprint</h5>
          <ul>
            <li><strong>25 Mods/Mes:</strong> Ritmo de 8 Mods/Semana.</li>
            <li><strong>85% Q4:</strong> Meta global trimestral de avance.</li>
            <li><strong>5 Días SLA:</strong> Alerta anticipada de retraso.</li>
            <li><strong>Cuotas:</strong> Jose (10), Juan (6), Jhon (6), Esteban (5).</li>
          </ul>
        </div>
      </div>
      <div class="step-compact-card">
        <div class="step-compact-num">04</div>
        <div class="step-compact-content">
          <h5>Bóveda de Respaldo y Mantenimiento</h5>
          <ul>
            <li><strong>Descargar JSON:</strong> Snapshot completo de seguridad.</li>
            <li><strong>Restaurar JSON:</strong> Recuperación total ante contingencias.</li>
            <li><strong>Exportar CSV:</strong> Tabla ejecutiva para gerencia.</li>
            <li><strong>Tema Visual:</strong> Selector de Modo Claro y Oscuro.</li>
          </ul>
        </div>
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

  <div class="info-box">
    <h4>Matriz Oficial de Permisos y Perfiles de Acceso (RBAC)</h4>
    <table class="flat-table">
      <thead>
        <tr>
          <th style="width: 25%;">Funcionalidad</th>
          <th style="width: 37%;">Super Administrador (Oficina de Aplicativos)</th>
          <th style="width: 38%;">Desarrollador de Software</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>Crear &amp; Editar Aplicativos</strong></td>
          <td><span class="status-badge status-green">Acceso Total</span> Puede crear, renombrar, reasignar líderes y archivar.</td>
          <td><span class="status-badge status-yellow">Lectura</span> Solo visualiza información de sus aplicativos a cargo.</td>
        </tr>
        <tr>
          <td><strong>Certificar Fases SDLC</strong></td>
          <td><span class="status-badge status-green">Exclusivo</span> Aprueba formalmente el paso de etapa y emite calificación.</td>
          <td><span class="status-badge status-red">Restringido</span> Carga entregables pero no puede autocalificar sus fases.</td>
        </tr>
        <tr>
          <td><strong>Asignar Tareas en Sprint</strong></td>
          <td><span class="status-badge status-green">Acceso Total</span> Asigna compromisos a cualquier ingeniero y fija deadlines.</td>
          <td><span class="status-badge status-blue">Gestión Propia</span> Actualiza el estado de sus tareas (En Proceso / Cumplida).</td>
        </tr>
        <tr>
          <td><strong>Bandeja de Soporte de Planta</strong></td>
          <td><span class="status-badge status-green">Bandeja Global</span> Reasigna tickets, acepta soluciones o audita eliminadas.</td>
          <td><span class="status-badge status-blue">Bandeja Asignada</span> Resuelve las solicitudes técnicas de su aplicativo.</td>
        </tr>
        <tr>
          <td><strong>Ajustes del Sistema &amp; Cloud</strong></td>
          <td><span class="status-badge status-green">Exclusivo</span> Calibra ponderaciones, metas de sprint y descargas JSON.</td>
          <td><span class="status-badge status-red">Oculto</span> No tiene visibilidad del panel de ajustes globales.</td>
        </tr>
      </tbody>
    </table>
  </div>

  <div class="info-box">
    <h4>Mecanismo de Seguridad y Recuperación de Contraseña Olvidada</h4>
    <p>
      Las contraseñas de todos los integrantes se encuentran resguardadas y no se pierden durante las sincronizaciones con Google Sheets. En caso de olvido de clave, la plataforma cuenta con un protocolo blindado de auto-recuperación vía correo corporativo mediante código OTP:
    </p>
    <div class="steps-compact-grid">
      <div class="step-compact-card">
        <div class="step-compact-num">01</div>
        <div class="step-compact-content">
          <h5>Solicitud de Código OTP</h5>
          <p>En el login, pulsa <em>"¿Olvidaste tu contraseña?"</em> e introduce tu usuario o correo STF.</p>
        </div>
      </div>
      <div class="step-compact-card">
        <div class="step-compact-num">02</div>
        <div class="step-compact-content">
          <h5>Despacho por MailApp</h5>
          <p>El backend genera un token de 6 dígitos con vigencia de 15 minutos y lo envía a tu Gmail.</p>
        </div>
      </div>
      <div class="step-compact-card">
        <div class="step-compact-num">03</div>
        <div class="step-compact-content">
          <h5>Validación del Token</h5>
          <p>Digita el código recibido en el modal interactivo para verificar tu identidad de ingeniero.</p>
        </div>
      </div>
      <div class="step-compact-card">
        <div class="step-compact-num">04</div>
        <div class="step-compact-content">
          <h5>Nueva Contraseña &amp; Sync</h5>
          <p>Define la nueva clave, sincronizándose de inmediato en la hoja <code>USUARIOS</code> y sesión local.</p>
        </div>
      </div>
    </div>
  </div>

  <div style="border-top: 1.5px solid #0f172a; padding-top: 8px; margin-top: 14px; display: flex; justify-content: space-between; font-size: 7pt; color: #64748b;">
    <div>
      <strong>STF GROUP S.A.</strong> &middot; Documento Maestro Oficial de Ingeniería de Software y Operaciones
    </div>
    <div>
      Oficina de Aplicativos &middot; Dirección de Aplicativos &middot; Planta Industrial STF &middot; Fin de Documento
    </div>
  </div>

</body>
</html>
"""

def generate_pdf():
    html_file = os.path.abspath("manual_document.html")
    with open(html_file, "w", encoding="utf-8") as f:
        f.write(html_template)
    
    chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    if not os.path.exists(chrome_path):
        chrome_path = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    
    temp_pdf = os.path.join(os.environ.get("TEMP", "."), "manual_clean_temp.pdf")
    final_pdf = os.path.abspath(r"assets\manual\Manual_Oficial_STF_Aplicativos.pdf")
    
    if os.path.exists(temp_pdf):
        try: os.remove(temp_pdf)
        except Exception: pass
    
    url = "file:///" + html_file.replace("\\", "/").replace(" ", "%20")
    print(f"Compilando documento limpio desde {url}...")
    
    cmd = [
        chrome_path,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--no-pdf-header-footer",
        f"--print-to-pdf={temp_pdf}",
        url
    ]
    
    subprocess.run(cmd, capture_output=True)
    time.sleep(2)
    
    if os.path.exists(temp_pdf) and os.path.getsize(temp_pdf) > 0:
        shutil.copy2(temp_pdf, final_pdf)
        size_mb = os.path.getsize(final_pdf) / (1024 * 1024)
        print(f"✓ PDF generado exitosamente: {final_pdf} ({size_mb:.2f} MB)")
        try:
            os.remove(temp_pdf)
            os.remove(html_file)
        except Exception: pass
        return True
    else:
        print("Error: No se pudo compilar el archivo PDF.")
        return False

if __name__ == "__main__":
    generate_pdf()
