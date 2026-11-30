# -*- coding: utf-8 -*-
"""
Script to generate the Official STF GROUP Manual HTML & PDF Document.
Includes:
- Corporate Cover Page
- Chapter 0: Executive Introduction & System Purpose
- Chapter 1: Inicio (Dashboard General) with 4 figures
- Chapter 2: Aplicativos & Ciclo de Vida SDLC (6 Fases) with 3 figures
- Chapter 3: Tareas & Asignaciones Operativas with 2 figures
- Chapter 4: Cronograma & Calendario de Entregas with 4 figures
- Chapter 5: Equipo de Desarrollo & Perfiles with 2 figures
- Chapter 6: Métricas de Calidad, QA & AQL with 2 figures
- Chapter 7: Mesa de Ayuda & Soporte Técnico with 1 figure
- Chapter 8: Ajustes del Sistema & Motor Cloud with 2 figures
- Chapter 9: Credenciales Oficiales, Seguridad & Roles
"""

import os
import subprocess
import shutil

html_content = """<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Manual Oficial de Operaciones, Ingeniería & Gobernanza de Aplicativos · STF GROUP</title>
  <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&display=swap');

    @page {
      size: A4 portrait;
      margin: 14mm 14mm 14mm 14mm;
      @bottom-right {
        content: counter(page);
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
      font-size: 9.5pt;
      line-height: 1.5;
      color: #1e293b;
      background: #ffffff;
    }

    /* Page Break Rules */
    .page-break {
      page-break-before: always;
      break-before: page;
    }

    .no-break {
      page-break-inside: avoid;
      break-inside: avoid;
    }

    /* COVER PAGE */
    .cover-page {
      min-height: 260mm;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      padding: 30mm 15mm 20mm 15mm;
      page-break-after: always;
      background: linear-gradient(135deg, #090d16 0%, #111827 50%, #1e1b4b 100%);
      color: #ffffff;
      border-radius: 12px;
      position: relative;
      overflow: hidden;
    }

    .cover-page::before {
      content: "";
      position: absolute;
      top: -100px;
      right: -100px;
      width: 400px;
      height: 400px;
      background: radial-gradient(circle, rgba(99, 102, 241, 0.25) 0%, rgba(99, 102, 241, 0) 70%);
      border-radius: 50%;
    }

    .cover-top {
      position: relative;
      z-index: 2;
    }

    .brand-row {
      display: flex;
      align-items: center;
      gap: 14px;
      margin-bottom: 24px;
    }

    .brand-logo-badge {
      background: rgba(255, 255, 255, 0.1);
      border: 1px solid rgba(255, 255, 255, 0.2);
      padding: 8px 18px;
      border-radius: 8px;
      font-size: 16pt;
      font-weight: 800;
      letter-spacing: 2px;
      color: #ffffff;
      text-transform: uppercase;
    }

    .brand-subnames {
      font-size: 8.5pt;
      color: #94a3b8;
      letter-spacing: 3px;
      text-transform: uppercase;
      font-weight: 600;
    }

    .cover-tag {
      display: inline-block;
      padding: 6px 14px;
      background: rgba(79, 70, 229, 0.35);
      border: 1px solid #6366f1;
      border-radius: 20px;
      font-size: 8pt;
      font-weight: 700;
      color: #c7d2fe;
      letter-spacing: 1px;
      text-transform: uppercase;
      margin-bottom: 28px;
    }

    .cover-title {
      font-size: 26pt;
      font-weight: 800;
      line-height: 1.15;
      color: #ffffff;
      margin-bottom: 16px;
      letter-spacing: -0.5px;
    }

    .cover-title span {
      background: linear-gradient(135deg, #818cf8 0%, #38bdf8 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
    }

    .cover-desc {
      font-size: 11pt;
      color: #cbd5e1;
      line-height: 1.6;
      max-width: 650px;
      margin-bottom: 30px;
    }

    .cover-highlights {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 14px;
      margin-top: 20px;
    }

    .highlight-card {
      background: rgba(255, 255, 255, 0.05);
      border: 1px solid rgba(255, 255, 255, 0.1);
      border-radius: 10px;
      padding: 14px;
    }

    .highlight-card .h-val {
      font-size: 16pt;
      font-weight: 800;
      color: #38bdf8;
      margin-bottom: 4px;
    }

    .highlight-card .h-lbl {
      font-size: 8pt;
      color: #94a3b8;
      text-transform: uppercase;
      letter-spacing: 0.5px;
      font-weight: 600;
    }

    .cover-bottom {
      position: relative;
      z-index: 2;
      border-top: 1px solid rgba(255, 255, 255, 0.15);
      padding-top: 18px;
      display: flex;
      justify-content: space-between;
      align-items: flex-end;
      font-size: 8.5pt;
      color: #94a3b8;
    }

    .cover-meta strong {
      color: #ffffff;
      display: block;
      font-size: 9.5pt;
      margin-bottom: 2px;
    }

    /* SECTION HEADERS */
    .section-header {
      border-bottom: 2px solid #e2e8f0;
      padding-bottom: 12px;
      margin-bottom: 18px;
      display: flex;
      justify-content: space-between;
      align-items: flex-end;
    }

    .section-title-wrap {
      display: flex;
      align-items: center;
      gap: 12px;
    }

    .section-num {
      width: 34px;
      height: 34px;
      border-radius: 8px;
      background: #4f46e5;
      color: #ffffff;
      font-weight: 800;
      font-size: 13pt;
      display: flex;
      align-items: center;
      justify-content: center;
    }

    .section-title {
      font-size: 16pt;
      font-weight: 800;
      color: #0f172a;
      letter-spacing: -0.3px;
    }

    .section-subtitle {
      font-size: 8.5pt;
      color: #64748b;
      margin-top: 2px;
    }

    .section-tag {
      font-size: 7.5pt;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.5px;
      padding: 4px 10px;
      border-radius: 6px;
      background: #f1f5f9;
      color: #475569;
    }

    /* CONTENT BLOCKS */
    .content-box {
      background: #f8fafc;
      border: 1px solid #e2e8f0;
      border-radius: 10px;
      padding: 14px 16px;
      margin-bottom: 16px;
    }

    .content-box h4 {
      font-size: 10.5pt;
      font-weight: 700;
      color: #1e293b;
      margin-bottom: 8px;
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .content-box p {
      font-size: 9pt;
      color: #334155;
      line-height: 1.55;
      margin-bottom: 8px;
    }

    .content-box p:last-child {
      margin-bottom: 0;
    }

    /* FIGURES / IMAGES */
    .figure-container {
      background: #ffffff;
      border: 1px solid #cbd5e1;
      border-radius: 10px;
      padding: 10px;
      margin: 14px 0 16px 0;
      box-shadow: 0 2px 6px rgba(0, 0, 0, 0.04);
      page-break-inside: avoid;
    }

    .figure-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 8px;
      padding-bottom: 6px;
      border-bottom: 1px solid #f1f5f9;
    }

    .figure-title {
      font-size: 9.5pt;
      font-weight: 700;
      color: #0f172a;
    }

    .figure-badge {
      font-size: 7.5pt;
      font-weight: 700;
      padding: 3px 8px;
      border-radius: 4px;
      background: #eff6ff;
      color: #2563eb;
      border: 1px solid #bfdbfe;
    }

    .figure-img-wrap {
      width: 100%;
      border-radius: 6px;
      overflow: hidden;
      border: 1px solid #e2e8f0;
      background: #000;
    }

    .figure-img {
      width: 100%;
      height: auto;
      display: block;
    }

    .figure-caption {
      font-size: 8pt;
      color: #64748b;
      margin-top: 8px;
      line-height: 1.4;
      font-style: italic;
    }

    /* STEP CARDS */
    .steps-grid {
      display: grid;
      grid-template-columns: repeat(2, 1fr);
      gap: 12px;
      margin: 12px 0 16px 0;
      page-break-inside: avoid;
    }

    .step-card {
      background: #ffffff;
      border: 1px solid #e2e8f0;
      border-radius: 8px;
      padding: 12px;
      display: flex;
      gap: 12px;
    }

    .step-badge {
      width: 28px;
      height: 28px;
      border-radius: 6px;
      background: #4f46e5;
      color: #ffffff;
      font-weight: 800;
      font-size: 9pt;
      display: flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }

    .step-text h5 {
      font-size: 9pt;
      font-weight: 700;
      color: #0f172a;
      margin-bottom: 4px;
    }

    .step-text p {
      font-size: 8pt;
      color: #475569;
      line-height: 1.45;
    }

    /* TABLES */
    .doc-table {
      width: 100%;
      border-collapse: collapse;
      margin: 12px 0 16px 0;
      font-size: 8.5pt;
      page-break-inside: avoid;
    }

    .doc-table th {
      background: #f1f5f9;
      color: #1e293b;
      font-weight: 700;
      text-align: left;
      padding: 8px 10px;
      border: 1px solid #cbd5e1;
    }

    .doc-table td {
      padding: 8px 10px;
      border: 1px solid #e2e8f0;
      color: #334155;
    }

    .doc-table tr:nth-child(even) td {
      background: #f8fafc;
    }

    /* PILLS & BADGES */
    .badge {
      display: inline-block;
      padding: 2px 7px;
      border-radius: 4px;
      font-size: 7pt;
      font-weight: 700;
      text-transform: uppercase;
    }

    .badge-blue { background: #dbeafe; color: #1e40af; }
    .badge-green { background: #dcfce7; color: #166534; }
    .badge-yellow { background: #fef3c7; color: #92400e; }
    .badge-red { background: #fee2e2; color: #991b1b; }
    .badge-purple { background: #f3e8ff; color: #6b21a8; }

    /* FOOTER */
    .doc-footer {
      border-top: 1px solid #e2e8f0;
      padding-top: 10px;
      margin-top: 20px;
      display: flex;
      justify-content: space-between;
      font-size: 7.5pt;
      color: #94a3b8;
    }
  </style>
</head>
<body>

  <!-- PORTADA OFICIAL -->
  <div class="cover-page">
    <div class="cover-top">
      <div class="brand-row">
        <div class="brand-logo-badge">STF GROUP</div>
        <div class="brand-subnames">STUDIO F &middot; ELA &middot; STUDIO F MAN</div>
      </div>
      <div class="cover-tag">Documentación Oficial de Operaciones &middot; Ingeniería &middot; Software Industrial</div>
      <h1 class="cover-title">
        MANUAL DE OPERACIONES &<br>
        <span>GOBERNANZA DE APLICATIVOS</span>
      </h1>
      <p class="cover-desc">
        Guía integral técnica y funcional de la plataforma oficial de gestión de ingeniería. Supervisión centralizada de sistemas industriales de planta textil y oficinas corporativas, auditoría del ciclo de vida SDLC de 6 fases, sincronización cloud en tiempo real y gobernanza operativa.
      </p>

      <div class="cover-highlights">
        <div class="highlight-card">
          <div class="h-val">7 Sistemas</div>
          <div class="h-lbl">Portafolio Industrial Activo</div>
        </div>
        <div class="highlight-card">
          <div class="h-val">6 Fases</div>
          <div class="h-lbl">Estándar SDLC Ponderado</div>
        </div>
        <div class="highlight-card">
          <div class="h-val">100% Cloud</div>
          <div class="h-lbl">Sincronización Google Sheets</div>
        </div>
      </div>
    </div>

    <div class="cover-bottom">
      <div class="cover-meta">
        <strong>Oficina de Aplicativos &middot; Dirección de Aplicativos</strong>
        STF GROUP S.A. &middot; Sede Principal &amp; Planta de Confección
      </div>
      <div class="cover-meta" style="text-align: right;">
        <strong>Versión 4.2 Oficial (Noviembre 2026)</strong>
        Documento de Control y Auditoría Técnica
      </div>
    </div>
  </div>

  <!-- CAPÍTULO 0: INTRODUCCIÓN Y PROPÓSITO DEL SISTEMA -->
  <div class="page-break"></div>
  <div class="section-header">
    <div class="section-title-wrap">
      <div class="section-num">0</div>
      <div>
        <h2 class="section-title">Introducción &amp; Propósito Estratégico del Sistema</h2>
        <div class="section-subtitle">Arquitectura, objetivos de negocio y contexto de creación para STF GROUP</div>
      </div>
    </div>
    <div class="section-tag">Fundamentos Corporativos</div>
  </div>

  <div class="content-box">
    <h4>¿En qué consiste el sistema?</h4>
    <p>
      La plataforma <strong>Oficina de Aplicativos de STF GROUP</strong> es una solución integral web desarrollada a la medida de la organización para centralizar, controlar y auditar todo el ciclo de vida del software que da soporte a las operaciones industriales de confección, corte, tintorería, laboratorio textil, colchonería y control de calidad en planta, así como los procesos administrativos y logísticos de las marcas <strong>Studio F, Ela y Studio F Man</strong>.
    </p>
    <p>
      El sistema unifica en una sola consola visual la gestión de proyectos de desarrollo, la asignación y seguimiento de compromisos semanales (Sprints), el control de cronogramas y calendarios laborales, el monitoreo de defectos (QA), la mesa de ayuda con enlace directo a operarios de planta y la administración de perfiles del equipo de ingenieros de software.
    </p>
  </div>

  <div class="content-box">
    <h4>¿Para qué fue creado? &mdash; Objetivos Estratégicos</h4>
    <p>
      Antes de la implementación de esta plataforma, la gestión de desarrollos se encontraba dispersa en hojas de cálculo aisladas, correos electrónicos informales y solicitudes verbales en los talleres, lo cual dificultaba medir con exactitud el avance de los proyectos y los tiempos de respuesta. El sistema fue creado con los siguientes objetivos primordiales:
    </p>
    <table class="doc-table">
      <thead>
        <tr>
          <th style="width: 25%;">Pilar Estratégico</th>
          <th>Objetivo Operativo</th>
          <th style="width: 22%;">Impacto en STF GROUP</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>1. Centralización Total</strong></td>
          <td>Consolidar en una única interfaz en vivo todos los aplicativos web y soluciones SharePoint activas en planta y corporativo.</td>
          <td>Eliminación de silos de información y trazabilidad inmediata para gerencia.</td>
        </tr>
        <tr>
          <td><strong>2. Estandarización SDLC</strong></td>
          <td>Garantizar que ningún aplicativo pase a producción sin cumplir rigurosamente con las 6 etapas ponderadas de ingeniería.</td>
          <td>Software robusto con mínimo índice de fallas y pruebas QA certificadas.</td>
        </tr>
        <tr>
          <td><strong>3. Sincronización Cloud</strong></td>
          <td>Conectar en tiempo real con 5 hojas maestras en Google Sheets mediante Webhooks y Google Apps Script.</td>
          <td>Persistencia total de datos, respaldo continuo y acceso sin servidores costosos.</td>
        </tr>
        <tr>
          <td><strong>4. Control de Tiempos &amp; SLA</strong></td>
          <td>Calcular automáticamente los días transcurridos vs fecha límite de entrega (deadline) y alertar desviaciones.</td>
          <td>Cumplimiento puntual de metas y prevención proactiva de cuellos de botella.</td>
        </tr>
        <tr>
          <td><strong>5. Soporte en Planta</strong></td>
          <td>Canalizar novedades y fallas desde las terminales industriales hacia el ingeniero asignado con telemetría en vivo.</td>
          <td>Resolución ágil de incidencias técnicas en líneas de producción activas.</td>
        </tr>
      </tbody>
    </table>
  </div>

  <div class="content-box no-break">
    <h4>Tabla de Contenido Oficial</h4>
    <table class="doc-table">
      <thead>
        <tr>
          <th style="width: 15%;">Sección</th>
          <th style="width: 45%;">Módulo Funcional</th>
          <th>Propósito &amp; Foco de Supervisión</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>Sección 1</strong></td>
          <td>Inicio / Dashboard General</td>
          <td>KPIs globales, velocímetro de avance, cuotas semanales y portafolio interactivo.</td>
        </tr>
        <tr>
          <td><strong>Sección 2</strong></td>
          <td>Aplicativos &amp; Ciclo de Vida SDLC</td>
          <td>Gobernanza de las 6 etapas ponderadas, acordeones modulares y auditoría técnica.</td>
        </tr>
        <tr>
          <td><strong>Sección 3</strong></td>
          <td>Tareas &amp; Asignaciones Operativas</td>
          <td>Carpetas individuales por desarrollador, semáforo de estados y cálculo de tiempos.</td>
        </tr>
        <tr>
          <td><strong>Sección 4</strong></td>
          <td>Cronograma &amp; Calendario de Entregas</td>
          <td>Vistas mes/semana/día, jornada oficial (6am-1pm), festivos y drag-and-drop.</td>
        </tr>
        <tr>
          <td><strong>Sección 5</strong></td>
          <td>Equipo de Desarrollo &amp; Perfiles</td>
          <td>Capacidad asignada, carga de trabajo, actualización de avatar y roles de usuario.</td>
        </tr>
        <tr>
          <td><strong>Sección 6</strong></td>
          <td>Métricas de Calidad, QA &amp; AQL</td>
          <td>Tablero analítico, índice SLA (94%), dictamen de auditoría y defectos subsanados.</td>
        </tr>
        <tr>
          <td><strong>Sección 7</strong></td>
          <td>Mesa de Ayuda &amp; Soporte Técnico</td>
          <td>Bandeja de tickets de planta, enlace en vivo de terminales y protocolo SLA.</td>
        </tr>
        <tr>
          <td><strong>Sección 8</strong></td>
          <td>Ajustes del Sistema &amp; Motor Cloud</td>
          <td>Ponderaciones SDLC, sincronización con Google Sheets, metas y backups JSON.</td>
        </tr>
        <tr>
          <td><strong>Sección 9</strong></td>
          <td>Credenciales Oficiales &amp; Seguridad</td>
          <td>Matriz de perfiles de usuario, contraseñas protegidas y reseteo por token OTP.</td>
        </tr>
      </tbody>
    </table>
  </div>

  <!-- SECCIÓN 1: INICIO / DASHBOARD GENERAL -->
  <div class="page-break"></div>
  <div class="section-header">
    <div class="section-title-wrap">
      <div class="section-num">1</div>
      <div>
        <h2 class="section-title">Inicio / Dashboard General</h2>
        <div class="section-subtitle">Consola ejecutiva de supervisión de métricas, velocidad y portafolio de sistemas</div>
      </div>
    </div>
    <div class="section-tag">Vista Administrador &amp; Equipo</div>
  </div>

  <div class="content-box">
    <h4>1.1. Resumen Ejecutivo y Barra de KPIs en Vivo</h4>
    <p>
      El Dashboard es la pantalla inicial del sistema. Presenta un panorama consolidado con cálculo dinámico en tiempo real de los <strong>7 Aplicativos Activos</strong>, el porcentaje ponderado general de avance (<strong>56.1%</strong>) y los aplicativos con alertas preventivas. En la parte superior derecha se ubica la barra de herramientas de alta frecuencia: botón de nuevo aplicativo, asignación rápida de tareas, generación de reporte ejecutivo e indicador de conexión a Google Sheets.
    </p>
  </div>

  <div class="figure-container">
    <div class="figure-header">
      <span class="figure-title">Figura 1.1: Panel Superior de Resumen Ejecutivo y Barra de Acciones</span>
      <span class="figure-badge">Dashboard &middot; Vista Superior</span>
    </div>
    <div class="figure-img-wrap">
      <img src="assets/manual/pdf_assets/dashboard_admin_top.jpg" class="figure-img" alt="Dashboard Admin Superior">
    </div>
    <div class="figure-caption">Figura 1.1: Visualización del banner ejecutivo, buscador contextual con atajo (⌘K), chips de estado en vivo y botones de acción rápida.</div>
  </div>

  <div class="content-box no-break">
    <h4>1.2. Velocímetro de Metas y Monitoreo de Sprints</h4>
    <p>
      El bloque de Sprints traduce los avances diarios del equipo en un velocímetro semicircular de alta precisión que compara el avance actual contra la meta trimestral Q4 fijada en el <strong>85%</strong>. Al lado se ubica la tarjeta de <strong>Velocidad del Equipo</strong> con la meta mensual de 25 módulos, ritmo semanal esperado de 8 módulos e indicador de cuota proporcional por ingeniero.
    </p>
  </div>

  <div class="figure-container">
    <div class="figure-header">
      <span class="figure-title">Figura 1.2: Velocímetro de Metas Semanales y Cuotas de Sprints</span>
      <span class="figure-badge">Dashboard &middot; Métricas Ágiles</span>
    </div>
    <div class="figure-img-wrap">
      <img src="assets/manual/pdf_assets/dashboard_admin_sprints.jpg" class="figure-img" alt="Dashboard Admin Sprints">
    </div>
    <div class="figure-caption">Figura 1.2: Velocímetro dinámico de avance trimestral y desglose de módulos entregados por desarrollador durante el sprint en curso.</div>
  </div>

  <div class="figure-container page-break">
    <div class="figure-header">
      <span class="figure-title">Figura 1.3: Modal de Auditoría de Velocidad y Cuota Semanal por Desarrollador</span>
      <span class="figure-badge">Dashboard &middot; Modal de Desglose</span>
    </div>
    <div class="figure-img-wrap">
      <img src="assets/manual/pdf_assets/dashboard_admin_modal_velocidad.jpg" class="figure-img" alt="Modal de Velocidad">
    </div>
    <div class="figure-caption">Figura 1.3: Desglose granular de la meta mensual (25 mods/mes) dividida proporcionalmente según los proyectos asignados a cada ingeniero.</div>
  </div>

  <div class="content-box">
    <h4>1.3. Portafolio Central de Aplicativos</h4>
    <p>
      La tabla central organiza los 7 aplicativos industriales activos de la compañía: <em>Torre de Control</em>, <em>Laboratorio Textil</em>, <em>Geo Ubicación Talleres Satélites</em>, <em>Oficina de Aplicativos</em>, <em>Control de Calidad AQL</em>, <em>Tintorería Industrial</em> y <em>Manufactura de Colchas</em>. Cada fila expone el líder técnico asignado, la fase actual del ciclo de vida, la barra de progreso ponderada y los botones de acción rápida para auditar etapas o acceder a la URL oficial.
    </p>
  </div>

  <div class="figure-container no-break">
    <div class="figure-header">
      <span class="figure-title">Figura 1.4: Portafolio Central de Aplicativos y Estado del Ciclo de Vida</span>
      <span class="figure-badge">Dashboard &middot; Portafolio General</span>
    </div>
    <div class="figure-img-wrap">
      <img src="assets/manual/pdf_assets/dashboard_admin_table.jpg" class="figure-img" alt="Tabla de Portafolio">
    </div>
    <div class="figure-caption">Figura 1.4: Matriz de aplicativos industriales con indicación visual de porcentaje de avance, etapa actual y acceso directo.</div>
  </div>

  <!-- SECCIÓN 2: APLICATIVOS & CICLO DE VIDA SDLC -->
  <div class="page-break"></div>
  <div class="section-header">
    <div class="section-title-wrap">
      <div class="section-num">2</div>
      <div>
        <h2 class="section-title">Aplicativos &amp; Ciclo de Vida SDLC (6 Fases)</h2>
        <div class="section-subtitle">Gobernanza del estándar de desarrollo de software para la industria textil</div>
      </div>
    </div>
    <div class="section-tag">Auditoría Técnica Ponderada</div>
  </div>

  <div class="content-box">
    <h4>2.1. El Estándar Oficial de 6 Fases de STF GROUP</h4>
    <p>
      Cada desarrollo en la organización se rige por un estándar estricto de ingeniería dividido en 6 etapas secuenciales. El avance total se calcula automáticamente sumando el peso porcentual de cada fase aprobada:
    </p>
    <table class="doc-table">
      <thead>
        <tr>
          <th>Fase</th>
          <th>Nombre de la Etapa</th>
          <th style="width: 15%;">Ponderación</th>
          <th>Criterios Obligatorios de Certificación</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><span class="badge badge-blue">Fase 1</span></td>
          <td><strong>Levantamiento &amp; Requisitos</strong></td>
          <td><strong>10%</strong></td>
          <td>Historias de usuario documentadas, alcance técnico acordado con líderes de planta y criterios de aceptación.</td>
        </tr>
        <tr>
          <td><span class="badge badge-purple">Fase 2</span></td>
          <td><strong>Arquitectura &amp; Diseño UI/UX</strong></td>
          <td><strong>15%</strong></td>
          <td>Diagrama de base de datos, flujos de trabajo, wireframes aprobados y prototipos interactivos.</td>
        </tr>
        <tr>
          <td><span class="badge badge-blue">Fase 3</span></td>
          <td><strong>Desarrollo Backend &amp; Lógica Core</strong></td>
          <td><strong>30%</strong></td>
          <td>Modelado de datos, APIs RESTful, reglas de negocio, validaciones y conexión con bases de datos.</td>
        </tr>
        <tr>
          <td><span class="badge badge-yellow">Fase 4</span></td>
          <td><strong>Frontend &amp; Integración de Interfaces</strong></td>
          <td><strong>25%</strong></td>
          <td>Pantallas conectadas, validaciones de usuario, diseño adaptable para tablets de planta y componentes reactivos.</td>
        </tr>
        <tr>
          <td><span class="badge badge-green">Fase 5</span></td>
          <td><strong>Pruebas QA, Seguridad &amp; UAT</strong></td>
          <td><strong>15%</strong></td>
          <td>Pruebas de funcionalidad integral, pruebas de carga, corrección de defectos y validación con operarios de planta.</td>
        </tr>
        <tr>
          <td><span class="badge badge-green">Fase 6</span></td>
          <td><strong>Despliegue &amp; Salida a Producción</strong></td>
          <td><strong>5%</strong></td>
          <td>Pase a producción formal, capacitación operativa, manual de usuario y monitoreo inicial en vivo.</td>
        </tr>
      </tbody>
    </table>
  </div>

  <div class="figure-container">
    <div class="figure-header">
      <span class="figure-title">Figura 2.1: Gestión Integral del Portafolio y Acordeón Desplegado (Fase 1: Levantamiento)</span>
      <span class="figure-badge">Aplicativos &middot; Acordeón Modular</span>
    </div>
    <div class="figure-img-wrap">
      <img src="assets/manual/pdf_assets/aplicativos_admin_etapa1.jpg" class="figure-img" alt="Acordeón Fase 1">
    </div>
    <div class="figure-caption">Figura 2.1: Vista expandida del aplicativo "Torre de Control". Nótese la lista de entregables requeridos para certificar la Fase 1.</div>
  </div>

  <div class="figure-container page-break">
    <div class="figure-header">
      <span class="figure-title">Figura 2.2: Modal de Auditoría y Certificación de Fases SDLC</span>
      <span class="figure-badge">Aplicativos &middot; Certificación de Calidad</span>
    </div>
    <div class="figure-img-wrap">
      <img src="assets/manual/pdf_assets/aplicativos_admin_modal_fases.jpg" class="figure-img" alt="Modal de Fases">
    </div>
    <div class="figure-caption">Figura 2.2: Modal exclusivo de la Dirección de Aplicativos para revisar los entregables técnicos, calificar y aprobar el paso a la siguiente etapa.</div>
  </div>

  <div class="figure-container no-break">
    <div class="figure-header">
      <span class="figure-title">Figura 2.3: Supervisión de Etapas 2 y 3: Lógica Core y Frontend</span>
      <span class="figure-badge">Aplicativos &middot; Desarrollo Avanzado</span>
    </div>
    <div class="figure-img-wrap">
      <img src="assets/manual/pdf_assets/aplicativos_admin_etapas2_3.jpg" class="figure-img" alt="Etapas 2 y 3">
    </div>
    <div class="figure-caption">Figura 2.3: Inspección detallada del avance en Backend (30%) y Frontend (25%), con cálculo acumulado de progreso técnico.</div>
  </div>

  <!-- SECCIÓN 3: TAREAS & ASIGNACIONES OPERATIVAS -->
  <div class="page-break"></div>
  <div class="section-header">
    <div class="section-title-wrap">
      <div class="section-num">3</div>
      <div>
        <h2 class="section-title">Tareas &amp; Asignaciones Operativas</h2>
        <div class="section-subtitle">Supervisión en vivo, cálculo dinámico de días transcurridos y control de carpetas</div>
      </div>
    </div>
    <div class="section-tag">Gestión de Sprints Diarios</div>
  </div>

  <div class="content-box">
    <h4>3.1. Arquitectura de Carpetas por Desarrollador</h4>
    <p>
      El módulo de Tareas organiza las asignaciones del equipo en carpetas individuales por cada ingeniero (<em>Jose Guzman, Juan David, Esteban Escobar, Jhon Eyder y Edwin Diaz</em>). Esta estructura permite colapsar o expandir la carga de trabajo en un solo clic, visualizando al instante la cantidad de tareas asignadas, el porcentaje de cumplimiento y los compromisos en riesgo.
    </p>
  </div>

  <div class="figure-container">
    <div class="figure-header">
      <span class="figure-title">Figura 3.1: Vista Consolidada de Carpetas de Desarrolladores</span>
      <span class="figure-badge">Tareas &middot; Carpetas de Equipo</span>
    </div>
    <div class="figure-img-wrap">
      <img src="assets/manual/pdf_assets/tareas_admin_carpetas.jpg" class="figure-img" alt="Carpetas de Tareas">
    </div>
    <div class="figure-caption">Figura 3.1: Vista agrupada por carpetas con contadores en tiempo real de tareas pendientes, vencidas y porcentaje de efectividad.</div>
  </div>

  <div class="content-box no-break">
    <h4>3.2. Cálculo Dinámico de Tiempos y Semáforo de Riesgo</h4>
    <p>
      El motor del sistema ejecuta un algoritmo automático de auditoría temporal:
    </p>
    <div class="steps-grid">
      <div class="step-card">
        <div class="step-badge" style="background: #f59e0b;">AM</div>
        <div class="step-text">
          <h5>Amarillo &mdash; Asignada / En Proceso</h5>
          <p>La tarea se encuentra dentro de los plazos establecidos y el tiempo transcurrido es menor al 75% del margen total fijado.</p>
        </div>
      </div>
      <div class="step-card">
        <div class="step-badge" style="background: #10b981;">VE</div>
        <div class="step-text">
          <h5>Verde &mdash; Auditada / Cumplida</h5>
          <p>La funcionalidad ha sido entregada, probada satisfactoriamente y calificada con 100% de cumplimiento por el administrador.</p>
        </div>
      </div>
      <div class="step-card">
        <div class="step-badge" style="background: #ef4444;">RO</div>
        <div class="step-text">
          <h5>Rojo &mdash; En Riesgo / Vencida</h5>
          <p>La fecha de entrega (deadline) ha caducado o faltan menos de 2 días hábiles y el avance registrado es inferior al 80%.</p>
        </div>
      </div>
      <div class="step-card">
        <div class="step-badge" style="background: #6366f1;">AU</div>
        <div class="step-text">
          <h5>Auditoría Técnica Directa</h5>
          <p>Cada tarea desplegada permite recalificar, reasignar fecha, modificar responsable o emitir retroalimentación técnica inmediata.</p>
        </div>
      </div>
    </div>
  </div>

  <div class="figure-container page-break">
    <div class="figure-header">
      <span class="figure-title">Figura 3.2: Despliegue de Asignaciones y Control Dinámico de Tiempos</span>
      <span class="figure-badge">Tareas &middot; Tareas Expandidas</span>
    </div>
    <div class="figure-img-wrap">
      <img src="assets/manual/pdf_assets/tareas_admin_desplegada.jpg" class="figure-img" alt="Tareas Desplegadas">
    </div>
    <div class="figure-caption">Figura 3.2: Despliegue de la carpeta de Juan David mostrando el detalle de tareas, horas estimadas vs invertidas y botón de acción directa.</div>
  </div>

  <!-- SECCIÓN 4: CRONOGRAMA & CALENDARIO DE ENTREGAS -->
  <div class="page-break"></div>
  <div class="section-header">
    <div class="section-title-wrap">
      <div class="section-num">4</div>
      <div>
        <h2 class="section-title">Cronograma &amp; Calendario de Entregas</h2>
        <div class="section-subtitle">Sincronización con la jornada laboral oficial de planta STF y planificación temporal</div>
      </div>
    </div>
    <div class="section-tag">Agenda &middot; Jornada 7h/día</div>
  </div>

  <div class="content-box">
    <h4>4.1. Parámetros de la Jornada Laboral STF</h4>
    <p>
      El calendario interactivo de la plataforma fue diseñado contemplando rigurosamente los lineamientos de jornada laboral de STF GROUP:
    </p>
    <ul style="margin-left: 20px; font-size: 8.5pt; color: #334155; line-height: 1.6;">
      <li><strong>Horario Oficial:</strong> Lunes a Sábado de 6:00 AM a 1:00 PM (Turno matutino de 7 horas continuas de ingeniería).</li>
      <li><strong>Días de Descanso:</strong> Domingos no laborables (marcados con patrón gris diagonal).</li>
      <li><strong>Días Festivos Nacionales:</strong> Resaltados con sombreado rojo y franjas oblicuas distintivas (sin cómputo de horas hábiles).</li>
      <li><strong>Día Actual en Vivo:</strong> Enmarcado con borde dorado reflectante y etiqueta dorada superior.</li>
      <li><strong>Compromisos y Entregas:</strong> Resaltados con contorno verde esmeralda y badges detallados de reunión y horario.</li>
    </ul>
  </div>

  <div class="figure-container">
    <div class="figure-header">
      <span class="figure-title">Figura 4.1: Vista Mensual Interactiva con Jornada Laboral STF</span>
      <span class="figure-badge">Calendario &middot; Vista Mes</span>
    </div>
    <div class="figure-img-wrap">
      <img src="assets/manual/pdf_assets/calendario_admin_mes.jpg" class="figure-img" alt="Calendario Vista Mes">
    </div>
    <div class="figure-caption">Figura 4.1: Malla mensual con festivos nacionales coloreados en rojo, domingos de descanso en gris y día activo en amarillo.</div>
  </div>

  <div class="figure-container page-break">
    <div class="figure-header">
      <span class="figure-title">Figura 4.2: Vista Semanal de Compromisos y Franjas Horarias</span>
      <span class="figure-badge">Calendario &middot; Vista Semana</span>
    </div>
    <div class="figure-img-wrap">
      <img src="assets/manual/pdf_assets/calendario_admin_semana.jpg" class="figure-img" alt="Calendario Vista Semana">
    </div>
    <div class="figure-caption">Figura 4.2: Vista semanal con desglose de compromisos técnicos agendados entre las 6:00 AM y la 1:00 PM por cada desarrollador.</div>
  </div>

  <div class="figure-container">
    <div class="figure-header">
      <span class="figure-title">Figura 4.3: Vista Diaria de Operación y Agenda Puntual</span>
      <span class="figure-badge">Calendario &middot; Vista Día</span>
    </div>
    <div class="figure-img-wrap">
      <img src="assets/manual/pdf_assets/calendario_admin_dia.jpg" class="figure-img" alt="Calendario Vista Día">
    </div>
    <div class="figure-caption">Figura 4.3: Inspección específica de la jornada diaria seleccionada, mostrando disponibilidad horaria y tareas programadas.</div>
  </div>

  <div class="figure-container page-break">
    <div class="figure-header">
      <span class="figure-title">Figura 4.4: Modal de Creación e Inspección de Tareas en Calendario</span>
      <span class="figure-badge">Calendario &middot; Gestión de Eventos</span>
    </div>
    <div class="figure-img-wrap">
      <img src="assets/manual/pdf_assets/calendario_admin_modal_tarea.jpg" class="figure-img" alt="Modal de Tarea en Calendario">
    </div>
    <div class="figure-caption">Figura 4.4: Modal para registrar o editar compromisos directamente desde la cuadrícula del calendario con sincronización inmediata.</div>
  </div>

  <!-- SECCIÓN 5: EQUIPO DE DESARROLLO & PERFILES -->
  <div class="section-header">
    <div class="section-title-wrap">
      <div class="section-num">5</div>
      <div>
        <h2 class="section-title">Equipo de Desarrollo &amp; Perfiles</h2>
        <div class="section-subtitle">Directorio oficial de talento, balanceo de capacidad y personalización de perfiles</div>
      </div>
    </div>
    <div class="section-tag">Talento &amp; Gobernanza</div>
  </div>

  <div class="content-box">
    <h4>5.1. Directorio Activo de Ingenieros de Software</h4>
    <p>
      El módulo de Equipo presenta las tarjetas de perfil de los integrantes de la Oficina de Aplicativos. Cada tarjeta detalla el rol asignado (Super Admin o Desarrollador), la cantidad de aplicativos a cargo, las tareas activas en curso, el índice de cumplimiento acumulado y los canales oficiales de contacto corporativo.
    </p>
  </div>

  <div class="figure-container">
    <div class="figure-header">
      <span class="figure-title">Figura 5.1: Directorio Activo de Ingenieros de Software</span>
      <span class="figure-badge">Equipo &middot; Directorio General</span>
    </div>
    <div class="figure-img-wrap">
      <img src="assets/manual/pdf_assets/desarrolladores.jpg" class="figure-img" alt="Directorio de Equipo">
    </div>
    <div class="figure-caption">Figura 5.1: Vista del equipo de ingeniería con métricas de capacidad disponible y acceso a actualización de datos.</div>
  </div>

  <div class="figure-container page-break">
    <div class="figure-header">
      <span class="figure-title">Figura 5.2: Modal de Actualización de Fotografía de Perfil (Vista Admin)</span>
      <span class="figure-badge">Equipo &middot; Gestión de Avatar</span>
    </div>
    <div class="figure-img-wrap">
      <img src="assets/manual/pdf_assets/equipo_admin_modal_foto.jpg" class="figure-img" alt="Modal Foto de Perfil">
    </div>
    <div class="figure-caption">Figura 5.2: Modal interactivo para subir fotografías de perfil (JPG/PNG con auto-recorte circular) o seleccionar avatares oficiales.</div>
  </div>

  <!-- SECCIÓN 6: MÉTRICAS DE CALIDAD, QA & AQL -->
  <div class="section-header">
    <div class="section-title-wrap">
      <div class="section-num">6</div>
      <div>
        <h2 class="section-title">Métricas de Calidad, QA &amp; AQL</h2>
        <div class="section-subtitle">Supervisión de estabilidad de despliegues, defectos de software y auditoría de planta</div>
      </div>
    </div>
    <div class="section-tag">Analítica &amp; Calidad</div>
  </div>

  <div class="content-box">
    <h4>6.1. Indicadores Clave de Desempeño (KPIs)</h4>
    <p>
      El sistema cuenta con un motor analítico avanzado que monitorea la calidad del software entregado a los talleres industriales:
    </p>
    <div class="steps-grid">
      <div class="step-card">
        <div class="step-badge">01</div>
        <div class="step-text">
          <h5>Sistemas Auditados: 7 Aplicativos</h5>
          <p>Consolidado general de soluciones tecnológicas activas en la compañía bajo supervisión continua.</p>
        </div>
      </div>
      <div class="step-card">
        <div class="step-badge">02</div>
        <div class="step-text">
          <h5>Avance Ponderado: 56.0%</h5>
          <p>Progreso promedio ponderado según la suma oficial de las 6 etapas del ciclo de vida SDLC.</p>
        </div>
      </div>
      <div class="step-card">
        <div class="step-badge">03</div>
        <div class="step-text">
          <h5>Incidencias QA: 85 Detectadas</h5>
          <p>Total de defectos reportados durante pruebas, con <strong>67 subsanadas (79%)</strong> previo al pase a producción.</p>
        </div>
      </div>
      <div class="step-card">
        <div class="step-badge">04</div>
        <div class="step-text">
          <h5>Índice de Eficiencia SLA: 94%</h5>
          <p>Porcentaje de entregas y requerimientos técnicos atendidos estrictamente dentro de los plazos acordados.</p>
        </div>
      </div>
    </div>
  </div>

  <div class="figure-container">
    <div class="figure-header">
      <span class="figure-title">Figura 6.1: Tablero Central de Métricas de Calidad y KPIs de Rendimiento</span>
      <span class="figure-badge">Métricas &middot; KPIs en Vivo</span>
    </div>
    <div class="figure-img-wrap">
      <img src="assets/manual/pdf_assets/metricas_admin_kpis.jpg" class="figure-img" alt="Métricas KPIs">
    </div>
    <div class="figure-caption">Figura 6.1: Barra de tarjetas con KPIs clave de calidad, volumen de incidencias y cumplimiento de acuerdos de nivel de servicio (SLA).</div>
  </div>

  <div class="figure-container page-break">
    <div class="figure-header">
      <span class="figure-title">Figura 6.2: Gráficas Analíticas de Distribución, Incidencias y Balanceo</span>
      <span class="figure-badge">Métricas &middot; Gráficas Comparativas</span>
    </div>
    <div class="figure-img-wrap">
      <img src="assets/manual/pdf_assets/metricas_admin_graficas.jpg" class="figure-img" alt="Métricas Gráficas">
    </div>
    <div class="figure-caption">Figura 6.2: Gráfica de dona de avance por aplicativo, barras comparativas de incidencias detectadas vs resueltas y balance de carga por ingeniero.</div>
  </div>

  <!-- SECCIÓN 7: MESA DE AYUDA & SOPORTE TÉCNICO -->
  <div class="section-header">
    <div class="section-title-wrap">
      <div class="section-num">7</div>
      <div>
        <h2 class="section-title">Mesa de Ayuda &amp; Soporte Técnico</h2>
        <div class="section-subtitle">Recepción de novedades de planta, enlace en vivo de terminales y protocolo SLA</div>
      </div>
    </div>
    <div class="section-tag">Soporte &middot; Telemetría en Vivo</div>
  </div>

  <div class="content-box">
    <h4>7.1. Conectividad en Tiempo Real con Planta Industrial</h4>
    <p>
      El módulo de Soporte Técnico opera como un puente directo entre los operarios y líderes de taller en planta y el equipo de ingenieros de software. Cuenta con un monitor de <strong>Telemetría en Vivo</strong> conectado permanentemente a <strong>7 Terminales de Planta</strong> (Corte, Confección, Tintorería, Laboratorio, Calidad, etc.). Al reportarse una falla o sugerencia de mejora, el sistema auto-enruta el ticket al desarrollador responsable del aplicativo afectado.
    </p>
  </div>

  <div class="figure-container no-break">
    <div class="figure-header">
      <span class="figure-title">Figura 7.1: Bandeja Global de Solicitudes y Telemetría de Planta</span>
      <span class="figure-badge">Soporte &middot; Bandeja de Tickets</span>
    </div>
    <div class="figure-img-wrap">
      <img src="assets/manual/pdf_assets/soporte_admin_bandeja.jpg" class="figure-img" alt="Bandeja de Soporte">
    </div>
    <div class="figure-caption">Figura 7.1: Bandeja de tickets en vivo con monitor de terminales industriales, indicador de estado (Pendiente, Aceptada, Rechazada) y auto-enrutamiento a Juan David.</div>
  </div>

  <!-- SECCIÓN 8: AJUSTES DEL SISTEMA & MOTOR CLOUD -->
  <div class="page-break"></div>
  <div class="section-header">
    <div class="section-title-wrap">
      <div class="section-num">8</div>
      <div>
        <h2 class="section-title">Ajustes del Sistema &amp; Motor Cloud</h2>
        <div class="section-subtitle">Gobernanza de ponderaciones SDLC, sincronización con Google Sheets y respaldos</div>
      </div>
    </div>
    <div class="section-tag">Configuración &middot; Cloud Engine</div>
  </div>

  <div class="content-box">
    <h4>8.1. Gobernanza SDLC y Sincronización con Google Sheets</h4>
    <p>
      En este apartado la Dirección de Aplicativos puede calibrar los porcentajes de ponderación de cada una de las 6 etapas del ciclo de vida del software (asegurando siempre una suma matemática exacta del 100%). Asimismo, se visualiza el estado de enlace con las <strong>5 Hojas Maestras de Google Sheets</strong>: <em>USUARIOS</em>, <em>SISTEMAS_WEB</em>, <em>BITACORA_HISTORIAL</em>, <em>CONTROL_TAREAS</em> y <em>PORTAFOLIO_SISTEMAS</em>.
    </p>
  </div>

  <div class="figure-container">
    <div class="figure-header">
      <span class="figure-title">Figura 8.1: Gobernanza del Ciclo de Vida y Conectividad Google Sheets</span>
      <span class="figure-badge">Ajustes &middot; Gobernanza Cloud</span>
    </div>
    <div class="figure-img-wrap">
      <img src="assets/manual/pdf_assets/ajustes_admin_gobernanza_sheets.jpg" class="figure-img" alt="Ajustes Gobernanza Sheets">
    </div>
    <div class="figure-caption">Figura 8.1: Panel de ponderación de fases y monitor de conectividad bidireccional con las 5 pestañas de la base de datos cloud en Google Sheets.</div>
  </div>

  <div class="content-box no-break">
    <h4>8.2. Metas de Sprints, Benchmarks y Bóveda de Respaldo</h4>
    <p>
      El bloque de metas permite definir los umbrales de ingeniería que alimentan los velocímetros y gráficas del sistema: meta mensual de 25 módulos, meta semanal de sprint de 8 módulos, objetivo global trimestral del 85% y alerta preventiva SLA fijada en 5 días hábiles. Al lado se ubica la <strong>Bóveda de Respaldo</strong> que permite descargar instantáneamente copias completas de la base en formato JSON o exportar inventarios ejecutivos en CSV para auditoría.
    </p>
  </div>

  <div class="figure-container page-break">
    <div class="figure-header">
      <span class="figure-title">Figura 8.2: Metas de Sprints, Benchmarks y Bóveda de Respaldo</span>
      <span class="figure-badge">Ajustes &middot; Metas &amp; Bóveda</span>
    </div>
    <div class="figure-img-wrap">
      <img src="assets/manual/pdf_assets/ajustes_admin_metas_boveda.jpg" class="figure-img" alt="Ajustes Metas Boveda">
    </div>
    <div class="figure-caption">Figura 8.2: Configuración de umbrales cuantitativos de entrega y botones para descarga de snapshots JSON y resguardo de datos.</div>
  </div>

  <!-- SECCIÓN 9: CREDENCIALES OFICIALES, SEGURIDAD & ROLES -->
  <div class="section-header">
    <div class="section-title-wrap">
      <div class="section-num">9</div>
      <div>
        <h2 class="section-title">Credenciales Oficiales, Seguridad &amp; Roles</h2>
        <div class="section-subtitle">Mecanismos de autenticación, control de accesos y recuperación mediante token OTP</div>
      </div>
    </div>
    <div class="section-tag">Seguridad &amp; Accesos</div>
  </div>

  <div class="content-box">
    <h4>9.1. Matriz Oficial de Perfiles y Accesos</h4>
    <p>
      La plataforma opera bajo un modelo de control de acceso basado en roles (RBAC) con dos perfiles claramente diferenciados:
    </p>
    <table class="doc-table">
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
          <td><span class="badge badge-green">Acceso Total</span> Puede crear, renombrar, asignar líderes y archivar.</td>
          <td><span class="badge badge-yellow">Lectura</span> Solo visualiza información de los sistemas que lidera.</td>
        </tr>
        <tr>
          <td><strong>Certificar Fases SDLC</strong></td>
          <td><span class="badge badge-green">Exclusivo</span> Aprueba formalmente el paso de etapa y emite calificación.</td>
          <td><span class="badge badge-red">Restringido</span> Carga entregables técnicos pero no puede autocalificarse.</td>
        </tr>
        <tr>
          <td><strong>Asignar &amp; Reasignar Tareas</strong></td>
          <td><span class="badge badge-green">Acceso Total</span> Distribuye tareas entre los 5 desarrolladores y fija plazos.</td>
          <td><span class="badge badge-blue">Gestión Propia</span> Actualiza estado de sus tareas (En Proceso / Cumplida).</td>
        </tr>
        <tr>
          <td><strong>Mesa de Soporte de Planta</strong></td>
          <td><span class="badge badge-green">Bandeja Global</span> Puede reasignar tickets, aceptar, rechazar o eliminar.</td>
          <td><span class="badge badge-blue">Bandeja Asignada</span> Resuelve solicitudes técnicas remitidas a su nombre.</td>
        </tr>
        <tr>
          <td><strong>Ajustes del Sistema &amp; Cloud</strong></td>
          <td><span class="badge badge-green">Exclusivo</span> Calibra ponderaciones, metas de sprint y descargas JSON.</td>
          <td><span class="badge badge-red">Oculto</span> No tiene visibilidad del panel de ajustes globales.</td>
        </tr>
      </tbody>
    </table>
  </div>

  <div class="content-box no-break">
    <h4>9.2. Mecanismo de Seguridad y Recuperación de Contraseña Olvidada</h4>
    <p>
      Las contraseñas de todos los usuarios se encuentran resguardadas y no se pierden durante las sincronizaciones con Google Sheets. En caso de olvido de clave, la plataforma cuenta con un flujo blindado de auto-recuperación vía correo corporativo mediante código OTP:
    </p>
    <div class="steps-grid">
      <div class="step-card">
        <div class="step-badge">01</div>
        <div class="step-text">
          <h5>Solicitud de Código OTP</h5>
          <p>En la pantalla de login el usuario pulsa <em>"¿Olvidaste tu contraseña?"</em> e ingresa su usuario o correo corporativo STF.</p>
        </div>
      </div>
      <div class="step-card">
        <div class="step-badge">02</div>
        <div class="step-text">
          <h5>Despacho por MailApp</h5>
          <p>El backend de Google Apps Script genera un token numérico aleatorio de 6 dígitos con vigencia de 15 minutos y lo envía a su Gmail.</p>
        </div>
      </div>
      <div class="step-card">
        <div class="step-badge">03</div>
        <div class="step-text">
          <h5>Validación del Token</h5>
          <p>El usuario introduce el código de 6 dígitos en el modal interactivo de la plataforma para verificar su identidad corporativa.</p>
        </div>
      </div>
      <div class="step-card">
        <div class="step-badge">04</div>
        <div class="step-text">
          <h5>Nueva Contraseña &amp; Sincronización</h5>
          <p>El usuario define su nueva clave, la cual se actualiza de forma instantánea en Google Sheets y en la sesión local.</p>
        </div>
      </div>
    </div>
  </div>

  <div class="doc-footer no-break">
    <div>
      <strong>STF GROUP S.A.</strong> &middot; Documento Oficial de Ingeniería de Software y Operaciones
    </div>
    <div>
      Oficina de Aplicativos &middot; Dirección de Aplicativos &middot; Página Oficial
    </div>
  </div>

</body>
</html>
"""

with open("manual_document.html", "w", encoding="utf-8") as f:
    f.write(html_content)

print("manual_document.html generated successfully!")
