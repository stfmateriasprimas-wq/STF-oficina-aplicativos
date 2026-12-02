/**
 * ============================================================================
 * STF GROUP · MANUAL DE OPERACIONES Y CENTRO DE AYUDA POR ROLES (VISTA NATIVA)
 * ============================================================================
 * Manual oficial embebido de forma nativa en la plataforma (view-manual),
 * adaptado dinámicamente al rol de sesión (Administrador vs. Desarrollador),
 * con datos reales de sistemas y equipo en vivo, capturas auténticas de pantalla,
 * paso a paso detallado por interfaz y botón para exportar el PDF oficial.
 */

let manualActiveTab = 'dashboard';
let manualSimulatedRole = null; // null: usa rol real; 'admin' | 'desarrollador'
let manualSimulatedDevUsername = null; // null: usa desarrollador logueado
let manualVideoEditingTab = null; // tabKey actualmente en edición por el Admin

const MANUAL_VIDEO_STORAGE_KEY = 'STF_MANUAL_DRIVE_VIDEOS_V1';

// Únicamente los 7 apartados operativos habilitados para Video Instructivo (Google Drive)
const MANUAL_VIDEO_SECTIONS = {
  dashboard:  { title: '1. Inicio (Panel de Ingeniería / Estado de Desarrollo)', defaultSub: 'Recorrido guiado del dashboard, Curva S, métricas de sprints y notificaciones.' },
  projects:   { title: '2. Aplicativos (Portafolio y Fases SDLC)', defaultSub: 'Cómo supervisar macro-etapas, auditar las 6 fases y promover sistemas a producción.' },
  tasks:      { title: '3. Tareas (Entregables y Rúbrica de Calidad)', defaultSub: 'Gestión de carpetas por ingeniero, bitácoras de entrega y calificación técnica.' },
  calendar:   { title: '4. Calendario (Entregas y Jornada Laboral STF)', defaultSub: 'Uso de vistas Mes/Semana/Día, festivos automáticos y reprogramación Drag & Drop.' },
  developers: { title: '5. Equipo (Directorio y Perfiles)', defaultSub: 'Gestión de desarrolladores, sincronización con Sheets y actualización de foto.' },
  analytics:  { title: '6. Métricas (Calidad QA y Balanceo de Carga)', defaultSub: 'Lectura de incidencias QA, cobertura digital de planta y capacidad por ingeniero.' },
  support:    { title: '7. Soporte Técnico (Mesa de Ayuda y Telemetría)', defaultSub: 'Atención de solicitudes de planta, dictámenes en vivo y control de SLA.' }
};

function loadManualVideoStore() {
  try {
    const raw = localStorage.getItem(MANUAL_VIDEO_STORAGE_KEY);
    return raw ? JSON.parse(raw) : {};
  } catch (e) {
    return {};
  }
}

function saveManualVideoStore(store) {
  try {
    localStorage.setItem(MANUAL_VIDEO_STORAGE_KEY, JSON.stringify(store || {}));
  } catch (e) {}
}

/**
 * Convierte cualquier enlace compartido de Google Drive (o YouTube como respaldo)
 * en URL embebible directa para reproducir dentro del aplicativo sin salir.
 */
function parseManualVideoUrl(rawUrl) {
  const clean = String(rawUrl || '').trim();
  if (!clean) return null;

  // 1. Google Drive: /file/d/FILE_ID/..., ?id=FILE_ID, /open?id=FILE_ID, /uc?id=FILE_ID
  const driveFileMatch = clean.match(/drive\.google\.com\/file\/d\/([a-zA-Z0-9_-]{10,})/);
  const driveIdParam = clean.match(/drive\.google\.com\/(?:open|uc)\?[^#]*\bid=([a-zA-Z0-9_-]{10,})/);
  const driveId = (driveFileMatch && driveFileMatch[1]) || (driveIdParam && driveIdParam[1]);
  if (driveId) {
    return {
      provider: 'drive',
      label: 'Google Drive Corporativo',
      embedUrl: `https://drive.google.com/file/d/${driveId}/preview`,
      openUrl: `https://drive.google.com/file/d/${driveId}/view`
    };
  }

  // 2. Respaldo compatible con YouTube si el Admin pega un enlace de YouTube
  const ytWatch = clean.match(/(?:youtube\.com\/watch\?[^#]*v=|youtu\.be\/|youtube\.com\/embed\/)([a-zA-Z0-9_-]{11})/);
  if (ytWatch && ytWatch[1]) {
    return {
      provider: 'youtube',
      label: 'Video Instructivo',
      embedUrl: `https://www.youtube-nocookie.com/embed/${ytWatch[1]}?rel=0`,
      openUrl: `https://www.youtube.com/watch?v=${ytWatch[1]}`
    };
  }

  return null;
}

function getManualVideoEntry(tabKey, isAdminView) {
  const store = loadManualVideoStore();
  const roleKey = isAdminView ? 'admin' : 'dev';
  const sectionEntry = store[tabKey];
  if (!sectionEntry) return null;
  // Prioriza el video específico del perfil; si no existe, usa el general ('both' o 'admin')
  return sectionEntry[roleKey] || sectionEntry.both || sectionEntry.admin || null;
}

function escapeManualAttr(str) {
  return String(str || '').replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
}

function renderManualVideoBlock(tabKey, isAdminView, isRealAdmin) {
  const meta = MANUAL_VIDEO_SECTIONS[tabKey];
  if (!meta) return '';

  const entry = getManualVideoEntry(tabKey, isAdminView);
  const parsed = entry && entry.url ? parseManualVideoUrl(entry.url) : null;
  const isEditing = isRealAdmin && manualVideoEditingTab === tabKey;
  const roleLabel = isAdminView ? 'Administrador' : 'Desarrollador';
  const currentUrl = entry ? (entry.url || '') : '';
  const currentTitle = entry && entry.title ? entry.title : `Video Instructivo · ${meta.title}`;
  const currentDuration = entry && entry.duration ? entry.duration : '';

  const editorHtml = isEditing ? `
    <div class="manual-video-editor">
      <div class="mve-grid">
        <div class="mve-field mve-field-wide">
          <label for="mveUrlInput_${tabKey}">Enlace de Google Drive del Video *</label>
          <input type="url" id="mveUrlInput_${tabKey}" class="mve-input"
            placeholder="https://drive.google.com/file/d/ID_DEL_VIDEO/view?usp=sharing"
            value="${escapeManualAttr(currentUrl)}">
          <span class="mve-hint">En Google Drive, comparte el video como <strong>"Cualquier persona con el enlace (Lector)"</strong> y pega aquí el link. Se reproducirá directamente dentro del sistema.</span>
        </div>
        <div class="mve-field">
          <label for="mveTitleInput_${tabKey}">Título del Video (opcional)</label>
          <input type="text" id="mveTitleInput_${tabKey}" class="mve-input"
            placeholder="Ej: Guía paso a paso de ${escapeManualAttr(meta.title)}"
            value="${escapeManualAttr(entry && entry.title ? entry.title : '')}">
        </div>
        <div class="mve-field">
          <label for="mveDurationInput_${tabKey}">Duración (opcional)</label>
          <input type="text" id="mveDurationInput_${tabKey}" class="mve-input"
            placeholder="Ej: 3 min"
            value="${escapeManualAttr(currentDuration)}">
        </div>
        <div class="mve-field">
          <label for="mveScopeSelect_${tabKey}">Mostrar video en</label>
          <select id="mveScopeSelect_${tabKey}" class="mve-input">
            <option value="both">Ambos perfiles (Admin y Desarrollador)</option>
            <option value="${isAdminView ? 'admin' : 'dev'}">Solo perfil ${roleLabel}</option>
          </select>
        </div>
      </div>
      <div class="mve-actions">
        <button type="button" class="mve-btn-save" onclick="saveManualVideoEntry('${tabKey}', ${isAdminView})">
          <i data-lucide="save"></i>
          <span>Guardar Video</span>
        </button>
        ${parsed ? `
          <button type="button" class="mve-btn-delete" onclick="clearManualVideoEntry('${tabKey}', ${isAdminView})">
            <i data-lucide="trash-2"></i>
            <span>Quitar Video</span>
          </button>
        ` : ''}
        <button type="button" class="mve-btn-cancel" onclick="toggleManualVideoEditor(null)">
          <span>Cancelar</span>
        </button>
      </div>
    </div>
  ` : '';

  if (parsed) {
    return `
      <div class="manual-video-card has-video">
        <div class="manual-video-header">
          <div class="manual-video-title-wrap">
            <div class="manual-video-icon">
              <i data-lucide="play-circle"></i>
            </div>
            <div>
              <div class="manual-video-badges">
                <span class="mv-badge-drive"><i data-lucide="hard-drive"></i> ${parsed.label}</span>
                ${currentDuration ? `<span class="mv-badge-dur"><i data-lucide="clock"></i> ${escapeManualAttr(currentDuration)}</span>` : ''}
              </div>
              <h4 class="manual-video-title">${escapeManualAttr(currentTitle)}</h4>
            </div>
          </div>
          <div class="manual-video-header-actions">
            <a href="${escapeManualAttr(parsed.openUrl)}" target="_blank" rel="noopener noreferrer" class="mv-btn-external" title="Abrir video en una pestaña nueva">
              <i data-lucide="external-link"></i>
              <span>Abrir en Drive</span>
            </a>
            ${isRealAdmin ? `
              <button type="button" class="mv-btn-config" onclick="toggleManualVideoEditor('${tabKey}')" title="Cambiar o quitar el enlace de Google Drive">
                <i data-lucide="settings-2"></i>
                <span>Cambiar Video</span>
              </button>
            ` : ''}
          </div>
        </div>
        ${editorHtml}
        <div class="manual-video-player-wrap">
          <iframe
            src="${escapeManualAttr(parsed.embedUrl)}"
            title="${escapeManualAttr(currentTitle)}"
            allow="autoplay; fullscreen; picture-in-picture"
            allowfullscreen
            loading="lazy"
            referrerpolicy="no-referrer">
          </iframe>
        </div>
      </div>
    `;
  }

  // Estado sin video aún vinculado (espacio limpio y listo para vincular en 1 clic por el Admin)
  return `
    <div class="manual-video-card is-empty">
      <div class="manual-video-header">
        <div class="manual-video-title-wrap">
          <div class="manual-video-icon is-empty">
            <i data-lucide="video"></i>
          </div>
          <div>
            <div class="manual-video-badges">
              <span class="mv-badge-drive"><i data-lucide="hard-drive"></i> Video Instructivo · Google Drive</span>
            </div>
            <h4 class="manual-video-title">Video Instructivo de ${escapeManualAttr(meta.title)}</h4>
            <p class="manual-video-sub">${isRealAdmin
              ? 'Espacio listo para reproducir el video interno desde Google Drive sin salir del aplicativo.'
              : 'Video instructivo de este apartado próximamente disponible por la Dirección de Aplicativos.'}</p>
          </div>
        </div>
        ${isRealAdmin ? `
          <div class="manual-video-header-actions">
            <button type="button" class="mv-btn-add" onclick="toggleManualVideoEditor('${tabKey}')">
              <i data-lucide="plus-circle"></i>
              <span>${isEditing ? 'Ocultar Editor' : 'Vincular Video Drive'}</span>
            </button>
          </div>
        ` : ''}
      </div>
      ${editorHtml}
    </div>
  `;
}

function toggleManualVideoEditor(tabKey) {
  manualVideoEditingTab = (manualVideoEditingTab === tabKey) ? null : tabKey;
  renderManualNativeView();
}

function saveManualVideoEntry(tabKey, isAdminView) {
  const urlInput = document.getElementById(`mveUrlInput_${tabKey}`);
  const titleInput = document.getElementById(`mveTitleInput_${tabKey}`);
  const durationInput = document.getElementById(`mveDurationInput_${tabKey}`);
  const scopeSelect = document.getElementById(`mveScopeSelect_${tabKey}`);

  const rawUrl = (urlInput ? urlInput.value : '').trim();
  const parsed = parseManualVideoUrl(rawUrl);
  if (!parsed) {
    if (typeof showToast === 'function') {
      showToast('⚠️ Pega un enlace válido de Google Drive (ej. https://drive.google.com/file/d/.../view).', 'warning');
    }
    if (urlInput) urlInput.focus();
    return;
  }

  const scope = scopeSelect ? scopeSelect.value : 'both';
  const entry = {
    url: rawUrl,
    title: (titleInput ? titleInput.value : '').trim(),
    duration: (durationInput ? durationInput.value : '').trim(),
    updatedAt: new Date().toISOString()
  };

  const store = loadManualVideoStore();
  if (!store[tabKey]) store[tabKey] = {};
  if (scope === 'both') {
    store[tabKey].both = entry;
    store[tabKey].admin = entry;
    store[tabKey].dev = entry;
  } else {
    store[tabKey][scope] = entry;
  }
  saveManualVideoStore(store);

  manualVideoEditingTab = null;
  renderManualNativeView();
  if (typeof showToast === 'function') {
    showToast('✅ Video instructivo de Google Drive vinculado y listo para reproducir.', 'success');
  }
}

function clearManualVideoEntry(tabKey, isAdminView) {
  const store = loadManualVideoStore();
  if (store[tabKey]) {
    delete store[tabKey];
    saveManualVideoStore(store);
  }
  manualVideoEditingTab = null;
  renderManualNativeView();
  if (typeof showToast === 'function') {
    showToast('🗑️ Video instructivo removido de este apartado.', 'info');
  }
}

window.toggleManualVideoEditor = toggleManualVideoEditor;
window.saveManualVideoEntry = saveManualVideoEntry;
window.clearManualVideoEntry = clearManualVideoEntry;

/**
 * Función principal para renderizar la vista nativa del manual
 */
function renderManualNativeView() {
  const container = document.getElementById('manualNativeContainer');
  if (!container) return;

  // 1. Obtener usuario de sesión real
  let realSession = (typeof getLoggedSessionUser === 'function') ? getLoggedSessionUser() : null;
  if (!realSession) {
    try {
      realSession = JSON.parse(localStorage.getItem('STF_LOGGED_USER') || '{}');
    } catch (e) {
      realSession = { name: 'Edwin Diaz', username: 'ediaz', role: 'admin' };
    }
  }

  const isRealAdmin = (typeof isCurrentSessionAdmin === 'function')
    ? isCurrentSessionAdmin()
    : (realSession.username === 'ediaz' || realSession.role === 'admin');

  // Determinar rol efectivo a visualizar
  const activeRole = manualSimulatedRole || (isRealAdmin ? 'admin' : 'desarrollador');
  const isAdminView = (activeRole === 'admin');

  // Obtener lista completa de sistemas reales
  const allSystems = (window.systemsData && Array.isArray(window.systemsData)) ? window.systemsData :
    (window.apps && Array.isArray(window.apps)) ? window.apps : [];

  // Obtener desarrolladores reales registrados
  const devList = [
    { username: 'jguzman', name: 'Jose Guzman', appsCount: 3, role: 'desarrollador' },
    { username: 'jdavid', name: 'Juan David', appsCount: 1, role: 'desarrollador' },
    { username: 'eescobar', name: 'Esteban Escobar', appsCount: 1, role: 'desarrollador' },
    { username: 'jeyder', name: 'Jhon Eyder (Mocho)', appsCount: 1, role: 'desarrollador' },
    { username: 'ediaz', name: 'Edwin Diaz', appsCount: 1, role: 'admin' }
  ];

  // Si está en modo desarrollador simulado o real, obtener los datos del desarrollador activo
  let activeDev = null;
  if (!isAdminView) {
    if (manualSimulatedDevUsername) {
      activeDev = devList.find(d => d.username === manualSimulatedDevUsername) || devList[0];
    } else if (!isRealAdmin) {
      activeDev = devList.find(d => d.username === realSession.username) || {
        username: realSession.username || 'desarrollador',
        name: realSession.name || 'Desarrollador STF',
        appsCount: 1,
        role: 'desarrollador'
      };
    } else {
      activeDev = devList[0]; // Por defecto Jose Guzman para preview del admin
    }
  }

  // Filtrar aplicativos a cargo según el desarrollador activo
  const devNameForFilter = isAdminView ? (realSession.name || 'Edwin Diaz') : activeDev.name;
  const myAssignedApps = allSystems.filter(a => {
    const lead = String(a.lead || a.Lider_Responsable || a.leader || '').toLowerCase();
    const query = String(devNameForFilter).toLowerCase();
    return lead.includes(query) || lead.includes(query.split(' ')[0]);
  });

  const assignedNames = myAssignedApps.map(a => a.name || a.Nombre_Aplicativo || a.title).join(', ') || 'Sistemas asignados según cronograma';

  // 2. Construir la barra superior de control (Header del manual)
  let topBarHtml = `
    <div class="manual-top-bar">
      <div class="manual-top-left">
        <div class="manual-role-badge ${isAdminView ? 'role-admin' : 'role-dev'}">
          <i data-lucide="${isAdminView ? 'shield-check' : 'code-2'}"></i>
          <span>${isAdminView ? '👑 MODO ADMINISTRADOR (Oficina de Aplicativos)' : `💻 MODO DESARROLLADOR (${activeDev ? activeDev.name : 'Ingeniero'})`}</span>
        </div>
        <div class="manual-session-meta">
          <span class="manual-user-chip">
            <i data-lucide="user"></i>
            <strong>${isAdminView ? realSession.name || 'Edwin Diaz' : activeDev.name}</strong> (${isAdminView ? (realSession.username || 'ediaz') : activeDev.username})
          </span>
          <span class="manual-apps-chip">
            <i data-lucide="layers"></i>
            ${isAdminView ? `Supervisión de ${allSystems.length} Aplicativos Activos` : `${myAssignedApps.length} Aplicativos Asignados: <em>${assignedNames}</em>`}
          </span>
          <span class="manual-sync-chip live-pulse" title="Sincronización en vivo con Google Sheets">
            <span class="pulse-dot"></span>
            Sheets Conectado
          </span>
        </div>
      </div>

      <div class="manual-top-actions">
  `;

  // Acciones exclusivas del Super Admin: alternar vista previa de roles y selector de desarrollador
  if (isRealAdmin) {
    topBarHtml += `
      <div class="manual-admin-role-switcher">
        <button type="button" class="btn-manual-toggle-role ${isAdminView ? '' : 'is-preview'}" onclick="toggleManualRoleView()" title="Alternar entre ver las instrucciones como Administrador o como Desarrollador">
          <i data-lucide="${isAdminView ? 'eye' : 'arrow-left'}"></i>
          <span>${isAdminView ? '👁️ Ver como Desarrollador' : '👑 Volver a Vista Admin'}</span>
        </button>
    `;

    if (!isAdminView) {
      topBarHtml += `
        <select class="manual-dev-selector" onchange="setManualSimulatedDev(this.value)" title="Seleccionar qué desarrollador simular">
          ${devList.map(d => `
            <option value="${d.username}" ${activeDev.username === d.username ? 'selected' : ''}>
              Simular: ${d.name} (${d.appsCount} app${d.appsCount > 1 ? 's' : ''})
            </option>
          `).join('')}
        </select>
      `;
    }

    topBarHtml += `</div>`;
  }

  // Botón directo para Exportar y Descargar el Documento PDF Oficial
  topBarHtml += `
        <a href="assets/manual/Manual_Oficial_STF_Aplicativos.pdf?v=20261130_v5" download="Manual_Oficial_STF_Aplicativos.pdf" class="btn-manual-download-pdf" onclick="handleManualDownloadClick(event)" title="Descargar la documentación oficial completa en archivo PDF (13 páginas · Formato Carta)">
          <i data-lucide="download"></i>
          <span>Exportar Manual PDF Oficial</span>
        </a>
        <button type="button" class="btn-manual-print" onclick="window.print()" title="Imprimir o guardar como PDF en el navegador">
          <i data-lucide="printer"></i>
          <span>Imprimir</span>
        </button>
      </div>
    </div>
  `;

  // 3. Barra de Navegación por Apartados (Pestañas nativas con nombres oficiales del sistema)
  const tabs = [
    { key: 'dashboard', label: '1. Inicio', icon: 'home' },
    { key: 'projects', label: '2. Aplicativos', icon: 'layers' },
    { key: 'tasks', label: '3. Tareas', icon: 'check-square' },
    { key: 'calendar', label: '4. Calendario', icon: 'calendar' },
    { key: 'developers', label: '5. Equipo', icon: 'users' },
    { key: 'analytics', label: '6. Métricas', icon: 'bar-chart-2' },
    { key: 'support', label: '7. Soporte Técnico', icon: 'headphones' },
    { key: 'sheets', label: '8. Ajustes & Cloud', icon: 'settings' },
    { key: 'intro', label: '9. Credenciales', icon: 'key-round' }
  ];

  let navTabsHtml = `
    <div class="manual-nav-tabs">
      ${tabs.map(t => `
        <button type="button" class="manual-tab-pill ${manualActiveTab === t.key ? 'active' : ''}" onclick="switchManualTab('${t.key}')">
          <i data-lucide="${t.icon}"></i>
          <span>${t.label}</span>
        </button>
      `).join('')}
    </div>
  `;

  // 4. Contenido dinámico del apartado activo
  let contentHtml = '';
  switch (manualActiveTab) {
    case 'dashboard':
      contentHtml = renderManualSectionDashboard(isAdminView, allSystems, myAssignedApps, devNameForFilter);
      break;
    case 'projects':
      contentHtml = renderManualSectionProjects(isAdminView, allSystems, myAssignedApps, devNameForFilter);
      break;
    case 'tasks':
      contentHtml = renderManualSectionTasks(isAdminView, allSystems, myAssignedApps, devNameForFilter);
      break;
    case 'calendar':
      contentHtml = renderManualSectionCalendar(isAdminView, devNameForFilter);
      break;
    case 'developers':
      contentHtml = renderManualSectionDevelopers(isAdminView, devList);
      break;
    case 'analytics':
      contentHtml = renderManualSectionAnalytics(isAdminView, allSystems, myAssignedApps, devNameForFilter);
      break;
    case 'support':
      contentHtml = renderManualSectionSupport(isAdminView, devNameForFilter, myAssignedApps);
      break;
    case 'sheets':
      contentHtml = renderManualSectionSheets(isAdminView);
      break;
    case 'intro':
      contentHtml = renderManualSectionIntro(isAdminView, realSession, devNameForFilter, myAssignedApps, allSystems.length);
      break;
    default:
      contentHtml = renderManualSectionDashboard(isAdminView, allSystems, myAssignedApps, devNameForFilter);
  }

  // 4.5 Bloque de Video Instructivo (Google Drive) únicamente en los 7 apartados operativos
  const videoBlockHtml = MANUAL_VIDEO_SECTIONS[manualActiveTab]
    ? renderManualVideoBlock(manualActiveTab, isAdminView, isRealAdmin)
    : '';

  // 5. Inyectar en el contenedor principal
  container.innerHTML = `
    ${topBarHtml}
    ${navTabsHtml}
    <div class="manual-content-body">
      ${videoBlockHtml}
      ${contentHtml}
    </div>
  `;

  // Re-crear iconos de Lucide
  if (window.lucide && typeof window.lucide.createIcons === 'function') {
    try { window.lucide.createIcons(); } catch (e) { }
  }
}

/**
 * Conmuta entre pestañas del manual nativo
 */
function switchManualTab(tabKey) {
  manualActiveTab = tabKey;
  renderManualNativeView();
  // Scroll suave al inicio del manual
  const topEl = document.querySelector('.manual-top-bar');
  if (topEl) {
    topEl.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }
}

/**
 * Permite al Super Admin alternar la vista entre Admin y Desarrollador
 */
function toggleManualRoleView() {
  if (manualSimulatedRole === 'desarrollador') {
    manualSimulatedRole = 'admin';
  } else {
    manualSimulatedRole = 'desarrollador';
  }
  renderManualNativeView();
}

/**
 * Permite al Super Admin seleccionar qué desarrollador simular
 */
function setManualSimulatedDev(username) {
  manualSimulatedDevUsername = username;
  manualSimulatedRole = 'desarrollador';
  renderManualNativeView();
}

/**
 * Notificación y retroalimentación interactiva al descargar el manual PDF oficial
 */
function handleManualDownloadClick(e) {
  if (typeof showToast === 'function') {
    showToast('📥 Descargando Manual Oficial Maestro (13 páginas en formato carta, función por función con capturas 4K y estándares SDLC)...', 'info');
  }
}

/**
 * Función global para invocar la exportación del PDF oficial desde cualquier módulo o botón
 */
function exportManualPDF() {
  const link = document.createElement('a');
  link.href = 'assets/manual/Manual_Oficial_STF_Aplicativos.pdf?v=' + Date.now();
  link.download = 'Manual_Oficial_STF_Aplicativos.pdf';
  document.body.appendChild(link);
  link.click();
  document.body.removeChild(link);
  if (typeof showToast === 'function') {
    showToast('📥 Descargando Manual Oficial Maestro (13 páginas en formato carta, función por función con capturas 4K y estándares SDLC)...', 'info');
  }
}

// ============================================================================
// APARTADO 1: DASHBOARD PRINCIPAL & CURVA DE AVANCE S
// ============================================================================
function renderManualSectionDashboard(isAdmin, allSystems, myApps, userName) {
  const total = allSystems.length || 7;
  const myTotal = myApps.length || 3;

  if (!isAdmin) {
    // VISTA EXCLUSIVA DEL DESARROLLADOR CON CAPTURAS REALES ADJUNTADAS
    return `
      <div class="manual-view-section">
        <div class="manual-header-banner">
          <div class="mhb-title-row">
            <div class="mhb-icon-badge"><i data-lucide="layout-dashboard"></i></div>
            <div>
              <h2>Panel de Ingeniería · Centro de Comando del Desarrollador</h2>
              <p class="mhb-subtitle">
                Guía completa con datos y pantallas auténticas para <strong>${userName}</strong>: control de aplicativos asignados, curva de avance vs estimado, métricas ágiles de sprints y auditoría de fases.
              </p>
            </div>
          </div>
        </div>

        <!-- CAPTURA 1: PANEL SUPERIOR (Kpis, Baraja, Curva S, Ficha Técnica) -->
        <div class="manual-screenshot-card">
          <div class="msc-frame">
            <img src="assets/manual/dashboard_dev_top.png?v=3" alt="Panel Superior del Desarrollador" class="msc-img" title="Clic para ampliar en 4K Ultra HD" />
            <div class="msc-badge-overlay">📸 Figura 1.1 · Vista Superior del Panel de Ingeniería</div>
          </div>
          <div class="msc-footer">
            <div class="msc-caption">
              <strong>Figura 1.1:</strong> Barra de KPIs personales (3 Mis Aplicativos, 0 En Riesgo, 69.3% Promedio General), Baraja interactiva de sistemas, Curva S vs Meta proyectada y tarjetas de carga operativa.
            </div>
            <button type="button" class="btn-zoom-img">
              <i data-lucide="maximize-2"></i> Ver Imagen Completa
            </button>
          </div>
        </div>

        <!-- EXPLICACIÓN PASO A PASO: PANEL SUPERIOR -->
        <div class="manual-guide-block">
          <h3 class="manual-block-title"><i data-lucide="list-ordered"></i> Paso a Paso: Interpretación del Panel Superior</h3>
          <div class="manual-steps-grid">
            <div class="manual-step-card">
              <div class="step-number">01</div>
              <div class="step-body">
                <h4>KPIs Personales del Ingeniero</h4>
                <p>En el extremo superior derecho ves tus indicadores consolidados en tiempo real:</p>
                <ul>
                  <li><strong>Mis Aplicativos:</strong> Conteo de sistemas donde eres líder responsable (${myTotal} asignados).</li>
                  <li><strong>En Riesgo:</strong> Alerta inmediata si alguno de tus sistemas presenta retraso respecto a su fecha límite.</li>
                  <li><strong>Promedio General:</strong> Tu avance ponderado consolidado sumando todas tus fases completadas.</li>
                  <li><strong>Sheets Conectado:</strong> Confirma que tus cambios e hitos provienen de la hoja de cálculo de Google Sheets.</li>
                </ul>
              </div>
            </div>

            <div class="manual-step-card">
              <div class="step-number">02</div>
              <div class="step-body">
                <h4>Baraja de Aplicativos a Cargo (Stacked Deck)</h4>
                <p>En el costado izquierdo se despliegan tus sistemas asignados (ej. <em>GEO UBICACION TALLERES [10%], OFICINA - APLICATIVOS [100%], COLCHAS [98%]</em>):</p>
                <ul>
                  <li>Haz clic en cada pestaña para conmutar el sistema activo en pantalla.</li>
                  <li>El botón del <strong>ojo azul</strong> te permite abrir de inmediato el desglose de fases.</li>
                  <li>Muestra el nivel de prioridad (*Alta / Media / Baja*) y la fecha límite oficial pactada con Dirección de Aplicativos.</li>
                </ul>
              </div>
            </div>

            <div class="manual-step-card">
              <div class="step-number">03</div>
              <div class="step-body">
                <h4>Curva de Avance vs. Estimado</h4>
                <p>Gráfica matemática que compara tu rendimiento frente a la meta proyectada:</p>
                <ul>
                  <li><strong>Línea Continua Púrpura/Naranja:</strong> Tu progreso real acumulado basado en fases aprobadas.</li>
                  <li><strong>Línea Punteada:</strong> La meta estimada que el proyecto debería alcanzar para la fecha actual.</li>
                  <li>Puedes filtrar el rango temporal (*Últimos 30 días, Trimestre, Año*) en la esquina superior derecha.</li>
                </ul>
              </div>
            </div>

            <div class="manual-step-card">
              <div class="step-number">04</div>
              <div class="step-body">
                <h4>Avance Trimestral & Cumplimiento</h4>
                <p>Muestra tu meta del periodo (ej. <em>Q4 Octubre - Diciembre</em>), la barra cápsula de completitud, los módulos entregados (ej. <em>12 de 18</em>), tu fase dominante y tu estado de cumplimiento (<em>En Tiempo +4d</em>).</p>
              </div>
            </div>
          </div>
        </div>

        <!-- CAPTURA 2: VELOCIDAD DE SPRINTS Y TABLA DE SISTEMAS -->
        <div class="manual-screenshot-card">
          <div class="msc-frame">
            <img src="assets/manual/dashboard_dev_bottom.png" alt="Velocidad de Sprints y Tabla de Aplicativos" class="msc-img" title="Clic para ampliar en tamaño completo" />
            <div class="msc-badge-overlay">📸 Figura 1.2 · Velocidad de Sprints y Tabla de Sistemas</div>
          </div>
          <div class="msc-footer">
            <div class="msc-caption">
              <strong>Figura 1.2:</strong> Rendimiento ágil en Sprints (67 Módulos, Mes récord Octubre con 17 mods, 468 hrs invertidas, 95% en tiempo) y tabla detallada de aplicativos asignados.
            </div>
            <button type="button" class="btn-zoom-img">
              <i data-lucide="maximize-2"></i> Ver Imagen Completa
            </button>
          </div>
        </div>

        <!-- EXPLICACIÓN PASO A PASO: VELOCIDAD Y TABLA -->
        <div class="manual-guide-block">
          <h3 class="manual-block-title"><i data-lucide="activity"></i> Paso a Paso: Métricas Ágiles y Tabla de Sistemas</h3>
          <div class="manual-steps-grid">
            <div class="manual-step-card">
              <div class="step-number">05</div>
              <div class="step-body">
                <h4>Velocidad de Entrega (Sprints)</h4>
                <p>Métricas históricas de productividad personal calculadas en los últimos 6 meses:</p>
                <ul>
                  <li><strong>Módulos Entregados:</strong> Conteo total de entregables técnicos completados y aprobados.</li>
                  <li><strong>Mes Récord (Pico Personal):</strong> Tu mejor mes de entrega (ej. <em>Octubre con 17 Módulos, 170% de la meta</em>).</li>
                  <li><strong>Tiempo Total Invertido:</strong> Horas netas de desarrollo industrial (7.0 hrs promedio por entrega con 95% de estabilidad en planta sin incidencias).</li>
                </ul>
              </div>
            </div>

            <div class="manual-step-card">
              <div class="step-number">06</div>
              <div class="step-body">
                <h4>Tabla "Mis Aplicativos Asignados"</h4>
                <p>Desglose fila por fila con el estado operativo de cada software a tu cargo:</p>
                <ul>
                  <li><strong>Aplicativo / Sistema:</strong> Nombre y código STF (ej. <em>GEO UBICACION TALLERES · STF-GEO-04</em>).</li>
                  <li><strong>Fase Actual:</strong> Etapa en desarrollo (ej. <em>2. Arquitectura & Mapas Satelitales</em>).</li>
                  <li><strong>Avance %:</strong> Barra de progreso proporcional a las fases validadas.</li>
                  <li><strong>Estado:</strong> Etiqueta de salud (<em>En Tiempo</em> o <em>Desplegado</em>).</li>
                  <li><strong>Acción "Ver Fases":</strong> Botón que abre el modal de auditoría y certificación.</li>
                </ul>
              </div>
            </div>
          </div>
        </div>

        <!-- CAPTURA 3: MODAL DE FASES PONDERADAS (COLCHAS) -->
        <div class="manual-screenshot-card">
          <div class="msc-frame">
            <img src="assets/manual/dashboard_modal_fases.jpg" alt="Modal de Fases y Ponderación Oficial" class="msc-img" title="Clic para ampliar en tamaño completo" />
            <div class="msc-badge-overlay">📸 Figura 1.3 · Modal de Detalle de Fases y Ponderación Oficial</div>
          </div>
          <div class="msc-footer">
            <div class="msc-caption">
              <strong>Figura 1.3:</strong> Ficha técnica del aplicativo con enlace directo <code>Abrir Sistema Web ↗</code>, fecha límite oficial y desglose matemático de las 6 fases (Ponderación Total 100%).
            </div>
            <button type="button" class="btn-zoom-img">
              <i data-lucide="maximize-2"></i> Ver Imagen Completa
            </button>
          </div>
        </div>

        <!-- EXPLICACIÓN PASO A PASO: MODAL DE FASES -->
        <div class="manual-guide-block">
          <h3 class="manual-block-title"><i data-lucide="check-circle-2"></i> Paso a Paso: Cómo Auditar las Fases de un Aplicativo</h3>
          <div class="manual-steps-grid">
            <div class="manual-step-card">
              <div class="step-number">07</div>
              <div class="step-body">
                <h4>Botón "Abrir Sistema Web ↗"</h4>
                <p>Al hacer clic en este botón verde situado en la esquina superior del modal, se abrirá en una pestaña nueva la aplicación en vivo desplegada en planta para que puedas probarla directamente.</p>
              </div>
            </div>

            <div class="manual-step-card">
              <div class="step-number">08</div>
              <div class="step-body">
                <h4>Cálculo Ponderado de las 6 Fases (Suma 100%)</h4>
                <p>El porcentaje no es inventado; se calcula sumando el peso de cada fase completada:</p>
                <ul>
                  <li><strong>1. Levantamiento & Requisitos:</strong> Peso 10% (Completada).</li>
                  <li><strong>2. Arquitectura & Diseño UI/UX:</strong> Peso 15% (Completada).</li>
                  <li><strong>3. Desarrollo Backend & Lógica Core:</strong> Peso 30% (Completada).</li>
                  <li><strong>4. Frontend & Conexión Planta:</strong> Peso 25% (Completada).</li>
                  <li><strong>5. Pruebas QA con Operarios:</strong> Peso 18% (Completada).</li>
                  <li><strong>6. Salida en Vivo & Certificación Final:</strong> Peso 2% (Pendiente).</li>
                </ul>
                <p style="margin-top:6px; font-weight:700; color:#059669;">Total Acumulado Real: 98% (5 de 6 Fases aprobadas)</p>
              </div>
            </div>
          </div>
        </div>

        <!-- CALLOUT DE PERMISOS DEV -->
        <div class="manual-callout callout-dev">
          <div class="callout-icon"><i data-lucide="shield-alert"></i></div>
          <div class="callout-content">
            <h4>Modo Visual (Solo Lectura) para Desarrolladores</h4>
            <p>
              Como se indica en el banner superior del modal: <em>"Visualización del ciclo de desarrollo. Los avances y fases son auditados y aprobados exclusivamente por la Dirección de Aplicativos."</em> Si completas un entregable, debes reportarlo a la Dirección de Aplicativos para que asigne el dictamen QA correspondiente y el porcentaje se refleje en Google Sheets.
            </p>
          </div>
        </div>
      </div>
    `;
  }

  // VISTA DEL SUPER ADMINISTRADOR (OFICINA DE APLICATIVOS)
  return `
    <div class="manual-view-section">
      <!-- ENCABEZADO BANNER ADMIN -->
      <div class="manual-header-banner">
        <div class="mhb-title-row">
          <div class="mhb-icon-badge"><i data-lucide="layout-dashboard"></i></div>
          <div>
            <h2>Panel de Control Principal (Dashboard Ejecutivo) · Oficina de Aplicativos</h2>
            <p class="mhb-subtitle">
              Supervisión en tiempo real del portafolio completo (${allSystems.length || 7} aplicativos), botones de gestión ejecutiva, curva acumulada S, auditoría de sprints y asignación de ingenieros.
            </p>
          </div>
        </div>
      </div>

      <!-- CAPTURA 1.1: HEADER ACTIONS, BARAJA, CURVA S, OBJETIVO Y TALENTO DEV -->
      <div class="manual-screenshot-card">
        <div class="msc-frame">
          <img src="assets/manual/dashboard_admin_top.png?v=3" alt="Dashboard Ejecutivo y Barra de Acciones de Administración" class="msc-img" title="Clic para ampliar en 4K Ultra HD" />
          <div class="msc-badge-overlay">📸 Figura 1.1 · Panel de Control Principal & Barra de Acciones Ejecutivas</div>
        </div>
        <div class="msc-footer">
          <div class="msc-caption">
            <strong>Figura 1.1:</strong> Vista general del Administrador: botones superiores de gestión (<code>+ Nuevo Aplicativo</code>, <code>Asignar Tarea</code>, <code>Reporte Ejecutivo</code>), Baraja interactiva de sistemas, Curva S vs Meta proyectada, Objetivo Trimestral (56.1%) y módulo de Talento de Aplicativos.
          </div>
          <button type="button" class="btn-zoom-img">
            <i data-lucide="maximize-2"></i> Ver Imagen Completa
          </button>
        </div>
      </div>

      <!-- GUÍA PASO A PASO: FIGURA 1.1 -->
      <div class="manual-guide-block">
        <h3 class="manual-block-title"><i data-lucide="sliders"></i> Guía Paso a Paso: Botones de Gestión y Control del Administrador</h3>
        <div class="manual-steps-grid">
          <div class="manual-step-card">
            <div class="step-number">01</div>
            <div class="step-body">
              <h4>Botón "+ Nuevo Aplicativo" (Alta de Sistemas)</h4>
              <p>Situado en la barra superior azul:</p>
              <ul>
                <li>Abre el modal para registrar un nuevo aplicativo en el portafolio fabril de STF GROUP.</li>
                <li>Permite definir el nombre del sistema, código interno (ej. <code>STF-LAB-03</code>), área técnica (Manufactura, Textil, Talleres, Calidad), desarrollador líder responsable y fecha límite oficial.</li>
                <li>Al guardar, el sistema crea automáticamente la fila correspondiente en la hoja <code>SISTEMAS_WEB</code> de Google Sheets.</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">02</div>
            <div class="step-body">
              <h4>Botón "Asignar Tarea" (Distribución de Carga)</h4>
              <p>Permite asignar requerimientos específicos a los ingenieros:</p>
              <ul>
                <li>Selecciona el aplicativo objetivo y el programador responsable (Jose Guzman, Juan David, Esteban, Mocho, Edwin).</li>
                <li>Asigna el peso porcentual de ponderación de la tarea (ej. <code>15%</code>) y la fecha de entrega oficial.</li>
                <li>El sistema calcula los días hábiles restantes, programa la tarea en el calendario y envía una notificación automática por correo al ingeniero.</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">03</div>
            <div class="step-body">
              <h4>Botón "Reporte Ejecutivo" (Descarga de Informe PDF)</h4>
              <p>Generación formal de informes para gerencia de planta:</p>
              <ul>
                <li>Compila instantáneamente un documento PDF corporativo con el balance de salud del portafolio, avances ponderados, estado de sprints y dictámenes de calidad.</li>
                <li>Incluye la firma oficial de la Dirección de Aplicativos & Proyectos de STF GROUP S.A. listo para imprimir o enviar por correo.</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">04</div>
            <div class="step-body">
              <h4>Módulo "Talento de Aplicativos & Capacidad Operativa"</h4>
              <p>Supervisión y control del equipo de ingeniería:</p>
              <ul>
                <li><strong>Botón "+ Nuevo Dev":</strong> Permite registrar un nuevo programador en el directorio oficial y habilitar sus credenciales de acceso.</li>
                <li><strong>Tarjetas de Desarrolladores:</strong> Muestran la capacidad asignada y avance promedio de cada ingeniero. Al hacer clic sobre una tarjeta, todo el dashboard se filtra para mostrar exclusivamente los sistemas y métricas del ingeniero seleccionado.</li>
                <li><strong>Botón "Ver Ficha Dev":</strong> Abre el expediente técnico del programador activo con sus canales de contacto, estadísticas de calidad y especialidad.</li>
              </ul>
            </div>
          </div>
        </div>
      </div>

      <!-- CAPTURA 1.2: VELOCIDAD DE ENTREGA EN SPRINTS -->
      <div class="manual-screenshot-card">
        <div class="msc-frame">
          <img src="assets/manual/dashboard_admin_sprints.png?v=3" alt="Velocidad de Entrega en Sprints y Comparativa Benchmark" class="msc-img" title="Clic para ampliar en 4K Ultra HD" />
          <div class="msc-badge-overlay">📸 Figura 1.2 · Velocidad de Entrega en Sprints & Comparativa Benchmark</div>
        </div>
        <div class="msc-footer">
          <div class="msc-caption">
            <strong>Figura 1.2:</strong> Monitoreo ágil de Sprints con filtro por ingeniero o consolidado del equipo, comparativa vs línea de Meta Benchmark (6 mods/mes), tarjetas de récord personal (Octubre · 11 mods) y botón interactivo <code>Calendario</code>.
          </div>
          <button type="button" class="btn-zoom-img">
            <i data-lucide="maximize-2"></i> Ver Imagen Completa
          </button>
        </div>
      </div>

      <!-- GUÍA PASO A PASO: FIGURA 1.2 -->
      <div class="manual-guide-block">
        <h3 class="manual-block-title"><i data-lucide="zap"></i> Guía Paso a Paso: Análisis de Velocidad en Sprints y Productividad</h3>
        <div class="manual-steps-grid">
          <div class="manual-step-card">
            <div class="step-number">05</div>
            <div class="step-body">
              <h4>Métricas Clave de Rendimiento Ágil</h4>
              <p>Auditoría de volumen y ritmo de producción de software:</p>
              <ul>
                <li><strong>Módulos Entregados:</strong> Total acumulado en el periodo analizado (ej. <code>43 Módulos · +24.2%</code>).</li>
                <li><strong>Mes Récord (Pico Personal):</strong> Identifica el mes con mayor entrega de entregables (ej. <code>Octubre · 11 Mods · 183% de la meta</code>).</li>
                <li><strong>Tiempo Total Invertido:</strong> Horas de trabajo dedicadas y promedio por entrega (ej. <code>300 hrs · 7.0 hrs/entrega · 91% en tiempo</code>).</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">06</div>
            <div class="step-body">
              <h4>Línea de Meta Benchmark (6 Mods / Mes)</h4>
              <p>Línea horizontal naranja discontinua que establece el estándar de productividad esperado por la Dirección de Aplicativos. Las barras de cada mes muestran si el equipo estuvo en meta (verde), déficit (amarillo) o superávit (azul).</p>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">07</div>
            <div class="step-body">
              <h4>El Botón "Calendario" de Medición Personalizada</h4>
              <p>Junto a los selectores superiores de Sprints, el botón <code>Calendario</code> permite abrir la herramienta avanzada de cálculo de velocidad por rangos de fecha personalizados (explicado en la Figura 1.3).</p>
            </div>
          </div>
        </div>
      </div>

      <!-- CAPTURA 1.3: MODAL DE MEDICIÓN DE VELOCIDAD POR CALENDARIO -->
      <div class="manual-screenshot-card">
        <div class="msc-frame">
          <img src="assets/manual/dashboard_admin_modal_velocidad.png?v=4" alt="Modal de Auditoría Ágil y Calendario de Medición de Velocidad" class="msc-img" title="Clic para ampliar en 4K Ultra HD" />
          <div class="msc-badge-overlay">📸 Figura 1.3 · Modal de Auditoría Ágil: Calendario de Medición de Velocidad</div>
        </div>
        <div class="msc-footer">
          <div class="msc-caption">
            <strong>Figura 1.3:</strong> Modal interactivo de Auditoría Ágil: selector de ingeniero, filtros de períodos rápidos, selector visual de fechas con jornada laboral STF (6:00 AM - 1:00 PM) y botón <code>Aplicar Fechas a Velocidad</code>.
          </div>
          <button type="button" class="btn-zoom-img">
            <i data-lucide="maximize-2"></i> Ver Imagen Completa
          </button>
        </div>
      </div>

      <!-- GUÍA PASO A PASO: FIGURA 1.3 -->
      <div class="manual-guide-block">
        <h3 class="manual-block-title"><i data-lucide="calendar"></i> Guía Paso a Paso: Cómo Medir la Velocidad con el Calendario Interactivo</h3>
        <div class="manual-steps-grid">
          <div class="manual-step-card">
            <div class="step-number">08</div>
            <div class="step-body">
              <h4>Seleccionar el Desarrollador a Auditar</h4>
              <p>En el campo superior <strong>"Medir velocidad de:"</strong> selecciona el ingeniero que deseas evaluar (ej. <em>Jhon Eyder (Mocho)</em>) o elige la opción consolidada de todo el equipo.</p>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">09</div>
            <div class="step-body">
              <h4>Períodos Rápidos de Selección Inmediata</h4>
              <p>Usa los botones rápidos para calcular el rango en un solo clic:</p>
              <ul>
                <li><code>Últimos 15 días</code> · <code>Últimos 30 días</code></li>
                <li><code>Este Mes (Octubre)</code> · <code>Mes Anterior (Septiembre)</code></li>
                <li><code>Últimas 8 semanas</code> · <code>Últimos 3 meses</code></li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">10</div>
            <div class="step-body">
              <h4>Convención de Jornada STF y Rango de Fechas</h4>
              <p>El calendario calcula exclusivamente dentro del horario oficial STF:</p>
              <ul>
                <li><strong>Turno Oficial:</strong> Lunes a Sábados de 6:00 AM a 1:00 PM (7 horas laborables / día).</li>
                <li><strong>Domingos y Festivos:</strong> Aparecen bloqueados y marcados en color naranja/rojo como días libres sin penalización de tiempo.</li>
                <li><strong>Días con Entregas:</strong> Resaltados con punto verde para identificar los días en que el ingeniero liberó módulos con éxito.</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">11</div>
            <div class="step-body">
              <h4>Aplicar o Restablecer el Cálculo</h4>
              <p>Una vez seleccionado el rango (ej. <em>01/10/2026 hasta 28/10/2026</em>), haz clic en el botón azul <strong>"Aplicar Fechas a Velocidad"</strong>. La gráfica de Sprints y los KPIs recalcularán al instante las horas efectivas y módulos culminados en ese intervalo. Para volver a la vista mensual regular, pulsa <strong>"Restablecer a Por Mes"</strong>.</p>
            </div>
          </div>
        </div>
      </div>

      <!-- CAPTURA 1.4: TABLA HORIZONTAL DE SISTEMAS EN DESARROLLO -->
      <div class="manual-screenshot-card">
        <div class="msc-frame">
          <img src="assets/manual/dashboard_admin_table.png?v=3" alt="Tabla Horizontal de Sistemas en Desarrollo y Auditoría de Fases" class="msc-img" title="Clic para ampliar en 4K Ultra HD" />
          <div class="msc-badge-overlay">📸 Figura 1.4 · Tabla Consolidada de Sistemas en Desarrollo & Auditoría de Fases</div>
        </div>
        <div class="msc-footer">
          <div class="msc-caption">
            <strong>Figura 1.4:</strong> Matriz horizontal completa con los 7 sistemas industriales de STF GROUP, líderes asignados, fase técnica en ejecución, barra de avance matemático, estado de cumplimiento y botones de acción <code>Auditar Fases</code>.
          </div>
          <button type="button" class="btn-zoom-img">
            <i data-lucide="maximize-2"></i> Ver Imagen Completa
          </button>
        </div>
      </div>

      <!-- GUÍA PASO A PASO: FIGURA 1.4 -->
      <div class="manual-guide-block">
        <h3 class="manual-block-title"><i data-lucide="table"></i> Guía Paso a Paso: Tabla de Sistemas y Botón "Auditar Fases"</h3>
        <div class="manual-steps-grid">
          <div class="manual-step-card">
            <div class="step-number">12</div>
            <div class="step-body">
              <h4>Estructura de la Matriz de Sistemas</h4>
              <p>Muestra el estado ejecutivo del portafolio en una sola vista:</p>
              <ul>
                <li><strong>Aplicativo / Sistema:</strong> Identificador visual con badge de color y código (ej. <code>TDC · TORRE DE CONTROL</code>, <code>LAB · LABORATORIO</code>, <code>GEO</code>, <code>OFA</code>, <code>CAL</code>, <code>TIN</code>, <code>COL</code>).</li>
                <li><strong>Líder Asignado:</strong> Foto y nombre del ingeniero responsable directo de la entrega.</li>
                <li><strong>Fase Actual:</strong> Hito técnico en desarrollo activo (ej. <em>3. Desarrollo Backend & Integraciones</em>, <em>2. Arquitectura & Diseño UI/UX</em>, <em>5. Pruebas QA</em>).</li>
                <li><strong>Avance Ponderado:</strong> Barra de progreso con porcentaje exacto (25%, 5%, 10%, 100%, 80%, 75%, 98%).</li>
                <li><strong>Estado:</strong> Distintivo de cumplimiento (<em>En Tiempo</em> o <em>Desplegado</em>).</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">13</div>
            <div class="step-body">
              <h4>El Botón "Auditar Fases"</h4>
              <p>Exclusivo del rol Administrador:</p>
              <ul>
                <li>Al hacer clic en <strong>"Auditar Fases"</strong> en cualquiera de las filas, se despliega el modal formal de evaluación técnica.</li>
                <li>Permite calificar cada una de las 6 fases de ingeniería, asignar el dictamen de calidad QA y autorizar la promoción del sistema hacia <em>Puesta en Planta</em> o <em>En Producción</em>.</li>
              </ul>
            </div>
          </div>
        </div>
      </div>

      <!-- CALLOUT FINAL ADMIN -->
      <div class="manual-callout callout-admin">
        <div class="callout-icon"><i data-lucide="eye"></i></div>
        <div class="callout-content">
          <h4>¿Deseas alternar y consultar la vista de tus Desarrolladores?</h4>
          <p>
            Recuerda que puedes utilizar en cualquier momento el botón superior <strong>"👁️ Ver como Desarrollador"</strong>. Podrás verificar exactamente la interfaz visual en modo solo lectura que experimentan Jose Guzman, Juan David, Esteban Escobar o Jhon Eyder al consultar sus aplicativos asignados y tareas.
          </p>
        </div>
      </div>
    </div>
  `;
}

// ============================================================================
// APARTADO 2: PORTAFOLIO DE SISTEMAS INDUSTRIALES & FASES
// ============================================================================
function renderManualSectionProjects(isAdmin, allSystems, myApps, userName) {
  const total = allSystems.length || 7;
  const myTotal = myApps.length || 3;

  if (!isAdmin) {
    // VISTA EXCLUSIVA DEL DESARROLLADOR
    return `
    <div class="manual-view-section">
      <!-- ENCABEZADO OFICIAL DEV -->
      <div class="manual-header-banner">
        <div class="mhb-title-row">
          <div class="mhb-icon-badge"><i data-lucide="layers"></i></div>
          <div>
            <h2>Portafolio de Sistemas Industriales · Vista Desarrollador</h2>
            <p class="mhb-subtitle">
              Consulta de sistemas industriales de planta, seguimiento del ciclo de vida de 6 fases y visualización de aplicativos asignados a <strong>${userName}</strong>.
            </p>
          </div>
        </div>
      </div>

      <!-- CAPTURA 1: ACORDEÓN CERRADO & KPIS SUPERIORES -->
      <div class="manual-screenshot-card">
        <div class="msc-frame">
          <img src="assets/manual/aplicativos_acordeon_cerrado.png?v=3" alt="Portafolio de Sistemas Industriales - Vista Inicial Plegada" class="msc-img" title="Clic para ampliar en 4K Ultra HD" />
          <div class="msc-badge-overlay">📸 Figura 2.1 · KPIs de Cobertura y Acordeón Inicial Plegado</div>
        </div>
        <div class="msc-footer">
          <div class="msc-caption">
            <strong>Figura 2.1:</strong> Las 4 tarjetas de métricas industriales (7 Macro-Sistemas, 4 en Producción, 100.0% En Tiempo, 0 En Riesgo), filtros por área técnica textil y los 3 macro-bloques de estado colapsados por defecto.
          </div>
          <button type="button" class="btn-zoom-img">
            <i data-lucide="maximize-2"></i> Ver Imagen Completa
          </button>
        </div>
      </div>

      <!-- EXPLICACIÓN PASO A PASO: FIGURA 2.1 -->
      <div class="manual-guide-block">
        <h3 class="manual-block-title"><i data-lucide="list-ordered"></i> Paso a Paso: Navegación del Portafolio</h3>
        <div class="manual-steps-grid">
          <div class="manual-step-card">
            <div class="step-number">01</div>
            <div class="step-body">
              <h4>Las 4 Tarjetas de Salud Industrial</h4>
              <p>En el encabezado superior se consolidan los 4 indicadores clave de la operación:</p>
              <ul>
                <li><strong>Cobertura de Planta:</strong> Conteo global de sistemas (<code>7 Macro-Sistemas · 100% Cadena Textil & Confección</code>).</li>
                <li><strong>Despliegue Productivo:</strong> Sistemas operando en vivo en planta (<code>4 en Producción · SLA 99.8% - CALIDAD, TINTORERÍA & COLCHAS</code>).</li>
                <li><strong>Efectividad de Entregas:</strong> Porcentaje de cumplimiento de plazos (<code>100.0% En Tiempo · 5 de 6 dentro del cronograma</code>).</li>
                <li><strong>Foco Crítico de Atención:</strong> Alertas tempranas de módulos con desfase o requerimientos pendientes (<code>0 En Riesgo</code>).</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">02</div>
            <div class="step-body">
              <h4>Filtros de Área Textil y Barra de Avance Ponderado</h4>
              <p>Segmenta el portafolio según el proceso fabril:</p>
              <ul>
                <li><strong>Pestañas de Área:</strong> <code>Todos (7)</code>, <code>Grupal (0)</code>, <code>Manufactura (1)</code>, <code>Textil (2)</code>, <code>Talleres (1)</code>, <code>Calidad (1)</code>.</li>
                <li><strong>Filtros de Etapa:</strong> <code>Todos los Sistemas (7)</code>, <code>1. En Construcción (2)</code>, <code>2. Puesta en Planta (1)</code>, <code>3. En Producción (4)</code>.</li>
                <li><strong>Avance Ponderado General (56%):</strong> Promedio ponderado exacto sincronizado con Google Sheets.</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">03</div>
            <div class="step-body">
              <h4>¿Por qué inician cerrados los 3 macro-bloques?</h4>
              <p>Por directriz de ergonomía visual de STF GROUP, cada vez que ingresas al módulo, los 3 bloques inician <strong>siempre plegados</strong>. Esto proporciona una visión ejecutiva panorámica sin scroll innecesario. Haz clic en el botón <strong>"Desplegar sistemas ▾"</strong> del bloque que necesites consultar.</p>
            </div>
          </div>
        </div>
      </div>

      <!-- CAPTURA 2: ETAPA 1 EN CONSTRUCCIÓN DESPLEGADA -->
      <div class="manual-screenshot-card">
        <div class="msc-frame">
          <img src="assets/manual/aplicativos_etapa_construccion.png?v=3" alt="Etapa 1 En Construcción desplegada" class="msc-img" title="Clic para ampliar en 4K Ultra HD" />
          <div class="msc-badge-overlay">📸 Figura 2.2 · Despliegue de Etapa 1: En Construcción (Sistemas Activos y Retrasos)</div>
        </div>
        <div class="msc-footer">
          <div class="msc-caption">
            <strong>Figura 2.2:</strong> Los 2 sistemas en desarrollo activo (LABORATORIO y GEO UBICACION TALLERES), líneas de tiempo de 6 fases, alertas de fecha límite y botones de acción (Web ↗, Auditar).
          </div>
          <button type="button" class="btn-zoom-img">
            <i data-lucide="maximize-2"></i> Ver Imagen Completa
          </button>
        </div>
      </div>

      <!-- EXPLICACIÓN PASO A PASO: FIGURA 2.2 -->
      <div class="manual-guide-block">
        <h3 class="manual-block-title"><i data-lucide="git-pull-request"></i> Paso a Paso: Líneas de Tiempo de Fases, Alertas y Auditoría</h3>
        <div class="manual-steps-grid">
          <div class="manual-step-card">
            <div class="step-number">04</div>
            <div class="step-body">
              <h4>Lectura de la Línea de Tiempo de 6 Fases</h4>
              <p>Cada tarjeta representa un aplicativo y detalla sus 6 hitos con códigos de color dinámicos:</p>
              <ul>
                <li><strong>Círculo Verde con Check:</strong> Fase completada y certificada por QA (ej. <em>Fase 1: Levantamiento</em>).</li>
                <li><strong>Círculo Azul Numerado:</strong> Fase actual en desarrollo activo (ej. <em>Fase 2 de 6 · Arquitectura & Mapas Satelitales</em>).</li>
                <li><strong>Círculo Gris:</strong> Fases posteriores pendientes de iniciar (Desarrollo, Frontend, Pruebas QA, Despliegue).</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">05</div>
            <div class="step-body">
              <h4>Semáforo de Fechas Límites y Retrasos Críticos</h4>
              <p>El motor calcula automáticamente los días hábiles restantes:</p>
              <ul>
                <li><strong>Fecha Límite Regular:</strong> Plazo pactado con conteo regresivo de días hábiles (ej. <code>30 de nov (1d hábil)</code> en LABORATORIO).</li>
                <li><strong>Retraso Crítico (Badge Rojo):</strong> Alerta visual cuando una fecha límite fue sobrepasada (ej. <code>15 de nov (Retraso Crítico)</code> en GEO UBICACION TALLERES), requiriendo reprogramación o refuerzo de recursos.</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">06</div>
            <div class="step-body">
              <h4>Botones de Acción en cada Tarjeta</h4>
              <p>Opciones de interacción rápida situadas en el extremo derecho:</p>
              <ul>
                <li><strong>Botón Web ↗:</strong> Abre el aplicativo en vivo en el navegador para pruebas directas en planta.</li>
                <li><strong>Botón Auditar:</strong> Abre el modal de consulta técnica formal para revisar las fases certificadas.</li>
              </ul>
            </div>
          </div>
        </div>
      </div>

      <!-- CAPTURA 3: ETAPAS 2 Y 3 DESPLEGADAS (PUESTA EN PLANTA Y EN PRODUCCIÓN) -->
      <div class="manual-screenshot-card">
        <div class="msc-frame">
          <img src="assets/manual/aplicativos_etapas_planta_produccion.png?v=3" alt="Etapas 2 y 3 desplegadas (Puesta en Planta y En Producción)" class="msc-img" title="Clic para ampliar en 4K Ultra HD" />
          <div class="msc-badge-overlay">📸 Figura 2.3 · Despliegue de Etapas 2 y 3: Puesta en Planta y Producción Continua</div>
        </div>
        <div class="msc-footer">
          <div class="msc-caption">
            <strong>Figura 2.3:</strong> Sistema OFICINA - APLICATIVOS (100% de avance en Puesta en Planta) y los 4 sistemas en producción continua (TORRE DE CONTROL, CALIDAD, TINTORERIA y COLCHAS) con sus ingenieros asignados y accesos a producción.
          </div>
          <button type="button" class="btn-zoom-img">
            <i data-lucide="maximize-2"></i> Ver Imagen Completa
          </button>
        </div>
      </div>

      <!-- EXPLICACIÓN PASO A PASO: FIGURA 2.3 -->
      <div class="manual-guide-block">
        <h3 class="manual-block-title"><i data-lucide="check-check"></i> Paso a Paso: Validación en Campo y Operación Continua</h3>
        <div class="manual-steps-grid">
          <div class="manual-step-card">
            <div class="step-number">07</div>
            <div class="step-body">
              <h4>Etapa 2 · Puesta en Planta (Pruebas de Campo)</h4>
              <p>Los sistemas en este bloque ya terminaron su programación y se encuentran en validación con los operarios:</p>
              <ul>
                <li><strong>OFICINA - APLICATIVOS:</strong> Sistema en Fase 6 de 6 (Salida en Vivo), con <strong>100% de avance</strong> a cargo de Jose Guzman.</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">08</div>
            <div class="step-body">
              <h4>Etapa 3 · En Producción (Sistemas Operativos 24/7)</h4>
              <p>Aplicativos de misión crítica desplegados y en operación continua en planta:</p>
              <ul>
                <li><strong>TORRE DE CONTROL (STF-TDC-01):</strong> A cargo de Juan David · Acceso por SharePoint.</li>
                <li><strong>CALIDAD (STF-CAL-02):</strong> A cargo de Esteban Escobar · Acceso por SharePoint.</li>
                <li><strong>TINTORERIA (STF-TIN-01):</strong> A cargo de Jhon Eyder (Mocho) · Acceso por SharePoint.</li>
                <li><strong>COLCHAS (STF-COL-01):</strong> A cargo de Jose Guzman · 98% Avance · Acceso por SharePoint.</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">09</div>
            <div class="step-body">
              <h4>Sincronización Cloud y Bitácora Inmutable</h4>
              <p>Toda acción ejecutada en este portafolio se replica automáticamente en la hoja <code>SISTEMAS_WEB</code> de Google Sheets, garantizando respaldo en la nube y trazabilidad total.</p>
            </div>
          </div>
        </div>
      </div>

      <!-- CALLOUT FINAL -->
      <div class="manual-callout callout-dev">
        <div class="callout-icon"><i data-lucide="shield-check"></i></div>
        <div class="callout-content">
          <h4>Gobernanza de Fases y Ponderación Oficial</h4>
          <p>
            El avance porcentual de cada sistema se calcula según la ponderación matemática oficial de las 6 fases: <strong>Fase 1: 5%</strong>, <strong>Fase 2: 15%</strong>, <strong>Fase 3: 35%</strong>, <strong>Fase 4: 25%</strong>, <strong>Fase 5: 15%</strong> y <strong>Fase 6: 5%</strong> (Total 100%). Cada fase es auditada y certificada formalmente en la plataforma.
          </p>
        </div>
      </div>
    </div>
    `;
  }

  // ==========================================================================
  // VISTA DEL SUPER ADMINISTRADOR (OFICINA DE APLICATIVOS)
  // ==========================================================================
  return `
    <div class="manual-view-section">
      <!-- ENCABEZADO OFICIAL ADMINISTRADOR -->
      <div class="manual-header-banner">
        <div class="mhb-title-row">
          <div class="mhb-icon-badge"><i data-lucide="shield-check"></i></div>
          <div>
            <h2>Portafolio de Sistemas Industriales · Supervisión del Portafolio de Planta (Administración)</h2>
            <p class="mhb-subtitle">
              Gobierno integral del portafolio (7 Macro-Sistemas): creación de aplicativos, asignación de tareas técnicas, auditoría ponderada de fases en tiempo real y certificación de etapas hacia producción continua.
            </p>
          </div>
        </div>
      </div>

      <!-- CAPTURA 1: PANEL ADMINISTRATIVO Y ETAPA 1 EN CONSTRUCCIÓN -->
      <div class="manual-screenshot-card">
        <div class="msc-frame">
          <img src="assets/manual/aplicativos_admin_etapa1.png?v=1" alt="Portafolio Administrativo - Etapa 1 En Construcción" class="msc-img" title="Clic para ampliar en 4K Ultra HD" />
          <div class="msc-badge-overlay">📸 Figura 2.1 · Panel de Administración, Acciones Principales y Etapa 1: En Construcción</div>
        </div>
        <div class="msc-footer">
          <div class="msc-caption">
            <strong>Figura 2.1:</strong> Botones superiores de comando (+ Nuevo Aplicativo, Asignar Tarea, Reporte Ejecutivo), indicadores clave de cobertura industrial, filtros por área de confección/textil y despliegue de la Etapa 1 con los sistemas LABORATORIO y GEO UBICACION TALLERES (alertas de retraso y acciones directas).
          </div>
          <button type="button" class="btn-zoom-img">
            <i data-lucide="maximize-2"></i> Ver Imagen Completa
          </button>
        </div>
      </div>

      <!-- EXPLICACIÓN PASO A PASO: FIGURA 2.1 -->
      <div class="manual-guide-block">
        <h3 class="manual-block-title"><i data-lucide="list-ordered"></i> Paso a Paso: Comandos de Administración y Etapa 1 (En Construcción)</h3>
        <div class="manual-steps-grid">
          <div class="manual-step-card">
            <div class="step-number">01</div>
            <div class="step-body">
              <h4>Botones de Acción Superior del Administrador</h4>
              <p>En el encabezado superior, el Administrador dispone de tres accesos estratégicos exclusivos:</p>
              <ul>
                <li><strong>Botón '+ Nuevo Aplicativo' (Azul Primario):</strong> Despliega el formulario modal para dar de alta un nuevo sistema en la planta, definiendo su código técnico (ej. <code>STF-LAB-03</code>), nombre, área fabril, ingeniero responsable, enlace web y repositorio.</li>
                <li><strong>Botón 'Asignar Tarea':</strong> Permite delegar tareas técnicas o requerimientos específicos directamente a cualquier desarrollador del equipo con fecha límite.</li>
                <li><strong>Botón 'Reporte Ejecutivo':</strong> Compila y genera de manera inmediata el informe ejecutivo consolidado en PDF con el estado actual de los 7 sistemas para la Dirección de Operaciones.</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">02</div>
            <div class="step-body">
              <h4>Cuadro de Indicadores KPI Industriales</h4>
              <p>Monitoreo en tiempo real de la capacidad instalada y salud del software:</p>
              <ul>
                <li><strong>Cobertura de Planta (7 Macro-Sistemas):</strong> 100% de cobertura en la cadena textil, confección y logística.</li>
                <li><strong>Despliegue Productivo (4 en Producción):</strong> Sistemas con SLA del 99.8% activos en planta (Calidad, Tintorería, Colchas y Torre de Control).</li>
                <li><strong>Efectividad de Entregas (100.0% En Tiempo):</strong> 5 de 6 entregables cumpliendo la planificación de sprints.</li>
                <li><strong>Foco Crítico de Atención (0 En Riesgo):</strong> Detección temprana de desvíos técnicos o demoras de operarios.</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">03</div>
            <div class="step-body">
              <h4>Filtros Multidimensionales y Búsqueda Predictiva</h4>
              <p>Permite aislar y auditar cualquier subconjunto de sistemas:</p>
              <ul>
                <li><strong>Pills por Área:</strong> <code>Todos (7)</code>, <code>Grupal (0)</code>, <code>Manufactura (1)</code>, <code>Textil (2)</code>, <code>Talleres (1)</code>, <code>Calidad (1)</code>.</li>
                <li><strong>Filtros por Estado:</strong> <code>Todos los Sistemas (7)</code>, <code>1. En Construcción (2)</code>, <code>2. Puesta en Planta (1)</code>, <code>3. En Producción (4)</code>.</li>
                <li><strong>Buscador en Tiempo Real:</strong> Barra predictiva para localizar por código, nombre o responsable.</li>
                <li><strong>Avance Promedio (56%):</strong> Barra ponderada global sincronizada en vivo con la nube.</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">04</div>
            <div class="step-body">
              <h4>Supervisión de Etapa 1: En Construcción (2 Sistemas)</h4>
              <p>Muestra los aplicativos en fase activa de desarrollo técnico:</p>
              <ul>
                <li><strong>LABORATORIO (STF-LAB-03 · Control Textil):</strong> A cargo de Edwin Diaz. Fase 2 de 6 (Arquitectura & Diseño UI/UX), avance del 5%, fecha límite 30 de nov (1d hábil). Estado: <em>En Tiempo</em>.</li>
                <li><strong>GEO UBICACION TALLERES (STF-GEO-04 · Logística & Talleres):</strong> A cargo de Jose Guzman. Fase 2 de 6 (Arquitectura & Mapas Satelitales), avance del 10%. Muestra badge rojo de <strong>RETRASO CRÍTICO (15 de nov)</strong> para priorización de ingeniería.</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">05</div>
            <div class="step-body">
              <h4>Acciones Rápidas en cada Tarjeta de Sistema</h4>
              <p>En el extremo derecho de cada tarjeta, el Administrador tiene 3 botones funcionales:</p>
              <ul>
                <li><strong>Web ↗ (Verde Suave):</strong> Abre en una nueva pestaña el entorno web del aplicativo en ejecución para pruebas de campo.</li>
                <li><strong>Auditar (Azul Intenso):</strong> Abre el modal interactivo de auditoría técnica y recálculo ponderado de las 6 fases (ver Figura 2.2).</li>
                <li><strong>Puesta en Planta (Dorado):</strong> Permite autorizar la transición del aplicativo a la siguiente macro-etapa cuando se completan las fases de desarrollo.</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">06</div>
            <div class="step-body">
              <h4>Mecanismo de Despliegue de Acordeones</h4>
              <p>Para garantizar una visión limpia y ejecutiva, las tres etapas inician plegadas por defecto. Al pulsar <strong>'Desplegar sistemas ▾'</strong> se expande el bloque deseado; al pulsar <strong>'Ocultar sistemas ▴'</strong> se contrae nuevamente para optimizar el espacio de trabajo.</p>
            </div>
          </div>
        </div>
      </div>

      <!-- CAPTURA 2: MODAL DE AUDITORÍA DE FASES Y RECÁLCULO PONDERADO -->
      <div class="manual-screenshot-card">
        <div class="msc-frame">
          <img src="assets/manual/aplicativos_admin_modal_fases.png?v=1" alt="Modal de Auditoría de Fases - LABORATORIO" class="msc-img" title="Clic para ampliar en 4K Ultra HD" />
          <div class="msc-badge-overlay">📸 Figura 2.2 · Modal de Auditoría de Fases y Recálculo Ponderado en Tiempo Real</div>
        </div>
        <div class="msc-footer">
          <div class="msc-caption">
            <strong>Figura 2.2:</strong> Modal de Auditoría Técnica para LABORATORIO (STF-LAB-03): desglose de las 6 fases de desarrollo con sus porcentajes oficiales (Total 100%), recálculo matemático reactivo en vivo y botón 'Guardar Cambios' con sincronización inmediata a Google Sheets.
          </div>
          <button type="button" class="btn-zoom-img">
            <i data-lucide="maximize-2"></i> Ver Imagen Completa
          </button>
        </div>
      </div>

      <!-- EXPLICACIÓN PASO A PASO: FIGURA 2.2 -->
      <div class="manual-guide-block">
        <h3 class="manual-block-title"><i data-lucide="sliders"></i> Paso a Paso: Operatoria del Modal de Auditoría de Fases</h3>
        <div class="manual-steps-grid">
          <div class="manual-step-card">
            <div class="step-number">07</div>
            <div class="step-body">
              <h4>Encabezado y Metadatos de Auditoría</h4>
              <p>Al hacer clic en el botón <strong>'Auditar'</strong> de cualquier sistema, se despliega esta ventana flotante que consolida:</p>
              <ul>
                <li><strong>Identificación Técnica:</strong> Insignia con iniciales (<code>LAB</code>), código oficial (<code>STF-LAB-03</code>), área técnica (<code>Control Textil</code>) y enlace directo <code>Abrir Sistema Web ↗</code>.</li>
                <li><strong>Tarjetas de Control:</strong> Desarrollador Responsable (<code>Edwin Diaz · Ingeniero Responsable</code>), Fecha Límite oficial (<code>30 de nov de 2026</code>), Estado de Salud (<code>En Tiempo</code>) y Avance Real actual (<code>5% · 1/6 Fases</code>).</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">08</div>
            <div class="step-body">
              <h4>Ponderación Matemática Oficial de las 6 Fases (100%)</h4>
              <p>Cada fase cuenta con un peso porcentual riguroso y certificado:</p>
              <ul>
                <li><strong>1. Levantamiento & Requisitos (5%):</strong> Entrevistas con jefes de planta, definición de requerimientos y alcance.</li>
                <li><strong>2. Arquitectura & Diseño UI/UX (15%):</strong> Diseño de interfaz, flujos de navegación y estructura de base de datos.</li>
                <li><strong>3. Desarrollo Backend & Fórmulas (35%):</strong> Lógica de negocio, algoritmos técnicos, fórmulas químicas y APIs.</li>
                <li><strong>4. Frontend & Reportes Técnicos (25%):</strong> Vistas operativas, tablas interactivas, dashboards y reportes en PDF/Excel.</li>
                <li><strong>5. Pruebas QA (15%):</strong> Verificación de bugs, pruebas de estrés y validación funcional.</li>
                <li><strong>6. Despliegue Final (5%):</strong> Puesta en marcha oficial, configuración en servidor y entrega formal.</li>
                <li><strong>Ponderación Total:</strong> Exactamente <strong>100%</strong>.</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">09</div>
            <div class="step-body">
              <h4>Recálculo Dinámico en Pantalla y Guardado en Cloud</h4>
              <p>Interacción reactiva de alta precisión:</p>
              <ul>
                <li><strong>Recálculo Instantáneo:</strong> Cada vez que el Administrador marca o desmarca una casilla, la tarjeta superior de <strong>Avance Real</strong> recalcula de inmediato el porcentaje sumando los pesos activos y actualiza el contador (ej. de <code>1/6 Fases</code> a <code>2/6 Fases</code>).</li>
                <li><strong>Botón 'Guardar Cambios' (Azul Primario):</strong> Envía de inmediato la nueva configuración a la hoja <code>SISTEMAS_WEB</code> de Google Sheets y a la base de datos local. Los cambios quedan asegurados en la nube y se reflejan en todo el sistema sin recargar la página.</li>
                <li><strong>Botón 'Cerrar':</strong> Descarta modificaciones no guardadas y cierra la ventana modal con seguridad.</li>
              </ul>
            </div>
          </div>
        </div>
      </div>

      <!-- CAPTURA 3: ETAPAS 2 Y 3 DESPLEGADAS (PUESTA EN PLANTA Y EN PRODUCCIÓN) -->
      <div class="manual-screenshot-card">
        <div class="msc-frame">
          <img src="assets/manual/aplicativos_admin_etapas2_3.png?v=1" alt="Etapas 2 y 3 Desplegadas - Puesta en Planta y Producción Continua" class="msc-img" title="Clic para ampliar en 4K Ultra HD" />
          <div class="msc-badge-overlay">📸 Figura 2.3 · Despliegue de Etapas 2 y 3: Puesta en Planta y Producción Continua</div>
        </div>
        <div class="msc-footer">
          <div class="msc-caption">
            <strong>Figura 2.3:</strong> Supervisión de la Etapa 2 (Puesta en Planta con OFICINA - APLICATIVOS al 100% y botón Pasar a Producción) y la Etapa 3 (En Producción con TORRE DE CONTROL, CALIDAD, TINTORERIA y COLCHAS, ingenieros a cargo, botones de auditoría y accesos a SharePoint).
          </div>
          <button type="button" class="btn-zoom-img">
            <i data-lucide="maximize-2"></i> Ver Imagen Completa
          </button>
        </div>
      </div>

      <!-- EXPLICACIÓN PASO A PASO: FIGURA 2.3 -->
      <div class="manual-guide-block">
        <h3 class="manual-block-title"><i data-lucide="check-check"></i> Paso a Paso: Validación en Campo, Producción y SharePoint</h3>
        <div class="manual-steps-grid">
          <div class="manual-step-card">
            <div class="step-number">10</div>
            <div class="step-body">
              <h4>Etapa 2 · Puesta en Planta (Pruebas de Campo con Operarios)</h4>
              <p>Etapa intermedia para certificar la estabilidad del software en el entorno real de fábrica:</p>
              <ul>
                <li><strong>OFICINA - APLICATIVOS (STF-OFA-01 · Productividad & Dirección):</strong> A cargo de Jose Guzman. Se encuentra en Fase 6 de 6 (Salida en Vivo & Certificación Final) con <strong>100% de avance</strong> y fecha límite al 30 de dic.</li>
                <li><strong>Botón 'Pasar a Producción' (Verde Primario):</strong> Exclusivo del Administrador. Permite promover el sistema a la Etapa 3 una vez que los operarios y supervisores firman a conformidad las pruebas de campo.</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">11</div>
            <div class="step-body">
              <h4>Etapa 3 · En Producción (Sistemas Operativos 24/7)</h4>
              <p>Macro-sistemas consolidados que soportan la operación diaria de STF GROUP:</p>
              <ul>
                <li><strong>TORRE DE CONTROL (STF-TDC-01 · Operaciones & Logística):</strong> 100% Avance · A cargo de Juan David. Acceso directo a Web, Auditoría y repositorio en SharePoint.</li>
                <li><strong>CALIDAD (STF-CAL-02 · Control Calidad Textil):</strong> 100% Avance · A cargo de Esteban Escobar. Supervisión de defectos y fichas técnicas.</li>
                <li><strong>TINTORERIA (STF-TIN-01 · Procesos Húmedos & Tintorería):</strong> 100% Avance · A cargo de Jhon Eyder (Mocho). Control de recetas y lotes.</li>
                <li><strong>COLCHAS (STF-COL-01 · Línea Hogar & Confección):</strong> 98% Avance · A cargo de Jose Guzman. Balanceo de líneas y módulos de costura.</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">12</div>
            <div class="step-body">
              <h4>Integración con SharePoint y Documentación Corporativa</h4>
              <p>En los sistemas en producción continua, el botón <strong>'SharePoint'</strong> conecta directamente con la carpeta oficial de Microsoft SharePoint de STF GROUP donde reposan:</p>
              <ul>
                <li>Manuales de usuario técnico y operativo en PDF.</li>
                <li>Fichas de arquitectura de base de datos y esquemas de tablas.</li>
                <li>Actas de entrega formal de software y certificaciones de auditoría QA.</li>
              </ul>
            </div>
          </div>
        </div>
      </div>

      <!-- CALLOUT FINAL ADMINISTRADOR -->
      <div class="manual-callout callout-admin">
        <div class="callout-icon"><i data-lucide="shield-check"></i></div>
        <div class="callout-content">
          <h4>Gobernanza de Calidad y Trazabilidad Total</h4>
          <p>
            Cada auditoría realizada por la Dirección de Aplicativos queda registrada con marca temporal inmutable en Google Sheets. El avance ponderado del <strong>56% global</strong> refleja con exactitud matemática el progreso de los 7 macro-sistemas, garantizando que ninguna etapa avance sin las validaciones de ingeniería correspondientes.
          </p>
        </div>
      </div>
    </div>
  `;
}


// ============================================================================
function renderManualSectionTasks(isAdmin, allSystems, myApps, userName) {
  if (!isAdmin) {
    // VISTA DEL DESARROLLADOR: MIS TAREAS & ENTREGABLES ASIGNADOS
    return `
      <div class="manual-view-section">
        <div class="manual-header-banner">
          <div class="mhb-title-row">
            <div class="mhb-icon-badge"><i data-lucide="check-square"></i></div>
            <div>
              <h2>Mis Tareas & Entregables Asignados · ${userName}</h2>
              <p class="mhb-subtitle">
                Seguimiento de tareas asignadas por el Dirección de Aplicativos, plazos de entrega, cálculo de días transcurridos y dictamen formal de efectividad técnica.
              </p>
            </div>
          </div>
        </div>

        <!-- FIGURA 3.1: BANDEJA PERSONAL DEL DESARROLLADOR -->
        <div class="manual-screenshot-card">
          <div class="msc-frame">
            <img src="assets/manual/tareas_dev.jpg" alt="Bandeja de Tareas del Desarrollador" class="msc-img" title="Clic para ampliar en tamaño completo" />
            <div class="msc-badge-overlay">📸 Figura 3.1 · Bandeja de Entregas del Desarrollador</div>
          </div>
          <div class="msc-footer">
            <div class="msc-caption">
              <strong>Figura 3.1:</strong> Bandeja de Tareas de ${userName} con filtros de estado (*Todas, En Desarrollo, En Riesgo, Auditadas*), convenciones del semáforo y tarjeta de estado al día (*Sin tareas pendientes*).
            </div>
            <button type="button" class="btn-zoom-img">
              <i data-lucide="maximize-2"></i> Ver Imagen Completa
            </button>
          </div>
        </div>

        <!-- EXPLICACIÓN PASO A PASO: BANDEJA DEV -->
        <div class="manual-guide-block">
          <h3 class="manual-block-title"><i data-lucide="list-ordered"></i> Paso a Paso: Gestión y Convenciones de Tareas</h3>
          <div class="manual-steps-grid">
            <div class="manual-step-card">
              <div class="step-number">01</div>
              <div class="step-body">
                <h4>Recepción y Notificación</h4>
                <p>Cada vez que la Dirección de Aplicativos te asigna una tarea técnica o módulo de software, el sistema envía una alerta inmediata a tu correo electrónico corporativo con la descripción, el aplicativo y la fecha límite acordada.</p>
              </div>
            </div>

            <div class="manual-step-card">
              <div class="step-number">02</div>
              <div class="step-body">
                <h4>El Semáforo de Cumplimiento STF</h4>
                <p>Las tareas se clasifican visualmente mediante 3 estados de color:</p>
                <ul>
                  <li><strong>● Amarillo (Asignada / En Proceso):</strong> Tarea en desarrollo dentro del plazo regular.</li>
                  <li><strong>● Verde (Auditada / Cumplida):</strong> Tarea validada con dictamen aprobatorio de la Dirección de Aplicativos.</li>
                  <li><strong>● Rojo (En Riesgo / Vencida):</strong> Fecha límite sobrepasada que requiere reporte inmediato.</li>
                </ul>
              </div>
            </div>

            <div class="manual-step-card">
              <div class="step-number">03</div>
              <div class="step-body">
                <h4>Pestañas de Filtrado Rápido</h4>
                <p>Puedes alternar entre:</p>
                <ul>
                  <li><code>Todas las Tareas</code>: Historial consolidado.</li>
                  <li><code>En Desarrollo</code>: Módulos que estás programando actualmente.</li>
                  <li><code>En Riesgo / Vencidas</code>: Entregables con urgencia de atención.</li>
                  <li><code>Auditadas & Calificadas</code>: Tareas finalizadas con dictamen QA.</li>
                </ul>
              </div>
            </div>
          </div>
        </div>

        <!-- EXPLICACIÓN PASO A PASO: DICTAMEN QA -->
        <div class="manual-guide-block">
          <h3 class="manual-block-title"><i data-lucide="sliders"></i> Flujo de Estados y Calificación de Calidad</h3>
          <div class="manual-steps-grid">
            <div class="manual-step-card">
              <div class="step-number">04</div>
              <div class="step-body">
                <h4>Transición a "Pruebas QA"</h4>
                <p>Cuando finalices la programación de un módulo, debes cambiar el estado de la tarea a <strong>Pruebas QA</strong>. Esto notifica al Administrador para que realice la auditoría técnica.</p>
              </div>
            </div>

            <div class="manual-step-card">
              <div class="step-number">05</div>
              <div class="step-body">
                <h4>La Escala de Calificación QA de la Dirección de Aplicativos</h4>
                <p>El Super Admin evalúa tu entrega otorgando uno de los 4 dictámenes oficiales:</p>
                <ul>
                  <li><strong>Sobresaliente (100 pts):</strong> Código sin fallas, entregado a tiempo y con alta estabilidad.</li>
                  <li><strong>Aprobado (85 pts):</strong> Conforme a especificaciones de planta.</li>
                  <li><strong>Con Observaciones (70 pts):</strong> Aprobado pero requiere ajustes menores.</li>
                  <li><strong>No Conforme:</strong> Rechazado formalmente para corrección y refactorización.</li>
                </ul>
                <p style="margin-top:6px; font-size:12px; color:#4F46E5;">* Esta nota alimenta directamente tu 40% de efectividad en el Directorio de Aplicativos.</p>
              </div>
            </div>
          </div>
        </div>

        <div class="manual-callout callout-dev">
          <div class="callout-icon"><i data-lucide="clock"></i></div>
          <div class="callout-content">
            <h4>Cálculo Automático de Días Transcurridos</h4>
            <p>
              El sistema calcula de manera continua los días transcurridos desde que se asignó la tarea hasta la fecha actual. Si entregas con anticipación, el sistema registra bonificación por cumplimiento en tus métricas personales.
            </p>
          </div>
        </div>
      </div>
    `;
  }

    // ==========================================================================
  // VISTA DEL SUPER ADMINISTRADOR (OFICINA DE APLICATIVOS)
  // ==========================================================================
  return `
    <div class="manual-view-section">
      <!-- ENCABEZADO OFICIAL ADMINISTRADOR -->
      <div class="manual-header-banner">
        <div class="mhb-title-row">
          <div class="mhb-icon-badge"><i data-lucide="check-square"></i></div>
          <div>
            <h2>Integraciones Operativas, Control de Tareas & Dictamen QA · Administrador</h2>
            <p class="mhb-subtitle">
              Supervisión de entregables, asignación de tareas con ponderación porcentual, cálculo automático de días transcurridos vs deadline y auditoría técnica de efectividad por desarrollador.
            </p>
          </div>
        </div>
      </div>

      <!-- FIGURA 3.1: BANDEJA GLOBAL DE SUPERVISIÓN Y CARPETAS DE DESARROLLADORES -->
      <div class="manual-screenshot-card">
        <div class="msc-frame">
          <img src="assets/manual/tareas_admin_carpetas.png?v=1" alt="Bandeja de Tareas del Administrador - Carpetas Plegadas" class="msc-img" title="Clic para ampliar en 4K Ultra HD" />
          <div class="msc-badge-overlay">📸 Figura 3.1 · Bandeja de Supervisión, Botón de Integración y 5 Carpetas de Desarrolladores</div>
        </div>
        <div class="msc-footer">
          <div class="msc-caption">
            <strong>Figura 3.1:</strong> Vista general del centro de comando de tareas: botón '+ Asignar Integración', pestañas de estado (Todas, En Desarrollo, En Riesgo/Vencidas, Auditadas), convenciones del semáforo y las 5 carpetas de desarrolladores con indicadores de carga y vencimientos.
          </div>
          <button type="button" class="btn-zoom-img">
            <i data-lucide="maximize-2"></i> Ver Imagen Completa
          </button>
        </div>
      </div>

      <!-- GUÍA PASO A PASO: FIGURA 3.1 -->
      <div class="manual-guide-block">
        <h3 class="manual-block-title"><i data-lucide="list-ordered"></i> Paso a Paso: Comando de Supervisión y Carpetas de Desarrolladores</h3>
        <div class="manual-steps-grid">
          <div class="manual-step-card">
            <div class="step-number">01</div>
            <div class="step-body">
              <h4>Botón '+ Asignar Integración' y Creación Rápida</h4>
              <p>En el extremo superior derecho, el Administrador cuenta con el botón azul <strong>'+ Asignar Integración'</strong>. Permite desplegar el modal de delegación técnica para asignar una tarea a cualquier programador, vinculándola a un aplicativo, asignando un peso ponderado (ej. 15%) y definiendo la fecha límite formal.</p>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">02</div>
            <div class="step-body">
              <h4>Filtros de Estado de Tareas</h4>
              <p>Segmenta los requerimientos operativos de la planta:</p>
              <ul>
                <li><strong>Todas las Tareas (7):</strong> Inventario global de entregables activos y cerrados.</li>
                <li><strong>En Desarrollo (7):</strong> Tareas que se encuentran en programación activa.</li>
                <li><strong>En Riesgo / Vencidas (7):</strong> Entregables cuya fecha límite ha expirado y requieren priorización inmediata.</li>
                <li><strong>Auditadas & Calificadas (0):</strong> Tareas que ya recibieron dictamen QA formal por la Dirección de Aplicativos.</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">03</div>
            <div class="step-body">
              <h4>Convenciones del Semáforo STF</h4>
              <p>Código visual intuitivo para rápida toma de decisiones:</p>
              <ul>
                <li><strong>● Amarillo (Asignada / En Proceso):</strong> Tarea en ejecución normal dentro del plazo pactado.</li>
                <li><strong>● Verde (Auditada / Cumplida):</strong> Tarea validada con dictamen técnico formal.</li>
                <li><strong>● Rojo (En Riesgo / Vencida):</strong> Alerta de desfase temporal que requiere intervención o reprogramación.</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">04</div>
            <div class="step-body">
              <h4>Estructura de las 5 Carpetas de Desarrolladores</h4>
              <p>Cada miembro del equipo de ingeniería dispone de una carpeta independiente que consolida su carga de trabajo:</p>
              <ul>
                <li><strong>Jose Guzman:</strong> 0 tareas asignadas · 0/0 Cumplidas (0%) · Badge: <em>Sin tareas</em>.</li>
                <li><strong>Juan David:</strong> 3 tareas asignadas · 0/3 Cumplidas (0%) · Badge rojo: <em>3 Vencidas</em>.</li>
                <li><strong>Esteban Escobar:</strong> 2 tareas asignadas · 0/2 Cumplidas (0%) · Badge rojo: <em>2 Vencidas</em>.</li>
                <li><strong>Jhon Eyder (Mocho):</strong> 2 tareas asignadas · 0/2 Cumplidas (0%) · Badge rojo: <em>2 Vencidas</em>.</li>
                <li><strong>Edwin Diaz:</strong> 0 tareas asignadas · 0/0 Cumplidas (0%) · Badge: <em>Sin tareas</em>.</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">05</div>
            <div class="step-body">
              <h4>Controles 'Expandir Todo' y 'Colapsar Todo'</h4>
              <p>En el encabezado de carpetas se ubican los botones de acción masiva: <strong>'Expandir Todo'</strong> para abrir simultáneamente todas las carpetas y auditar la totalidad de tareas de la planta, y <strong>'Colapsar Todo'</strong> para regresar a la vista panorámica ejecutiva sin scroll innecesario.</p>
            </div>
          </div>
        </div>
      </div>

      <!-- FIGURA 3.2: CARPETA DESPLEGADA Y GESTIÓN DE TAREAS INDIVIDUALES -->
      <div class="manual-screenshot-card">
        <div class="msc-frame">
          <img src="assets/manual/tareas_admin_desplegada.png?v=1" alt="Carpeta Desplegada de Tareas del Administrador" class="msc-img" title="Clic para ampliar en 4K Ultra HD" />
          <div class="msc-badge-overlay">📸 Figura 3.2 · Despliegue de Carpeta, Alertas de Desfase y Calificación de Efectividad</div>
        </div>
        <div class="msc-footer">
          <div class="msc-caption">
            <strong>Figura 3.2:</strong> Carpeta de Jhon Eyder (Mocho) desplegada: tarjetas de tareas asignadas para TINTORERIA con badges de desfase (+1d háb.), pesos ponderados (15%), barras de avance temporal, botones de observaciones y botón primario 'Calificar Efectividad'.
          </div>
          <button type="button" class="btn-zoom-img">
            <i data-lucide="maximize-2"></i> Ver Imagen Completa
          </button>
        </div>
      </div>

      <!-- GUÍA PASO A PASO: FIGURA 3.2 -->
      <div class="manual-guide-block">
        <h3 class="manual-block-title"><i data-lucide="sliders"></i> Paso a Paso: Anatomía de Tarea, Observaciones y Calificación QA</h3>
        <div class="manual-steps-grid">
          <div class="manual-step-card">
            <div class="step-number">06</div>
            <div class="step-body">
              <h4>Anatomía de la Tarjeta de Tarea</h4>
              <p>Al hacer clic en <strong>'Ver Tareas ▾'</strong> en cualquier carpeta, se listan los entregables correspondientes. Cada tarjeta detalla:</p>
              <ul>
                <li><strong>Insignia de Aplicativo:</strong> Código del sistema (ej. <code>• TINTORERIA</code>).</li>
                <li><strong>Número de Identificador:</strong> Número correlativo (ej. <code>#1</code> o <code>#2</code>).</li>
                <li><strong>Título y Estado:</strong> Nombre de la tarea (ej. <em>'validacion de modulo de inventario'</em> o <em>'implementacion de dasboart de control de piso'</em>) con la leyenda <em>En desarrollo activo en planta</em>.</li>
                <li><strong>Desarrollador y Peso:</strong> Responsable asignado junto con su peso porcentual (<code>Peso 15%</code>).</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">07</div>
            <div class="step-body">
              <h4>Motor de Cálculo Dinámico de Fechas y Desfase</h4>
              <p>El sistema audita automáticamente el tiempo de vida de la tarea:</p>
              <ul>
                <li><strong>Rango Fechas:</strong> Fechas asignada vs entrega (ej. <code>28 de nov → 27 de nov</code>).</li>
                <li><strong>Alerta de Vencimiento:</strong> Badge rojo <code>Vencida hace 1 d</code> y pill superior <code>Desfase (+1d háb.)</code> para rápida detección de cuellos de botella.</li>
                <li><strong>Barra de Progreso Temporal:</strong> Indica el tiempo consumido (<code>Día 1 de 1 (100%)</code>) y el <code>Avance esperado: 100%</code>.</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">08</div>
            <div class="step-body">
              <h4>Acciones Rápidas: Eliminar y Anular/Rechazar</h4>
              <p>En la esquina superior derecha de cada tarjeta, el Administrador dispone de dos iconos de gestión directa:</p>
              <ul>
                <li><strong>Icono Papelera:</strong> Elimina la tarea si fue asignada por error o duplicada.</li>
                <li><strong>Icono X Roja:</strong> Anula o rechaza el requerimiento técnico, notificando al programador.</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">09</div>
            <div class="step-body">
              <h4>Botón 'Ver Observaciones' (Bitácora Técnica)</h4>
              <p>Al pulsar <strong>'Ver Observaciones'</strong> (con contador de notas, ej. <code>Ver Observaciones (2)</code>):</p>
              <ul>
                <li>Abre la bitácora técnica de comentarios e intercambios entre el Administrador y el programador.</li>
                <li>Permite registrar instrucciones técnicas adicionales, aclaraciones sobre la fórmula o ajustes de UI/UX sin perder el historial.</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">10</div>
            <div class="step-body">
              <h4>Botón 'Calificar Efectividad' y Dictamen Formal QA</h4>
              <p>Al pulsar el botón azul <strong>'Calificar Efectividad'</strong>, el Administrador abre el modal formal de dictamen:</p>
              <ul>
                <li>Permite seleccionar la nota técnica de auditoría: <strong>Sobresaliente (100)</strong>, <strong>Aprobado (85)</strong>, <strong>Con Observaciones (70)</strong> o <strong>No Conforme</strong>.</li>
                <li>Esta calificación se sincroniza inmediatamente con la hoja <code>CONTROL_TAREAS</code> de Google Sheets.</li>
                <li>Impacta de forma directa y automática en el <strong>40% de efectividad</strong> de la ficha del desarrollador en el módulo de Equipo.</li>
              </ul>
            </div>
          </div>
        </div>
      </div>

      <!-- CALLOUT FINAL ADMINISTRADOR -->
      <div class="manual-callout callout-admin">
        <div class="callout-icon"><i data-lucide="shield-check"></i></div>
        <div class="callout-content">
          <h4>Auditoría Continua y Sincronización en la Nube</h4>
          <p>
            Cualquier cambio de estado, observación registrada o dictamen de efectividad emitido en esta sección se respalda al instante en Google Sheets. Esta trazabilidad garantiza que la Dirección de Aplicativos disponga de métricas auditables y transparentes para el balanceo de carga y los comités de entrega.
          </p>
        </div>
      </div>
    </div>
  `;
}


// ============================================================================
// APARTADO 4: CRONOGRAMA FUTURISTA & CALENDARIO STF
// ============================================================================
function renderManualSectionCalendar(isAdmin, userName) {
  if (!isAdmin) {
    // VISTA DEL DESARROLLADOR
    return `
    <div class="manual-view-section">
      <div class="manual-header-banner">
        <div class="mhb-title-row">
          <div class="mhb-icon-badge"><i data-lucide="calendar"></i></div>
          <div>
            <h2>Cronograma Futurista & Calendario de Entregas · Vista Desarrollador</h2>
            <p class="mhb-subtitle">
              Sincronizado con la jornada laboral oficial de STF GROUP: Lunes a Sábado de 6:00 a.m. a 1:00 p.m. (7h/día), festivos colombianos y compromisos de entrega para <strong>${userName}</strong>.
            </p>
          </div>
        </div>
      </div>

      <!-- FIGURA 4.1: VISTA MES DEV -->
      <div class="manual-screenshot-card">
        <div class="msc-frame">
          <img src="assets/manual/calendario_admin_mes.png?v=3" alt="Calendario de Entregas STF - Vista Mes" class="msc-img" title="Clic para ampliar en 4K Ultra HD" />
          <div class="msc-badge-overlay">📸 Figura 4.1 · Vista Mensual de Entregas y Festivos STF</div>
        </div>
        <div class="msc-footer">
          <div class="msc-caption">
            <strong>Figura 4.1:</strong> Vista mensual con festivos de ley en Colombia (diagonales rojas: 2 y 16 de noviembre), día actual en vivo (caja amarilla: 28), domingos de descanso oficial y panel lateral con todo el equipo.
          </div>
          <button type="button" class="btn-zoom-img">
            <i data-lucide="maximize-2"></i> Ver Imagen Completa
          </button>
        </div>
      </div>

      <!-- EXPLICACIÓN PASO A PASO: DEV -->
      <div class="manual-guide-block">
        <h3 class="manual-block-title"><i data-lucide="list-ordered"></i> Paso a Paso: Convenciones y Navegación del Calendario</h3>
        <div class="manual-steps-grid">
          <div class="manual-step-card">
            <div class="step-number">01</div>
            <div class="step-body">
              <h4>Carga Automática Predeterminada</h4>
              <p>Al abrir el calendario, el sistema inicia automáticamente en visual de <strong>MES</strong> y mostrando a <strong>Todo el Equipo</strong>, ofreciendo una panorámica de compromisos sin pasos previos ni filtros obligatorios.</p>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">02</div>
            <div class="step-body">
              <h4>Convenciones de Color Oficiales STF</h4>
              <p>Los días se identifican con un estricto código cromático:</p>
              <ul>
                <li><strong>Diagonales Rojas (Festivos):</strong> Días festivos de ley en Colombia (ej. <em>2 y 16 de Noviembre</em>). El sistema no computa horas laborales en estos días.</li>
                <li><strong>Caja Amarilla:</strong> Indicador visual del <strong>Día Actual en Vivo (Hoy)</strong>.</li>
                <li><strong>Gris Claro (Descanso):</strong> Domingos de descanso obligatorio.</li>
                <li><strong>Verde / Etiquetas de Color:</strong> Entregables de software con hora límite y porcentaje.</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">03</div>
            <div class="step-body">
              <h4>Filtrar por Sistema o por Desarrollador</h4>
              <p>En el panel izquierdo puedes hacer clic sobre cualquier proyecto (<em>Torre de Control, Laboratorio, Calidad...</em>) o sobre tu nombre (<em>${userName}</em>) para aislar únicamente tus entregas pactadas.</p>
            </div>
          </div>
        </div>
      </div>

      <div class="manual-callout callout-dev">
        <div class="callout-icon"><i data-lucide="info"></i></div>
        <div class="callout-content">
          <h4>Compromisos de Entrega del Desarrollador</h4>
          <p>
            Las fechas fijadas en tu calendario representan los compromisos oficiales de entrega ante la Dirección de Aplicativos. El sistema te alertará automáticamente cuando falten 4 días para el vencimiento.
          </p>
        </div>
      </div>
    </div>
    `;
  }

  // ==========================================================================
  // VISTA DEL SUPER ADMINISTRADOR (OFICINA DE APLICATIVOS)
  // ==========================================================================
  return `
    <div class="manual-view-section">
      <!-- ENCABEZADO OFICIAL ADMINISTRADOR -->
      <div class="manual-header-banner">
        <div class="mhb-title-row">
          <div class="mhb-icon-badge"><i data-lucide="calendar"></i></div>
          <div>
            <h2>Cronograma Futurista & Calendario de Entregas · Supervisión de Operaciones (Administración)</h2>
            <p class="mhb-subtitle">
              Supervisión interactiva de fechas límite de entrega, reprogramación por arrastre (drag & drop), jornada laboral oficial STF (Lunes a Sábado 6:00 a.m. – 1:00 p.m., 7h/día) y bitácora técnica de novedades.
            </p>
          </div>
        </div>
      </div>

      <!-- FIGURA 4.1: VISTA MENSUAL PREDETERMINADA -->
      <div class="manual-screenshot-card">
        <div class="msc-frame">
          <img src="assets/manual/calendario_admin_mes.png?v=3" alt="Cronograma Futurista y Calendario de Entregas STF - Vista Mes" class="msc-img" title="Clic para ampliar en 4K Ultra HD" />
          <div class="msc-badge-overlay">📸 Figura 4.1 · Cronograma Futurista, Filtros por Sistema/Ingeniero y Cuadrícula Mensual</div>
        </div>
        <div class="msc-footer">
          <div class="msc-caption">
            <strong>Figura 4.1:</strong> Vista mensual del calendario: panel lateral de proyectos (7 macro-sistemas) y equipo de ingeniería (5 desarrolladores), botón '+ Nueva Tarea', buscador predictivo ⌘K, festivos colombianos (rayado rojo), día actual en vivo (caja amarilla: 28), domingos de descanso oficial y etiquetas interactivas de entregables.
          </div>
          <button type="button" class="btn-zoom-img">
            <i data-lucide="maximize-2"></i> Ver Imagen Completa
          </button>
        </div>
      </div>

      <!-- GUÍA PASO A PASO: FIGURA 4.1 -->
      <div class="manual-guide-block">
        <h3 class="manual-block-title"><i data-lucide="list-ordered"></i> Paso a Paso: Operatoria del Cronograma Mensual y Convenciones STF</h3>
        <div class="manual-steps-grid">
          <div class="manual-step-card">
            <div class="step-number">01</div>
            <div class="step-body">
              <h4>Panel Lateral Izquierdo: Filtros de Proyectos y Equipo</h4>
              <p>Permite aislar y enfocar la planificación en segundos:</p>
              <ul>
                <li><strong>Proyectos & Sistemas (+):</strong> Filtra las entregas de cualquiera de los 7 macro-sistemas (ej. <code>TORRE DE CONTROL (2)</code>, <code>CALIDAD (3)</code>, <code>TINTORERIA (2)</code> o <code>Todos los Sistemas (7)</code>). El botón <strong>'+'</strong> permite registrar un nuevo proyecto en el cronograma.</li>
                <li><strong>Equipo de Desarrollo:</strong> Haz clic en <strong>'Todo el Equipo (5)'</strong> para ver el calendario consolidado, o selecciona a un ingeniero individual (<em>Jose Guzman, Juan David, Esteban Escobar, Jhon Eyder, Edwin Diaz</em>) para auditar su carga exclusiva.</li>
                <li><strong>Insignia de Turno Oficial:</strong> Recuerda permanentemente la jornada reglamentaria: <code>Lunes a Sábado: 6:00am - 1:00pm (7h/día · Sin festivos)</code>.</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">02</div>
            <div class="step-body">
              <h4>Barra Superior de Comando y Creación de Tareas</h4>
              <p>Controles de búsqueda y acción rápida:</p>
              <ul>
                <li><strong>Botón '+ Nueva Tarea' (Azul Primario):</strong> Despliega el formulario para agendar una nueva entrega directamente en la fecha deseada.</li>
                <li><strong>Buscador Predictivo (Buscar tarea... ⌘K):</strong> Permite localizar entregas al instante tecleando palabras clave o presionando el atajo de teclado <code>Ctrl+K</code> / <code>Cmd+K</code>.</li>
                <li><strong>Selector de Pestañas:</strong> Alterna entre la visual en <code>Calendario de Entregas</code> y el formato tabular en <code>Lista de Tareas</code>.</li>
                <li><strong>Navegador Temporal:</strong> Botones <code>< ></code> para avanzar o retroceder de mes, botón <code>Hoy</code> para centrar en la fecha actual y selector directo de vistas (<code>Día</code>, <code>Semana</code>, <code>Mes</code>).</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">03</div>
            <div class="step-body">
              <h4>Convención Visual Oficial STF GROUP</h4>
              <p>El calendario aplica un código cromático estricto para facilitar el control visual:</p>
              <ul>
                <li><strong>Rojo Rayado (Festivos):</strong> Días festivos oficiales en Colombia (ej. <em>2 y 16 de Noviembre</em>). El motor descuenta automáticamente estos días del cómputo de horas hábiles.</li>
                <li><strong>Amarillo Resaltado (Día Actual en Vivo):</strong> Recuadro con borde y fondo ámbar que indica la fecha de hoy (ej. <code>28 de Noviembre</code>).</li>
                <li><strong>Verde / Etiquetas Activas:</strong> Días con tareas y compromisos de entrega programados (ej. día <code>27 de Noviembre</code>). Detalla la hora oficial (<code>01:00 PM</code>), el rango de fechas y la ponderación (<code>15%</code>).</li>
                <li><strong>Gris con Rayado Diagonal (Domingos):</strong> Días no laborales de descanso reglamentario para el equipo.</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">04</div>
            <div class="step-body">
              <h4>Reprogramación Interactiva por Arrastre (Drag & Drop)</h4>
              <p>Facilidad de gestión exclusiva para la Dirección de Aplicativos:</p>
              <ul>
                <li><strong>Arrastrar y Soltar:</strong> Puedes hacer clic sobre cualquier etiqueta de entrega y arrastrarla a otro casillero del mes para cambiar la fecha límite oficial.</li>
                <li><strong>Cálculo Automático de Plazos:</strong> Al soltar la etiqueta, el sistema recalcula en el acto los días hábiles restantes según la jornada STF (6:00 AM – 1:00 PM) y actualiza el semáforo de riesgo.</li>
                <li><strong>Sincronización en la Nube:</strong> El nuevo vencimiento se persiste de inmediato en la hoja <code>CONTROL_TAREAS</code> de Google Sheets.</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">05</div>
            <div class="step-body">
              <h4>Barra Inferior de Telemetría de Entregas</h4>
              <p>En el pie del calendario se consolida el balance de compromisos del periodo visible:</p>
              <ul>
                <li><code>7 Entregas</code>: Volumen total de entregables programados en el mes.</li>
                <li><code>0 Auditadas</code>: Entregas que ya cuentan con dictamen formal QA.</li>
                <li><code>7 En Riesgo</code>: Tareas con desfase temporal que requieren seguimiento prioritario.</li>
                <li><code>7 En Proceso</code>: Entregables en desarrollo activo dentro de la jornada fabril.</li>
              </ul>
            </div>
          </div>
        </div>
      </div>

      <!-- FIGURA 4.2: VISTA SEMANAL CON TURNO INDUSTRIAL -->
      <div class="manual-screenshot-card">
        <div class="msc-frame">
          <img src="assets/manual/calendario_admin_semana.png?v=3" alt="Calendario STF - Vista Semana" class="msc-img" title="Clic para ampliar en 4K Ultra HD" />
          <div class="msc-badge-overlay">📸 Figura 4.2 · Vista Semanal, Jornada STF (6:00 AM – 1:00 PM) y Retrasos Críticos</div>
        </div>
        <div class="msc-footer">
          <div class="msc-caption">
            <strong>Figura 4.2:</strong> Visualización semanal con columnas diarias de Lunes a Sábado de 6:00 a.m. a 1:00 p.m., cabecera destacada del sábado (SÁB 28 STF 6-1), tarjetas horarias rojas de entregas en retraso a la 1:00 PM (Jhon Eyder, Esteban Escobar) y domingo bloqueado como descanso oficial.
          </div>
          <button type="button" class="btn-zoom-img">
            <i data-lucide="maximize-2"></i> Ver Imagen Completa
          </button>
        </div>
      </div>

      <!-- GUÍA PASO A PASO: FIGURA 4.2 -->
      <div class="manual-guide-block">
        <h3 class="manual-block-title"><i data-lucide="clock"></i> Paso a Paso: Análisis de Horarios y Detección de Cuellos de Botella</h3>
        <div class="manual-steps-grid">
          <div class="manual-step-card">
            <div class="step-number">06</div>
            <div class="step-body">
              <h4>Jornada Fabril STF Oficial (6:00 AM – 1:00 PM)</h4>
              <p>El calendario no utiliza horarios genéricos de oficina (8am-5pm), sino el turno industrial oficial de STF GROUP:</p>
              <ul>
                <li><strong>Lunes a Sábado:</strong> 6:00 a.m. a 1:00 p.m. (7 horas hábiles efectivas por día).</li>
                <li><strong>Límite Diario:</strong> Marca amarilla a la <code>01:00 PM (Fin STF)</code>. Las horas posteriores no se computan como hábiles para entrega.</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">07</div>
            <div class="step-body">
              <h4>Detección Visual de Entregas en Retraso a la 1:00 PM</h4>
              <p>En la columna del viernes 27, las tarjetas rojas señalan los compromisos vencidos que requerían entrega al cierre del turno:</p>
              <ul>
                <li><code>01:00 PM RETRASO: validacion de modulo de inventario</code> (Jhon Eyder · 15%).</li>
                <li><code>01:00 PM RETRASO: implementacion de dasboart de control de...</code> (Jhon Eyder · 15%).</li>
                <li><code>01:00 PM RETRASO: REVISION DE LISTAS...</code> (Esteban Escobar · 15%).</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">08</div>
            <div class="step-body">
              <h4>Navegación Semanal y Cabecera de Sábado</h4>
              <p>El selector de rango permite inspeccionar bloques de 7 días (ej. <code>23 de nov – 29 de nov</code>). El día actual (sábado 28) cuenta con una cabecera azul prominente que indica el turno activo en planta (<code>SÁB 28 · STF (6-1)</code>).</p>
            </div>
          </div>
        </div>
      </div>

      <!-- FIGURA 4.3: VISTA DIARIA -->
      <div class="manual-screenshot-card">
        <div class="msc-frame">
          <img src="assets/manual/calendario_admin_dia.png?v=3" alt="Calendario STF - Vista Día" class="msc-img" title="Clic para ampliar en 4K Ultra HD" />
          <div class="msc-badge-overlay">📸 Figura 4.3 · Vista Diaria de Operación y Agenda Puntual de Entregas</div>
        </div>
        <div class="msc-footer">
          <div class="msc-caption">
            <strong>Figura 4.3:</strong> Inspección puntual de la jornada diaria (28 de nov): franja laboral de 6:00 AM a 1:00 PM, tarjeta central informativa de disponibilidad del equipo y panel lateral sincronizado.
          </div>
          <button type="button" class="btn-zoom-img">
            <i data-lucide="maximize-2"></i> Ver Imagen Completa
          </button>
        </div>
      </div>

      <!-- GUÍA PASO A PASO: FIGURA 4.3 -->
      <div class="manual-guide-block">
        <h3 class="manual-block-title"><i data-lucide="sun"></i> Paso a Paso: Operatoria de la Vista Diaria</h3>
        <div class="manual-steps-grid">
          <div class="manual-step-card">
            <div class="step-number">09</div>
            <div class="step-body">
              <h4>Enfoque Diario para el Comité de Planta</h4>
              <p>Al seleccionar el botón <strong>'Día'</strong>, la pantalla se concentra exclusivamente en las 7 horas del día en curso (ej. <code>Jornada Diaria: 28 de nov · Horario laboral STF: 6:00 AM - 1:00 PM</code>). Ideal para las reuniones matutinas de alineación con operarios.</p>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">10</div>
            <div class="step-body">
              <h4>Verificación de Capacidad Disponible</h4>
              <p>Cuando no existen entregables fijados para el día (como se observa en la figura: <em>'No hay entregas fijadas para este día'</em>), el Administrador puede aprovechar la jornada para reasignar recursos a aplicativos con desfase o realizar auditorías en planta.</p>
            </div>
          </div>
        </div>
      </div>

      <!-- FIGURA 4.4: MODAL DE BITÁCORA Y NOVEDADES DE TAREA -->
      <div class="manual-screenshot-card">
        <div class="msc-frame">
          <img src="assets/manual/calendario_admin_modal_tarea.png?v=3" alt="Modal de Bitácora y Novedades de Tarea" class="msc-img" title="Clic para ampliar en 4K Ultra HD" />
          <div class="msc-badge-overlay">📸 Figura 4.4 · Modal de Bitácora, Cita de Entrega y Novedades de Tarea (Super Administrador)</div>
        </div>
        <div class="msc-footer">
          <div class="msc-caption">
            <strong>Figura 4.4:</strong> Ventana flotante de supervisión técnica al hacer clic en una entrega: metadatos del sistema (STF-TIN-06), cita formal de reunión a la 1:00 PM, requerimiento oficial (+15% impacto), bitácora de novedades categorizadas (Bloqueos, Avances, Ajustes), botón '+ Añadir Nota Admin' y botón 'Eliminar Tarea'.
          </div>
          <button type="button" class="btn-zoom-img">
            <i data-lucide="maximize-2"></i> Ver Imagen Completa
          </button>
        </div>
      </div>

      <!-- GUÍA PASO A PASO: FIGURA 4.4 -->
      <div class="manual-guide-block">
        <h3 class="manual-block-title"><i data-lucide="message-square"></i> Paso a Paso: Modal de Bitácora, Cita de Entrega y Novedades</h3>
        <div class="manual-steps-grid">
          <div class="manual-step-card">
            <div class="step-number">11</div>
            <div class="step-body">
              <h4>Encabezado Técnico y Metadatos de la Tarea</h4>
              <p>Al hacer clic sobre cualquier entrega en el calendario, se despliega esta ventana detallada que consolida:</p>
              <ul>
                <li><strong>Identificador y Título:</strong> Código del entregable (<code>[STF-TIN-06] validacion de modulo de inventario</code>).</li>
                <li><strong>Sistema y Responsable:</strong> Sistema <code>TINTORERIA</code>, Desarrollador <code>Jhon Eyder (Mocho)</code>.</li>
                <li><strong>Badges de Control:</strong> Ponderación (<code>Peso 15%</code>) y alerta de urgencia: <code>⚠️ Vencida hace 1 día hábil</code>.</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">12</div>
            <div class="step-body">
              <h4>Cita Formal de Revisión y Entrega</h4>
              <p>Caja verde destacada que fija la reunión con el equipo de planta:</p>
              <ul>
                <li><strong>Fecha y Hora de Entrega:</strong> <code>Viernes, 27 de noviembre de 2026 · Hora: 01:00 PM</code>.</li>
                <li><strong>Badge de Estado de Cita:</strong> <code>⚠️ Cita en Retraso</code> para coordinar reprogramación inmediata con el operario.</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">13</div>
            <div class="step-body">
              <h4>Requerimiento Oficial y Alcance</h4>
              <p>Caja azul que detalla la orden técnica de desarrollo:</p>
              <ul>
                <li><strong>Impacto en el Software:</strong> <code>Impacto: +15% al aplicativo</code>.</li>
                <li><strong>Instrucción Técnica:</strong> <em>'En desarrollo activo en planta'</em>, indicando fechas de inicio (<code>28 de nov</code>) y límite pactado.</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">14</div>
            <div class="step-body">
              <h4>Bitácora de Novedades y Botón '+ Añadir Nota Admin'</h4>
              <p>Historial inmutable de comunicación bidireccional:</p>
              <ul>
                <li><strong>Filtros de Novedades:</strong> <code>Total: 2</code>, <code>Bloqueos: 0</code>, <code>Avances: 1</code>, <code>Ajustes: 1</code>.</li>
                <li><strong>Botón '+ Añadir Nota Admin':</strong> Permite al Administrador ingresar una directriz técnica o comentario formal que se notifica de inmediato al desarrollador.</li>
                <li><strong>Lectura de Notas:</strong> Se visualiza el autor (<em>Jhon Eyder</em>), tipo de nota (<em>Ajuste Técnico</em>), fecha/hora (<em>2026-11-23 09:11</em>) y el mensaje (<em>'ok pendiente por revisar'</em>).</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">15</div>
            <div class="step-body">
              <h4>Acciones de Cierre y Eliminación Segura</h4>
              <p>En el pie del modal se localizan los controles finales:</p>
              <ul>
                <li><strong>Contador de Historial:</strong> <code>2 observación(es) en historial de esta tarea · Sincronizado en tiempo real</code>.</li>
                <li><strong>Botón 'Eliminar Tarea' (Rojo):</strong> Exclusivo del Administrador. Permite suprimir la tarea con confirmación de seguridad.</li>
                <li><strong>Botón 'Cerrar Ventana':</strong> Cierra el modal sin alterar la información.</li>
              </ul>
            </div>
          </div>
        </div>
      </div>

      <!-- CALLOUT FINAL ADMINISTRADOR -->
      <div class="manual-callout callout-admin">
        <div class="callout-icon"><i data-lucide="shield-check"></i></div>
        <div class="callout-content">
          <h4>Sincronización Total con la Dirección de Aplicativos</h4>
          <p>
            Todas las modificaciones realizadas en el cronograma (arrastre de fechas, creación de tareas, notas de bitácora o cambios de horario) recalculan automáticamente los días restantes en la vista de Tareas y el estado de riesgo en el Dashboard, garantizando que el equipo opere siempre sobre un calendario sincronizado en Google Sheets.
          </p>
        </div>
      </div>
    </div>
  `;
}


// ============================================================================
// APARTADO 7: MESA DE AYUDA Y SOPORTE TÉCNICO DE PLANTA
// ============================================================================
function renderManualSectionSupport(isAdmin, userName, myApps) {
  if (!isAdmin) {
    // VISTA DEL DESARROLLADOR: BANDEJA DE ATENCIÓN TÉCNICA
    return `
    <div class="manual-view-section">
      <div class="manual-header-banner">
        <div class="mhb-title-row">
          <div class="mhb-icon-badge"><i data-lucide="headphones"></i></div>
          <div>
            <h2>Mesa de Ayuda, Soporte Técnico de Planta & Evidencias Drive · ${userName}</h2>
            <p class="mhb-subtitle">
              Bandeja de atención técnica para ${userName}: recepción automática por aplicativo asignado, visor de evidencias fotográficas en Drive y dictámenes de solución.
            </p>
          </div>
        </div>
      </div>

      <!-- FIGURA 7.1: BANDEJA DEV -->
      <div class="manual-screenshot-card">
        <div class="msc-frame">
          <img src="assets/manual/soporte_bandeja_dev.jpg" alt="Bandeja de Soporte Técnico del Desarrollador" class="msc-img" title="Clic para ampliar en 4K Ultra HD" />
          <div class="msc-badge-overlay">📸 Figura 7.1 · Bandeja de Soporte de Planta y Telemetría en Vivo</div>
        </div>
        <div class="msc-footer">
          <div class="msc-caption">
            <strong>Figura 7.1:</strong> Bandeja de Soporte de ${userName} con barra de telemetría (7 terminales conectadas, enlace activo), 4 tarjetas de conteo y auto-enrutamiento de aplicativos a cargo.
          </div>
          <button type="button" class="btn-zoom-img">
            <i data-lucide="maximize-2"></i> Ver Imagen Completa
          </button>
        </div>
      </div>

      <!-- EXPLICACIÓN PASO A PASO: DEV -->
      <div class="manual-guide-block">
        <h3 class="manual-block-title"><i data-lucide="list-ordered"></i> Paso a Paso: Telemetría y Recepción de Incidencias</h3>
        <div class="manual-steps-grid">
          <div class="manual-step-card">
            <div class="step-number">01</div>
            <div class="step-body">
              <h4>Barra de Telemetría en Vivo</h4>
              <p>En el extremo superior se visualiza la conexión con planta textil:</p>
              <ul>
                <li><strong>Enlace Planta Industrial STF:</strong> Comunicación directa sin intermediarios.</li>
                <li><strong>Terminales Conectadas:</strong> Computadores y tablets en planta interactuando con el sistema.</li>
                <li><strong>Protocolo SLA Activo:</strong> Cronómetro de respuesta en horas hábiles.</li>
                <li><strong>Botón Sincronizar Planta:</strong> Fuerza la actualización inmediata trayendo nuevos tickets de Google Sheets.</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">02</div>
            <div class="step-body">
              <h4>Auto-Enrutamiento por Aplicativo</h4>
              <p>Si un operario reporta una incidencia en <em>COLCHAS, GEO UBICACIÓN o OFICINA</em>, el sistema lo dirige automáticamente a la bandeja del programador responsable sin intervención manual.</p>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">03</div>
            <div class="step-body">
              <h4>Contadores de Estado Operativo</h4>
              <p>Tarjetas numéricas clasificadas por estado:</p>
              <ul>
                <li><strong>Total Solicitudes:</strong> Histórico acumulado.</li>
                <li><strong>Pendientes por Atender:</strong> Novedades que requieren dictamen inmediato.</li>
                <li><strong>Aceptadas en Solución:</strong> Solicitudes en proceso de ajuste.</li>
                <li><strong>Rechazadas / No Aplica:</strong> Desestimadas con justificación técnica.</li>
              </ul>
            </div>
          </div>
        </div>
      </div>

      <div class="manual-callout callout-dev">
        <div class="callout-icon"><i data-lucide="shield-alert"></i></div>
        <div class="callout-content">
          <h4>Seguridad: ¿Por qué no veo el botón Eliminar?</h4>
          <p>
            Por auditoría de planta y bitácora industrial en STF GROUP, los desarrolladores <strong>no pueden eliminar tickets ni acceder a la papelera</strong>. Toda solicitud debe ser resuelta formalmente mediante Aceptación o Rechazo fundamentado.
          </p>
        </div>
      </div>
    </div>
    `;
  }

  // ==========================================================================
  // VISTA DEL SUPER ADMINISTRADOR (OFICINA DE APLICATIVOS)
  // ==========================================================================
  return `
    <div class="manual-view-section">
      <!-- ENCABEZADO OFICIAL ADMINISTRADOR -->
      <div class="manual-header-banner">
        <div class="mhb-title-row">
          <div class="mhb-icon-badge"><i data-lucide="headphones"></i></div>
          <div>
            <h2>Mesa de Ayuda & Soporte Técnico · Supervisión Global de Planta (Administración)</h2>
            <p class="mhb-subtitle">
              Recepción centralizada de solicitudes reportadas desde planta (operarios y jefes de área), simulación de tickets, auto-enrutamiento inteligente hacia desarrolladores y auditoría de resolución.
            </p>
          </div>
        </div>
      </div>

      <!-- FIGURA 7.1: BANDEJA GLOBAL DE SOPORTE ADMIN -->
      <div class="manual-screenshot-card">
        <div class="msc-frame">
          <img src="assets/manual/soporte_admin_bandeja.png?v=1" alt="Bandeja Global de Soporte Técnico del Administrador" class="msc-img" title="Clic para ampliar en 4K Ultra HD" />
          <div class="msc-badge-overlay">📸 Figura 7.1 · Bandeja Global de Soporte, Telemetría de Planta y Dictamen de Solicitudes</div>
        </div>
        <div class="msc-footer">
          <div class="msc-caption">
            <strong>Figura 7.1:</strong> Consolidado administrativo de soporte: telemetría en vivo (7 terminales conectadas, protocolo SLA activo, botón Dejar en 0), botón '+ Nueva Solicitud (Simular Planta)', las 4 tarjetas de estado (Total 7, Pendientes 1, Aceptadas 4, Rechazadas 2), pestaña exclusiva 'Eliminadas' y tarjeta de solicitud AUDITORIA TECNICA (CORTE) auto-enrutada a Juan David.
          </div>
          <button type="button" class="btn-zoom-img">
            <i data-lucide="maximize-2"></i> Ver Imagen Completa
          </button>
        </div>
      </div>

      <!-- GUÍA PASO A PASO: FIGURA 7.1 -->
      <div class="manual-guide-block">
        <h3 class="manual-block-title"><i data-lucide="list-ordered"></i> Paso a Paso: Telemetría, Simulación y Dictámenes de Soporte</h3>
        <div class="manual-steps-grid">
          <div class="manual-step-card">
            <div class="step-number">01</div>
            <div class="step-body">
              <h4>Cápsula de Telemetría en Vivo de Planta Textil</h4>
              <p>Monitoreo de conectividad industrial en tiempo real situado en la franja superior:</p>
              <ul>
                <li><strong>Enlace Planta Industrial STF:</strong> Conexión continua con terminales de taller y líneas de costura.</li>
                <li><strong>7 Terminales Conectadas:</strong> Número de estaciones de trabajo activas reportando datos.</li>
                <li><strong>Protocolo SLA Activo:</strong> Temporizador oficial de respuesta en horas laborales.</li>
                <li><strong>Botón 'Sincronizar Planta':</strong> Actualiza de inmediato las solicitudes desde Google Sheets.</li>
                <li><strong>Botón 'Dejar en 0':</strong> Exclusivo del Administrador para resetear contadores de prueba.</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">02</div>
            <div class="step-body">
              <h4>Botón '+ Nueva Solicitud (Simular Planta)'</h4>
              <p>En el extremo superior derecho, el botón azul <strong>'+ Nueva Solicitud (Simular Planta)'</strong> permite al Administrador emitir un ticket de prueba como si fuera un operario en fábrica, facilitando la validación del enrutamiento automático hacia los ingenieros.</p>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">03</div>
            <div class="step-body">
              <h4>Las 4 Tarjetas de Estado Operativo</h4>
              <p>Balance consolidado de atención a usuarios fabriles:</p>
              <ul>
                <li><strong>Total Solicitudes (7):</strong> Acumulado de requerimientos registrados en bitácora.</li>
                <li><strong>Pendientes por Atender (1):</strong> Incidencias que esperan dictamen de la Dirección de Aplicativos o del ingeniero.</li>
                <li><strong>Aceptadas en Solución (4):</strong> Solicitudes en curso de ajuste con respuesta enviada a planta.</li>
                <li><strong>Rechazadas / No Aplica (2):</strong> Solicitudes desestimadas con causa técnica justificada.</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">04</div>
            <div class="step-body">
              <h4>Pestañas de Estado y Acceso Exclusivo a 'Eliminadas'</h4>
              <p>Filtros rápidos: <code>Todas (7)</code>, <code>Pendientes (1)</code>, <code>Aceptadas (4)</code>, <code>Rechazadas (2)</code> y la pestaña exclusiva <strong><code>Eliminadas (0)</code></strong>, que actúa como papelera de reciclaje accesible únicamente por el Super Administrador para depurar tickets erróneos o duplicados.</p>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">05</div>
            <div class="step-body">
              <h4>Filtro de Bandeja por Equipo y Búsqueda</h4>
              <p>El desplegable <strong>'Bandeja: Todo el Equipo de Desarrollo (7) ▾'</strong> permite alternar entre la visión global de la compañía o aislar los tickets asignados a un programador específico. Además, la barra de búsqueda predictiva localiza por código de ticket (ej. <code>STF-SUP-8271</code>), operario o título.</p>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">06</div>
            <div class="step-body">
              <h4>Anatomía del Ticket de Soporte</h4>
              <p>Cada tarjeta detalla con rigor técnico el reporte de la fábrica:</p>
              <ul>
                <li><strong>Insignias:</strong> Código (<code>STF-SUP-8271</code>), Sistema (<code>CALIDAD</code>), Tipo (<code>Actualización</code>) y Prioridad (<code>Normal</code>).</li>
                <li><strong>Título y Solicitante:</strong> <em>AUDITORIA TECNICA (CORTE)</em> emitido por Francia Mosquera (Calidad Corte) con fecha, hora y correo electrónico.</li>
                <li><strong>Reporte de Planta:</strong> Texto literal redactado por el operario describiendo la necesidad técnica.</li>
                <li><strong>Desarrollador Auto-Asignado:</strong> Vinculado de forma automática a <code>Juan David</code> con la etiqueta <code>Asignado a CALIDAD</code>.</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">07</div>
            <div class="step-body">
              <h4>Botones de Dictamen y Notificación en Planta</h4>
              <p>En el pie de la tarjeta, el Administrador y el programador disponen de acciones definitivas:</p>
              <ul>
                <li><strong>✓ Aceptar Solicitud (Verde):</strong> Aprueba la solicitud y pasa el requerimiento a desarrollo activo.</li>
                <li><strong>✕ Rechazar Solicitud (Rojo):</strong> Desestima el ticket fundamentando la razón técnica.</li>
                <li><strong>Eliminar (Icono Papelera):</strong> Permite borrar el ticket de forma segura (exclusivo Admin).</li>
                <li><strong>Feedback en Tiempo Real:</strong> Toda resolución se notifica automáticamente en la pantalla del operario solicitante en planta.</li>
              </ul>
            </div>
          </div>
        </div>
      </div>

      <!-- CALLOUT FINAL ADMINISTRADOR -->
      <div class="manual-callout callout-admin">
        <div class="callout-icon"><i data-lucide="shield-check"></i></div>
        <div class="callout-content">
          <h4>Gobernanza de Soporte y SLA Textil</h4>
          <p>
            Cada ticket resuelto alimenta automáticamente los indicadores de eficiencia en el módulo de Métricas. El tiempo transcurrido desde la emisión hasta el dictamen queda registrado con marca temporal inmutable en Google Sheets, garantizando transparencia operativa y cumplimiento de los acuerdos de nivel de servicio (SLA) de STF GROUP.
          </p>
        </div>
      </div>
    </div>
  `;
}


// ============================================================================
// APARTADO 6: EQUIPO DE APLICATIVOS & RENDIMIENTO DE INGENIERÍA
// ============================================================================
function renderManualSectionDevelopers(isAdmin, devList) {
  return `
    <div class="manual-view-section">
      <div class="manual-header-banner">
        <div class="mhb-title-row">
          <div class="mhb-icon-badge"><i data-lucide="users"></i></div>
          <div>
            <h2>Directorio de Desarrolladores, Rendimiento & Gestión de Usuarios</h2>
            <p class="mhb-subtitle">
              Métricas consolidadas de efectividad técnica, sincronización bidireccional con la hoja USUARIOS en Google Sheets y personalización de perfiles.
            </p>
          </div>
        </div>
      </div>

      <!-- FIGURA 6.1: DIRECTORIO DE DESARROLLADORES -->
      <div class="manual-screenshot-card">
        <div class="msc-frame">
          <img src="assets/manual/equipo_directorio.jpg" alt="Directorio de Desarrolladores STF GROUP" class="msc-img" title="Clic para ampliar en tamaño completo" />
          <div class="msc-badge-overlay">📸 Figura 6.1 · Directorio General de Desarrolladores y KPIs</div>
        </div>
        <div class="msc-footer">
          <div class="msc-caption">
            <strong>Figura 6.1:</strong> Vista consolidada del equipo de aplicativos con los 4 indicadores superiores (5 Ingenieros, 91.8% Cumplimiento, 92.8% Calidad QA, 8.4 Tareas/Sem) y listado oficial sincronizado con Google Sheets.
          </div>
          <button type="button" class="btn-zoom-img">
            <i data-lucide="maximize-2"></i> Ver Imagen Completa
          </button>
        </div>
      </div>

      <!-- EXPLICACIÓN PASO A PASO: DIRECTORIO -->
      <div class="manual-guide-block">
        <h3 class="manual-block-title"><i data-lucide="list-ordered"></i> Paso a Paso: Métricas del Equipo y Canales de Contacto</h3>
        <div class="manual-steps-grid">
          <div class="manual-step-card">
            <div class="step-number">01</div>
            <div class="step-body">
              <h4>Los 4 Indicadores Consolidados de Ingeniería</h4>
              <p>En el encabezado se audita el rendimiento conjunto de toda la oficina de aplicativos:</p>
              <ul>
                <li><strong>Programadores Activos:</strong> 5 Ingenieros asignados al 100% de su capacidad.</li>
                <li><strong>Cumplimiento a Tiempo:</strong> 91.8% (+3.4% de mejora frente al mes anterior).</li>
                <li><strong>Índice de Calidad QA:</strong> 92.8% de entregas aprobadas sin fallas críticas en planta.</li>
                <li><strong>Velocidad Promedio:</strong> 8.4 Tareas semanales con cadencia de entrega continua.</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">02</div>
            <div class="step-body">
              <h4>Sincronización en Vivo con Google Sheets</h4>
              <p>El indicador verde <code>● Hoja Sheets: Usuarios (Sincronizado)</code> certifica que los nombres, correos electrónicos corporativos, usuarios (@username) y roles provienen de la hoja maestra <code>USUARIOS</code> sin discrepancias locales.</p>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">03</div>
            <div class="step-body">
              <h4>El Equipo Oficial STF GROUP</h4>
              <p>El directorio reconoce formalmente a los 5 ingenieros:</p>
              <ul>
                <li><strong>Jose Guzman:</strong> <code>@jose@guzman</code> · joseoneiber711@gmail.com (3 Sistemas a cargo).</li>
                <li><strong>Juan David:</strong> <code>@juan@david</code> · juan.david@studiof.com.co (1 Sistema a cargo).</li>
                <li><strong>Esteban Escobar:</strong> <code>@esteban@escobar</code> · esteban.escobar@studiof.com.co (1 Sistema a cargo).</li>
                <li><strong>Jhon Eyder (Mocho):</strong> <code>@jhon@eyder</code> · jhon.eyder@studiof.com.co (1 Sistema a cargo).</li>
                <li><strong>Edwin Diaz:</strong> <code>@ediaz</code> · edwin.diaz@studiof.com.co (Admin Base & Dirección de Aplicativos).</li>
              </ul>
            </div>
          </div>
        </div>
      </div>

      <!-- FIGURA 5.2: MODAL ACTUALIZAR FOTO DE PERFIL -->
      <div class="manual-screenshot-card">
        <div class="msc-frame">
          <img src="${isAdmin ? 'assets/manual/equipo_admin_modal_foto.png?v=1' : 'assets/manual/equipo_modal_foto.jpg'}" alt="Modal de Actualización de Foto de Perfil" class="msc-img" title="Clic para ampliar en 4K Ultra HD" />
          <div class="msc-badge-overlay">📸 ${isAdmin ? 'Figura 5.2 · Modal de Actualización de Foto de Perfil (Admin & Desarrollo)' : 'Figura 5.2 · Modal de Actualización de Foto de Perfil'}</div>
        </div>
        <div class="msc-footer">
          <div class="msc-caption">
            ${isAdmin 
              ? '<strong>Figura 5.2:</strong> Modal interactivo de personalización de foto de perfil para el Administrador (Edwin Diaz · Admin & Desarrollo): vista previa en tiempo real, carga directa de archivos (JPG, PNG, WEBP, GIF), enlace web con botón Probar y selección de avatares oficiales.'
              : '<strong>Figura 5.2:</strong> Modal interactivo de personalización de foto de perfil con vista previa en tiempo real, carga por arrastre, enlace URL o selección de avatares oficiales.'}
          </div>
          <button type="button" class="btn-zoom-img">
            <i data-lucide="maximize-2"></i> Ver Imagen Completa
          </button>
        </div>
      </div>

      <!-- EXPLICACIÓN PASO A PASO: CAMBIO DE FOTO -->
      <div class="manual-guide-block">
        <h3 class="manual-block-title"><i data-lucide="camera"></i> Paso a Paso: Cómo Cambiar tu Foto de Perfil</h3>
        <div class="manual-steps-grid">
          <div class="manual-step-card">
            <div class="step-number">04</div>
            <div class="step-body">
              <h4>Abrir el Modal de Foto</h4>
              <p>En tu propia fila del directorio (identificada con la etiqueta azul <em>[tú]</em>), haz clic en el botón <strong>"📷 Cambiar Mi Foto"</strong>. También puedes hacer clic sobre tu avatar en la esquina superior derecha del encabezado principal.</p>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">05</div>
            <div class="step-body">
              <h4>3 Métodos para Asignar tu Foto</h4>
              <p>El sistema te ofrece total flexibilidad:</p>
              <ul>
                <li><strong>1. Arrastrar o Subir Archivo:</strong> Admite imágenes en formato JPG, PNG, WEBP o GIF con auto-recorte cuadrado automático.</li>
                <li><strong>2. Enlace Directo:</strong> Pega una URL de internet y presiona el botón <em>Probar</em>.</li>
                <li><strong>3. Avatares Oficiales:</strong> Si no tienes una foto a mano, selecciona cualquiera de los 5 avatares predeterminados con un solo clic.</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">06</div>
            <div class="step-body">
              <h4>Guardar y Persistir</h4>
              <p>Presiona el botón <strong>"✓ Guardar Foto"</strong>. Tu nueva imagen se actualizará al instante en la barra superior, en las tarjetas del Dashboard, en el Calendario y quedará guardada de forma permanente para tus próximas sesiones.</p>
            </div>
          </div>
        </div>
      </div>

      <div class="manual-callout ${isAdmin ? 'callout-admin' : 'callout-dev'}">
        <div class="callout-icon"><i data-lucide="${isAdmin ? 'crown' : 'shield-check'}"></i></div>
        <div class="callout-content">
          <h4>${isAdmin ? 'Gestión de Nuevos Programadores' : 'Seguridad de tu Cuenta de Ingeniero'}</h4>
          <p>
            ${isAdmin 
              ? 'Como Administrador tienes habilitado el botón <code>+ Nuevo Dev</code> para registrar nuevos programadores en Google Sheets asignándoles rol y credenciales.' 
              : 'Tu perfil está vinculado a tu cuenta en Google Sheets. Tu contraseña oficial es fija y segura, y puedes actualizar tu fotografía en cualquier momento.'}
          </p>
        </div>
      </div>
    </div>
  `;
}

// ============================================================================
// APARTADO 6: MÉTRICAS DE CALIDAD, QA & ANALYTICS
// ============================================================================
function renderManualSectionAnalytics(isAdmin, allSystems, myApps, userName) {
  if (!isAdmin) {
    // VISTA DEL DESARROLLADOR: MÉTRICAS PERSONALES
    return `
    <div class="manual-view-section">
      <div class="manual-header-banner">
        <div class="mhb-title-row">
          <div class="mhb-icon-badge"><i data-lucide="bar-chart-2"></i></div>
          <div>
            <h2>Métricas de Calidad, QA & Analítica Personal · ${userName}</h2>
            <p class="mhb-subtitle">
              Tus métricas personales de calidad y avance de ingeniería: defectos resueltos, avance ponderado de tus aplicativos y cumplimiento de SLA.
            </p>
          </div>
        </div>
      </div>

      <!-- FIGURA 6.1 DEV: KPIS PERSONALES -->
      <div class="manual-screenshot-card">
        <div class="msc-frame">
          <img src="assets/manual/metricas_kpis_dev.png" alt="Métricas Personales de QA & Avance" class="msc-img" title="Clic para ampliar en 4K Ultra HD" />
          <div class="msc-badge-overlay">📸 Figura 6.1 · Indicadores Personales de Calidad & QA</div>
        </div>
        <div class="msc-footer">
          <div class="msc-caption">
            <strong>Figura 6.1:</strong> Las 4 tarjetas superiores de calidad de ${userName}: Sistemas Auditados (3), Avance Ponderado (69.0%), Incidencias QA (34 detectadas, 28 subsanadas al 82%) e Índice de Eficiencia (95% SLA).
          </div>
          <button type="button" class="btn-zoom-img">
            <i data-lucide="maximize-2"></i> Ver Imagen Completa
          </button>
        </div>
      </div>

      <!-- EXPLICACIÓN PASO A PASO: KPIS DEV -->
      <div class="manual-guide-block">
        <h3 class="manual-block-title"><i data-lucide="list-ordered"></i> Paso a Paso: Interpretación de los Indicadores QA Personales</h3>
        <div class="manual-steps-grid">
          <div class="manual-step-card">
            <div class="step-number">01</div>
            <div class="step-body">
              <h4>Sistemas Auditados</h4>
              <p>Conteo oficial de aplicativos a cargo de ${userName} que se encuentran en ciclo de vida activo (ej. <em>3 Sistemas</em>).</p>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">02</div>
            <div class="step-body">
              <h4>Avance Ponderado Consolidado</h4>
              <p>Promedio ponderado global según las fases completadas (ej. <em>69.0% · 1 en Producción, 2 en curso</em>). Al certificar fases en auditoría, este porcentaje sube de inmediato.</p>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">03</div>
            <div class="step-body">
              <h4>Control de Incidencias QA</h4>
              <p>Monitoreo de bugs detectados durante pruebas de laboratorio y planta:</p>
              <ul>
                <li><strong>34 Detectadas:</strong> Novedades reportadas en pruebas técnicas.</li>
                <li><strong>28 Subsanadas (82%):</strong> Defectos corregidos y validados por la Dirección de Aplicativos.</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">04</div>
            <div class="step-body">
              <h4>Índice de Eficiencia (SLA)</h4>
              <p>Medición del cumplimiento en tiempo (ej. <em>95% SLA · 100% en tiempo</em>). Refleja la estabilidad del software entregado y la ausencia de rebrotes de bugs en planta.</p>
            </div>
          </div>
        </div>
      </div>

      <div class="manual-callout callout-dev">
        <div class="callout-icon"><i data-lucide="check-circle-2"></i></div>
        <div class="callout-content">
          <h4>Compromiso de Calidad para el Desarrollador</h4>
          <p>
            Para mantener tu indicador de calidad por encima del 90%, asegúrate de subsanar los defectos reportados en la barra naranja antes de solicitar el pase a la Fase 6 de Salida en Vivo.
          </p>
        </div>
      </div>
    </div>
    `;
  }

  // ==========================================================================
  // VISTA DEL SUPER ADMINISTRADOR (OFICINA DE APLICATIVOS)
  // ==========================================================================
  return `
    <div class="manual-view-section">
      <!-- ENCABEZADO OFICIAL ADMINISTRADOR -->
      <div class="manual-header-banner">
        <div class="mhb-title-row">
          <div class="mhb-icon-badge"><i data-lucide="bar-chart-2"></i></div>
          <div>
            <h2>Métricas de Calidad, QA & Analítica Industrial · STF GROUP (Administración)</h2>
            <p class="mhb-subtitle">
              Supervisión ejecutiva de calidad en toda la compañía: control de defectos, estabilidad en planta textil, cobertura de digitalización por área y balanceo de carga del equipo de ingeniería.
            </p>
          </div>
        </div>
      </div>

      <!-- FIGURA 6.1: PANEL EJECUTIVO DE KPIS GLOBALES Y CUADRANTES SUPERIORES -->
      <div class="manual-screenshot-card">
        <div class="msc-frame">
          <img src="assets/manual/metricas_admin_kpis.png?v=1" alt="Panel Ejecutivo de Calidad y KPIs Globales QA" class="msc-img" title="Clic para ampliar en 4K Ultra HD" />
          <div class="msc-badge-overlay">📸 Figura 6.1 · Métricas Globales de QA, Macro-KPIs y Cuadrantes Analíticos Superiores</div>
        </div>
        <div class="msc-footer">
          <div class="msc-caption">
            <strong>Figura 6.1:</strong> Consolidado global de la compañía: selector de equipo (Todo el Equipo · Consolidado STF), las 4 tarjetas maestras (7 Sistemas, 56.0% Avance Ponderado, 85 Incidencias QA con 79% subsanadas, 94% Eficiencia SLA) y los dos primeros cuadrantes analíticos (Donut 56% y Barras comparativas de Incidencias QA).
          </div>
          <button type="button" class="btn-zoom-img">
            <i data-lucide="maximize-2"></i> Ver Imagen Completa
          </button>
        </div>
      </div>

      <!-- GUÍA PASO A PASO: FIGURA 6.1 -->
      <div class="manual-guide-block">
        <h3 class="manual-block-title"><i data-lucide="list-ordered"></i> Paso a Paso: Macro-KPIs de Calidad y Gobernanza QA</h3>
        <div class="manual-steps-grid">
          <div class="manual-step-card">
            <div class="step-number">01</div>
            <div class="step-body">
              <h4>Selector de Filtro de Equipo</h4>
              <p>En el encabezado del panel se ubica el selector <strong>'Todo el Equipo (Consolidado STF) ▾'</strong>. Permite al Administrador auditar las métricas consolidadas de la planta o filtrar por un ingeniero en específico (<em>Jose Guzman, Juan David, Esteban Escobar, Jhon Eyder, Edwin Diaz</em>) para revisar su aporte individual.</p>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">02</div>
            <div class="step-body">
              <h4>Las 4 Tarjetas Maestras de Control</h4>
              <p>Indicadores estratégicos calculados en tiempo real:</p>
              <ul>
                <li><strong>Sistemas Auditados (7 Sistemas):</strong> Totalidad de macro-sistemas del portafolio bajo supervisión técnica activa.</li>
                <li><strong>Avance Ponderado (56.0%):</strong> Progreso global de desarrollo (1 sistema en Producción y 6 en curso).</li>
                <li><strong>Incidencias QA (85 Detectadas):</strong> 67 incidencias subsanadas formalmente (tasa de resolución del <strong>79%</strong>).</li>
                <li><strong>Índice de Eficiencia (94% SLA):</strong> 100% de entregables completados dentro del tiempo pactado sin desvíos críticos.</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">03</div>
            <div class="step-body">
              <h4>Cuadrante 1: Avance Ponderado por Marca / Categoría</h4>
              <p>Gráfica de dona circular con el <strong>56% PROMEDIO</strong> en el centro. Detalla el peso porcentual de cada sistema de la compañía:</p>
              <ul>
                <li><code>TORRE DE CONTROL (Esteban):</code> 25% de avance.</li>
                <li><code>LABORATORIO (Edwin):</code> 5% de avance.</li>
                <li><code>GEO UBICACION TALLERES (Jose):</code> 10% de avance.</li>
                <li><code>OFICINA - APLICATIVOS (Jose):</code> 100% completado.</li>
                <li><code>CALIDAD (Juan):</code> 80% de avance.</li>
                <li><code>TINTORERIA (Jhon):</code> 75% de avance.</li>
                <li><code>COLCHAS (Jose):</code> 98% en certificación final.</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">04</div>
            <div class="step-body">
              <h4>Cuadrante 2: Estado de Pruebas QA & Incidencias</h4>
              <p>Comparativa visual por sistema antes de autorizar la salida en vivo:</p>
              <ul>
                <li><strong>Barras Naranjas:</strong> Incidencias detectadas durante auditoría.</li>
                <li><strong>Barras Azules:</strong> Incidencias subsanadas y aprobadas por la Dirección de Aplicativos.</li>
                <li><strong>Telemetría de Cierre:</strong> 85 detectadas · 67 (79%) subsanadas · <strong>0 Bugs Críticos en Planta (Estable)</strong> · <strong>98.5% AQL</strong> (Límite de Calidad Aceptable de estándar industrial textil).</li>
              </ul>
            </div>
          </div>
        </div>
      </div>

      <!-- FIGURA 6.2: LOS 4 CUADRANTES ANALÍTICOS COMPLETOS -->
      <div class="manual-screenshot-card">
        <div class="msc-frame">
          <img src="assets/manual/metricas_admin_graficas.png?v=1" alt="Los 4 Cuadrantes Analíticos de Planta y Balanceo de Carga" class="msc-img" title="Clic para ampliar en 4K Ultra HD" />
          <div class="msc-badge-overlay">📸 Figura 6.2 · Los 4 Cuadrantes Analíticos: Donut, Pruebas QA, Madurez por Área y Balanceo de Carga</div>
        </div>
        <div class="msc-footer">
          <div class="msc-caption">
            <strong>Figura 6.2:</strong> Vista integral de los 4 cuadrantes analíticos: Avance Ponderado (Donut 56%), Estado de Pruebas QA (79% subsanadas), Cobertura de Digitalización por Área de Planta (69% de madurez fabril) y Balanceo de Capacidad & Carga del Equipo con semáforos de saturación de ingeniería.
          </div>
          <button type="button" class="btn-zoom-img">
            <i data-lucide="maximize-2"></i> Ver Imagen Completa
          </button>
        </div>
      </div>

      <!-- GUÍA PASO A PASO: FIGURA 6.2 -->
      <div class="manual-guide-block">
        <h3 class="manual-block-title"><i data-lucide="pie-chart"></i> Paso a Paso: Madurez de Digitalización y Balanceo de Carga</h3>
        <div class="manual-steps-grid">
          <div class="manual-step-card">
            <div class="step-number">05</div>
            <div class="step-body">
              <h4>Cuadrante 3: Cobertura de Digitalización por Área de Planta</h4>
              <p>Mide la penetración de software en la cadena de confección de STF GROUP (<strong>69% Cobertura Planta</strong>):</p>
              <ul>
                <li><strong>Manufactura (Colchas):</strong> 100% En Producción.</li>
                <li><strong>Aseguramiento Calidad (CALIDAD AQL):</strong> 100% En Producción.</li>
                <li><strong>Torre de Control & Aplicativos:</strong> 100% En Producción.</li>
                <li><strong>Planta Textil (Tintorería):</strong> 100% En Producción.</li>
                <li><strong>Logística & Satélites (GEO):</strong> 10% En Desarrollo.</li>
                <li><strong>Control Textil (Laboratorio):</strong> 5% En Desarrollo.</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">06</div>
            <div class="step-body">
              <h4>Cuadrante 4: Balanceo de Capacidad & Carga del Equipo</h4>
              <p>Monitoreo de saturación de ingeniería frente al benchmark del 100% para evitar sobrecargas:</p>
              <ul>
                <li><strong>Jose Guzman:</strong> <code>60% Carga Asignada</code> · 0 activas / 3 sistemas · <span style="color:#10B981; font-weight:700;">✓ Carga Óptima</span>.</li>
                <li><strong>Juan David:</strong> <code>45% Carga Asignada</code> · 3 activas / 1 sistema · <span style="color:#10B981; font-weight:700;">✓ Carga Óptima</span>.</li>
                <li><strong>Esteban Escobar:</strong> <code>30% Carga Asignada</code> · 2 activas / 1 sistema · <span style="color:#10B981; font-weight:700;">✓ Carga Óptima</span>.</li>
                <li><strong>Jhon Eyder (Mocho):</strong> <code>30% Carga Asignada</code> · 2 activas / 1 sistema · <span style="color:#10B981; font-weight:700;">✓ Carga Óptima</span>.</li>
                <li><strong>Edwin Diaz:</strong> <code>20% Carga Asignada</code> · 0 activas / 1 sistema · <span style="color:#3B82F6; font-weight:700;">✓ Capacidad Libre</span>.</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">07</div>
            <div class="step-body">
              <h4>Gobernanza de Carga y Redistribución</h4>
              <p>Si un desarrollador supera el <strong>80% de saturación</strong>, el sistema emite una alerta visual en amarillo/rojo para que la Dirección de Aplicativos reasigne los nuevos requerimientos a ingenieros con capacidad libre disponible (como Edwin o Esteban), garantizando un ritmo sostenible y entregas a tiempo.</p>
            </div>
          </div>
        </div>
      </div>

      <!-- CALLOUT FINAL ADMINISTRADOR -->
      <div class="manual-callout callout-admin">
        <div class="callout-icon"><i data-lucide="shield-check"></i></div>
        <div class="callout-content">
          <h4>Gobernanza de Datos y Telemetría en Tiempo Real</h4>
          <p>
            Todas las métricas de este módulo se calculan de manera automática a partir de las auditorías de fases en <code>SISTEMAS_WEB</code> y las calificaciones en <code>CONTROL_TAREAS</code> de Google Sheets. Ningún dato requiere digitación manual, garantizando auditoría 100% inmutable y transparente para la Dirección de Operaciones.
          </p>
        </div>
      </div>
    </div>
  `;
}


// ============================================================================
// APARTADO 8: BASE DE DATOS EN GOOGLE SHEETS & ARQUITECTURA
// ============================================================================
function renderManualSectionSheets(isAdmin) {
  if (!isAdmin) {
    // VISTA DEL DESARROLLADOR: EXPLICACIÓN DE ARQUITECTURA CLOUD & SHEETS
    return `
    <div class="manual-view-section">
      <div class="manual-header-banner">
        <div class="mhb-title-row">
          <div class="mhb-icon-badge"><i data-lucide="database"></i></div>
          <div>
            <h2>Base de Datos Cloud en Google Sheets & Parámetros · Vista Desarrollador</h2>
            <p class="mhb-subtitle">
              Estructura relacional de hojas maestras conectadas en tiempo real sin servidores complejos: trazabilidad inmutable y sincronización automática de tus tareas.
            </p>
          </div>
        </div>
      </div>

      <div class="manual-guide-block">
        <h3 class="manual-block-title"><i data-lucide="table"></i> Las Hojas Maestras Oficiales de la Plataforma</h3>
        <div class="manual-steps-grid">
          <div class="manual-step-card">
            <div class="step-number">01</div>
            <div class="step-body">
              <h4>USUARIOS</h4>
              <p>Credenciales de acceso, contraseñas oficiales fijas, nombres completos, correos y roles (admin vs desarrollador).</p>
            </div>
          </div>
          <div class="manual-step-card">
            <div class="step-number">02</div>
            <div class="step-body">
              <h4>SISTEMAS_WEB</h4>
              <p>Registro maestro de aplicativos, marcas (Studio F, ELA), URLs activas, líderes asignados y fechas límites.</p>
            </div>
          </div>
          <div class="manual-step-card">
            <div class="step-number">03</div>
            <div class="step-body">
              <h4>CONTROL_TAREAS</h4>
              <p>Módulos asignados, ponderación porcentual, estados de desarrollo y dictamen QA formal.</p>
            </div>
          </div>
          <div class="manual-step-card">
            <div class="step-number">04</div>
            <div class="step-body">
              <h4>BITACORA_HISTORIAL</h4>
              <p>Registro inmutable de auditoría con fecha, hora, usuario y acción ejecutada para control de la Dirección de Aplicativos.</p>
            </div>
          </div>
        </div>
      </div>

      <div class="manual-callout callout-dev">
        <div class="callout-icon"><i data-lucide="shield-check"></i></div>
        <div class="callout-content">
          <h4>Sincronización Transparente</h4>
          <p>
            Tus avances de fase, tareas completadas y observaciones se guardan de forma instantánea en Google Sheets sin que tengas que realizar ninguna acción manual de guardado.
          </p>
        </div>
      </div>
    </div>
    `;
  }

  // ==========================================================================
  // VISTA DEL SUPER ADMINISTRADOR: CONFIGURACIÓN DEL SISTEMA & AJUSTES
  // ==========================================================================
  return `
    <div class="manual-view-section">
      <!-- ENCABEZADO OFICIAL ADMINISTRADOR -->
      <div class="manual-header-banner">
        <div class="mhb-title-row">
          <div class="mhb-icon-badge"><i data-lucide="settings"></i></div>
          <div>
            <h2>Configuración del Sistema, Parámetros SDLC & Bóveda Cloud · STF GROUP (Administración)</h2>
            <p class="mhb-subtitle">
              Gobierno centralizado de parámetros de ingeniería: ponderación de fases SDLC, sincronización con las 5 hojas maestras de Google Sheets, calibración de metas de sprints y bóveda de respaldos JSON.
            </p>
          </div>
        </div>
      </div>

      <!-- FIGURA 8.1: GOBERNANZA SDLC Y MOTOR CLOUD GOOGLE SHEETS -->
      <div class="manual-screenshot-card">
        <div class="msc-frame">
          <img src="assets/manual/ajustes_admin_gobernanza_sheets.png?v=1" alt="Configuración del Sistema - Gobernanza SDLC y Motor Cloud" class="msc-img" title="Clic para ampliar en 4K Ultra HD" />
          <div class="msc-badge-overlay">📸 Figura 8.1 · Gobernanza de Fases SDLC y Motor Cloud Google Sheets & Correos</div>
        </div>
        <div class="msc-footer">
          <div class="msc-caption">
            <strong>Figura 8.1:</strong> Panel superior de Ajustes: las 4 tarjetas de control (Estándar SDLC 6 Fases 100%, Sincronización 5 Hojas Maestras, Benchmark 25 Mods/Mes, Alertas a 5 Días), Bloque 1 de Gobernanza de Fases (ponderaciones auditadas) y Bloque 2 de Motor Cloud (estado de sincronización de hojas y switches de automatización).
          </div>
          <button type="button" class="btn-zoom-img">
            <i data-lucide="maximize-2"></i> Ver Imagen Completa
          </button>
        </div>
      </div>

      <!-- GUÍA PASO A PASO: FIGURA 8.1 -->
      <div class="manual-guide-block">
        <h3 class="manual-block-title"><i data-lucide="list-ordered"></i> Paso a Paso: Gobernanza SDLC y Motor de Sincronización Cloud</h3>
        <div class="manual-steps-grid">
          <div class="manual-step-card">
            <div class="step-number">01</div>
            <div class="step-body">
              <h4>Las 4 Tarjetas de Diagnóstico del Entorno</h4>
              <p>En el encabezado superior se auditan los parámetros maestros:</p>
              <ul>
                <li><strong>Estándar SDLC Auditado:</strong> <code>6 Fases (100%)</code> con calidad mínima de 95% AQL.</li>
                <li><strong>Sincronización Cloud:</strong> <code>5 Hojas Maestras</code> activas con enlace bidireccional permanente.</li>
                <li><strong>Benchmark de Ingeniería:</strong> <code>25 Módulos / Mes</code> (Meta trimestral del 85% · 8 Mods/Sem).</li>
                <li><strong>Motor Preventivo SLA & Correos:</strong> <code>Alerta a 5 Días</code> con notificaciones MailApp y campana activa.</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">02</div>
            <div class="step-body">
              <h4>Bloque 1 · Gobernanza de Fases & Estándar SDLC</h4>
              <p>Permite a la Dirección de Aplicativos calibrar el peso porcentual de cada etapa:</p>
              <ul>
                <li><strong>1. Levantamiento & Requisitos:</strong> <code>10 %</code> (Historias de usuario y criterios de aceptación).</li>
                <li><strong>2. Arquitectura & Diseño UI/UX:</strong> <code>15 %</code> (Base de datos y wireframes).</li>
                <li><strong>3. Desarrollo Backend & Lógica Core:</strong> <code>30 %</code> (APIs y fórmulas químicas/técnicas).</li>
                <li><strong>4. Frontend & Integración de Interfaces:</strong> <code>25 %</code> (Pantallas y validaciones).</li>
                <li><strong>5. Pruebas QA, Seguridad & UAT:</strong> <code>15 %</code> (Corrección de incidencias).</li>
                <li><strong>6. Despliegue & Salida a Producción:</strong> <code>5 %</code> (Capacitación y salida en vivo).</li>
                <li><strong>Botones de Acción:</strong> <strong>'Oficial'</strong> para restaurar la plantilla predeterminada y <strong>'Aplicar'</strong> (azul) para asentar la nueva ponderación matemática.</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">03</div>
            <div class="step-body">
              <h4>Bloque 2 · Motor Cloud Google Sheets & Correos</h4>
              <p>Supervisa el enlace con la base de datos en la nube:</p>
              <ul>
                <li><strong>Estado de las 5 Hojas Maestras:</strong> Indicadores verdes de sincronización para <code>USUARIOS</code>, <code>PORTAFOLIO_SISTEMAS</code>, <code>SISTEMAS_WEB</code>, <code>CONTROL_TAREAS</code> y <code>BITACORA_HISTORIAL</code> con marca de fecha/hora de última sincronización.</li>
                <li><strong>Botón 'Sincronizar Todo hacia Sheets' (Azul):</strong> Envía de forma forzada todos los cambios locales a la nube.</li>
                <li><strong>Botón 'Traer Datos de la Nube':</strong> Descarga los últimos datos actualizados por otros usuarios.</li>
                <li><strong>Botón 'Webhook':</strong> Permite inspeccionar la URL del Google Apps Script desplegado.</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">04</div>
            <div class="step-body">
              <h4>Switches de Automatización y Alertas</h4>
              <p>Controles deslizantes de activación inmediata:</p>
              <ul>
                <li><strong>Notificaciones por Correo Corporativo (MailApp):</strong> Envía correos automáticos al programador cuando se le asigna o audita una tarea.</li>
                <li><strong>Sincronización Cloud Instantánea (Auto-Sync):</strong> Respalda en segundo plano cada cambio de fase o tarea sin requerir clics adicionales.</li>
                <li><strong>Alertas Preventivas en Campana de Supervisión:</strong> Activa avisos visuales en la campana superior para tareas próximas a vencer.</li>
              </ul>
            </div>
          </div>
        </div>
      </div>

      <!-- FIGURA 8.2: METAS DE SPRINTS Y BÓVEDA DE RESPALDO -->
      <div class="manual-screenshot-card">
        <div class="msc-frame">
          <img src="assets/manual/ajustes_admin_metas_boveda.png?v=1" alt="Metas de Sprints y Bóveda de Respaldo" class="msc-img" title="Clic para ampliar en 4K Ultra HD" />
          <div class="msc-badge-overlay">📸 Figura 8.2 · Metas de Sprints, Cuotas de Ingeniería y Bóveda de Respaldo JSON</div>
        </div>
        <div class="msc-footer">
          <div class="msc-caption">
            <strong>Figura 8.2:</strong> Panel inferior de Ajustes: Bloque 3 (Metas de Sprints, Cuota Mensual Proporcional por Desarrollador y botón Guardar Metas) y Bloque 4 (Bóveda de Respaldo JSON, Exportación a Excel CSV, Restablecimiento de Fábrica y selector de Modo Claro/Oscuro).
          </div>
          <button type="button" class="btn-zoom-img">
            <i data-lucide="maximize-2"></i> Ver Imagen Completa
          </button>
        </div>
      </div>

      <!-- GUÍA PASO A PASO: FIGURA 8.2 -->
      <div class="manual-guide-block">
        <h3 class="manual-block-title"><i data-lucide="shield"></i> Paso a Paso: Metas de Ingeniería, Bóveda de Respaldo y Mantenimiento</h3>
        <div class="manual-steps-grid">
          <div class="manual-step-card">
            <div class="step-number">05</div>
            <div class="step-body">
              <h4>Bloque 3 · Metas de Sprints, Benchmarks & Reglas SLA</h4>
              <p>Calibración de umbrales que alimentan las gráficas del Dashboard:</p>
              <ul>
                <li><strong>Meta Mensual de Equipo:</strong> <code>25 Módulos / Mes</code>.</li>
                <li><strong>Meta Semanal (Sprint):</strong> <code>8 Módulos / Sem</code>.</li>
                <li><strong>Meta Global Trimestral (Q4):</strong> <code>85 % Avance Global</code>.</li>
                <li><strong>Alerta Preventiva SLA & QA:</strong> <code>5 Días SLA</code> / <code>95 % QA Mín</code>.</li>
                <li><strong>Botón 'Guardar Metas' (Azul):</strong> Aplica las nuevas metas con impacto en vivo en la Curva S y velocímetros.</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">06</div>
            <div class="step-body">
              <h4>Cuota Mensual Proporcional por Desarrollador</h4>
              <p>Distribución equitativa de la meta de 25 módulos mensuales entre los ingenieros:</p>
              <ul>
                <li><strong>Jose Guzman:</strong> <code>10 Mods/Mes</code> (Líder técnico de planta).</li>
                <li><strong>Juan David:</strong> <code>6 Mods/Mes</code> (Especialista en Calidad & Corte).</li>
                <li><strong>Jhon Eyder (Mocho):</strong> <code>6 Mods/Mes</code> (Especialista en Tintorería).</li>
                <li><strong>Esteban Escobar:</strong> <code>5 Mods/Mes</code> (Torre de Control & Logística).</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">07</div>
            <div class="step-body">
              <h4>Bloque 4 · Bóveda de Respaldo JSON y Exportación a Excel</h4>
              <p>Mantenimiento y contingencia de la información:</p>
              <ul>
                <li><strong>Descargar Respaldo JSON:</strong> Genera un snapshot completo descargable con todos los sistemas, fases, tareas, calificaciones y usuarios.</li>
                <li><strong>Restaurar / Importar JSON:</strong> Permite restaurar el sistema a partir de un archivo de respaldo previo en segundos.</li>
                <li><strong>Exportar Inventario a Excel (CSV):</strong> Descarga una hoja de cálculo gerencial con los avances porcentuales, fechas límites y responsables para juntas de gerencia.</li>
                <li><strong>Restablecer Datos Oficiales:</strong> Limpia la caché local y vuelve a sincronizar la base oficial certificada de STF GROUP.</li>
              </ul>
            </div>
          </div>

          <div class="manual-step-card">
            <div class="step-number">08</div>
            <div class="step-body">
              <h4>Selector de Tema Visual</h4>
              <p>Permite alternar entre el <strong>'Modo Claro'</strong> estándar de alta luminosidad y el <strong>'Modo Oscuro'</strong> para jornadas nocturnas o ambientes de planta con baja iluminación.</p>
            </div>
          </div>
        </div>
      </div>

      <!-- CALLOUT FINAL ADMINISTRADOR -->
      <div class="manual-callout callout-admin">
        <div class="callout-icon"><i data-lucide="lock"></i></div>
        <div class="callout-content">
          <h4>Seguridad y Respaldo Continuo de STF GROUP</h4>
          <p>
            Los respaldos generados en la bóveda incluyen la totalidad de las ponderaciones de fases, historial de calificaciones QA, usuarios activos y enlaces a SharePoint y repositorios de software. Se recomienda realizar una descarga de respaldo JSON al término de cada sprint mensual.
          </p>
        </div>
      </div>
    </div>
  `;
}


// ============================================================================
// APARTADO 9: ACCESO, ROLES & SEGURIDAD
// ============================================================================
function renderManualSectionIntro(isAdmin, session, userName, myApps, totalApps) {
  return `
    <div class="manual-view-section">
      <div class="manual-header-banner">
        <div class="mhb-title-row">
          <div class="mhb-icon-badge"><i data-lucide="key-round"></i></div>
          <div>
            <h2>Credenciales Oficiales, Seguridad & Recuperación de Acceso</h2>
            <p class="mhb-subtitle">
              Mecanismos de autenticación, contraseñas fijas blindadas y restablecimiento seguro vía correo electrónico.
            </p>
          </div>
        </div>
      </div>

      <div class="manual-guide-block">
        <h3 class="manual-block-title"><i data-lucide="lock"></i> Tu Cuenta en el Sistema</h3>
        <p>Tu cuenta actual es <strong>${session.username || 'usuario'}</strong> con el perfil de <strong>${isAdmin ? 'Super Administrador (Oficina de Aplicativos)' : 'Desarrollador de Software'}</strong>.</p>
        <p>Las contraseñas se encuentran resguardadas y no se pierden al sincronizar con Google Sheets.</p>
      </div>

      <div class="manual-guide-block">
        <h3 class="manual-block-title"><i data-lucide="mail"></i> Recuperación de Contraseña Olvidada (Código OTP)</h3>
        <div class="manual-steps-grid">
          <div class="manual-step-card">
            <div class="step-number">01</div>
            <div class="step-body">
              <h4>Solicitar Código</h4>
              <p>En la pantalla de inicio de sesión haz clic en <em>"¿Olvidaste tu contraseña?"</em> e introduce tu usuario o correo corporativo STF.</p>
            </div>
          </div>
          <div class="manual-step-card">
            <div class="step-number">02</div>
            <div class="step-body">
              <h4>Revisar Bandeja de Entrada</h4>
              <p>El backend de Google Apps Script genera un token de 6 dígitos numéricos y lo envía a tu Gmail corporativo.</p>
            </div>
          </div>
          <div class="manual-step-card">
            <div class="step-number">03</div>
            <div class="step-body">
              <h4>Ingresar Nuevo Password</h4>
              <p>Escribe el código recibido y tu nueva contraseña. El sistema actualiza la fila correspondiente en la hoja <code>USUARIOS</code> de Google Sheets.</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  `;
}

// Exportar globalmente
window.renderManualNativeView = renderManualNativeView;
window.switchManualTab = switchManualTab;
window.toggleManualRoleView = toggleManualRoleView;
window.setManualSimulatedDev = setManualSimulatedDev;

/* ====================================================================
   VISOR INTERACTIVO 4K DE CAPTURAS (LIGHTBOX CON ZOOM + PAN / DRAG)
   ==================================================================== */
let mivScale = 1.0;
let mivTranslateX = 0;
let mivTranslateY = 0;
let mivIsDragging = false;
let mivStartX = 0;
let mivStartY = 0;
let mivCurrentSrc = '';
let mivListenersAttached = false;

function ensureManualImageViewerInDOM() {
  if (document.getElementById('manualImageViewerModal')) return;

  const modalHtml = `
    <div id="manualImageViewerModal" class="miv-modal" style="display:none;" role="dialog" aria-modal="true" aria-label="Visor 4K de Captura">
      <div class="miv-backdrop" onclick="closeManualImageViewer()"></div>
      <div class="miv-container">
        <div class="miv-topbar">
          <div class="miv-info">
            <span class="miv-badge">
              <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="m12 3-1.912 5.813a2 2 0 0 1-1.275 1.275L3 12l5.813 1.912a2 2 0 0 1 1.275 1.275L12 21l1.912-5.813a2 2 0 0 1 1.275-1.275L21 12l-5.813-1.912a2 2 0 0 1-1.275-1.275L12 3Z"/></svg>
              4K ULTRA HD
            </span>
            <span class="miv-title" id="mivImageTitle">Captura de Pantalla</span>
          </div>
          <div class="miv-toolbar">
            <button type="button" class="miv-btn" onclick="zoomManualImage(-0.25)" title="Alejar (Zoom -)" aria-label="Alejar">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><line x1="5" y1="12" x2="19" y2="12"/></svg>
            </button>
            <span class="miv-zoom-level" id="mivZoomLevel" title="Nivel de Zoom actual">100%</span>
            <button type="button" class="miv-btn" onclick="zoomManualImage(0.25)" title="Acercar (Zoom +)" aria-label="Acercar">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg>
            </button>
            <button type="button" class="miv-btn miv-btn-reset" onclick="resetManualImageZoom()" title="Restablecer tamaño (1:1 / Ajustar)">
              <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"/><path d="M3 3v5h5"/></svg>
              <span>1:1</span>
            </button>
            <button type="button" class="miv-btn miv-btn-close" onclick="closeManualImageViewer()" title="Cerrar visor (Esc)" aria-label="Cerrar">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg>
            </button>
          </div>
        </div>

        <div class="miv-stage" id="mivStage">
          <div class="miv-drag-hint" id="mivDragHint">
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="5 9 2 12 5 15"/><polyline points="9 5 12 2 15 5"/><polyline points="15 19 12 22 9 19"/><polyline points="19 9 22 12 19 15"/><line x1="2" y1="12" x2="22" y2="12"/><line x1="12" y1="2" x2="12" y2="22"/></svg>
            <span>Arrastra libremente para desplazarte · Usa la rueda o botones para Zoom</span>
          </div>
          <div class="miv-canvas" id="mivCanvas">
            <img id="mivImage" src="" alt="Captura STF en Alta Definición" draggable="false" />
          </div>
        </div>
      </div>
    </div>
  `;

  document.body.insertAdjacentHTML('beforeend', modalHtml);
  attachMivEvents();
}

function attachMivEvents() {
  if (mivListenersAttached) return;
  mivListenersAttached = true;

  const stage = document.getElementById('mivStage');
  const modal = document.getElementById('manualImageViewerModal');
  if (!stage || !modal) return;

  // Arrastre con ratón
  stage.addEventListener('mousedown', (e) => {
    // Evitar arrastre si hace clic en controles o botones
    if (e.target.closest('.miv-topbar') || e.target.closest('.miv-toolbar')) return;
    mivIsDragging = true;
    mivStartX = e.clientX - mivTranslateX;
    mivStartY = e.clientY - mivTranslateY;
    stage.classList.add('dragging');
  });

  window.addEventListener('mousemove', (e) => {
    if (!mivIsDragging) return;
    e.preventDefault();
    mivTranslateX = e.clientX - mivStartX;
    mivTranslateY = e.clientY - mivStartY;
    applyMivTransform();
  });

  window.addEventListener('mouseup', () => {
    if (mivIsDragging) {
      mivIsDragging = false;
      const s = document.getElementById('mivStage');
      if (s) s.classList.remove('dragging');
    }
  });

  // Zoom con rueda del ratón
  stage.addEventListener('wheel', (e) => {
    e.preventDefault();
    const delta = e.deltaY < 0 ? 0.2 : -0.2;
    zoomManualImage(delta);
  }, { passive: false });

  // Doble clic para alternar entre 100% y 200%
  stage.addEventListener('dblclick', (e) => {
    if (e.target.closest('.miv-topbar') || e.target.closest('.miv-toolbar')) return;
    if (mivScale > 1.2) {
      resetManualImageZoom();
    } else {
      mivScale = 2.0;
      applyMivTransform();
    }
  });

  // Atajos de teclado
  window.addEventListener('keydown', (e) => {
    const m = document.getElementById('manualImageViewerModal');
    if (!m || !m.classList.contains('active')) return;

    if (e.key === 'Escape') {
      closeManualImageViewer();
    } else if (e.key === '+' || e.key === '=') {
      zoomManualImage(0.25);
    } else if (e.key === '-' || e.key === '_') {
      zoomManualImage(-0.25);
    } else if (e.key === '0') {
      resetManualImageZoom();
    }
  });

  // Soporte táctil en dispositivos móviles
  let touchStartDist = 0;
  stage.addEventListener('touchstart', (e) => {
    if (e.touches.length === 1) {
      mivIsDragging = true;
      mivStartX = e.touches[0].clientX - mivTranslateX;
      mivStartY = e.touches[0].clientY - mivTranslateY;
    } else if (e.touches.length === 2) {
      mivIsDragging = false;
      touchStartDist = Math.hypot(
        e.touches[0].clientX - e.touches[1].clientX,
        e.touches[0].clientY - e.touches[1].clientY
      );
    }
  }, { passive: true });

  stage.addEventListener('touchmove', (e) => {
    if (e.touches.length === 1 && mivIsDragging) {
      mivTranslateX = e.touches[0].clientX - mivStartX;
      mivTranslateY = e.touches[0].clientY - mivStartY;
      applyMivTransform();
    } else if (e.touches.length === 2 && touchStartDist > 0) {
      const currentDist = Math.hypot(
        e.touches[0].clientX - e.touches[1].clientX,
        e.touches[0].clientY - e.touches[1].clientY
      );
      const diff = (currentDist - touchStartDist) * 0.005;
      mivScale = Math.min(4.5, Math.max(0.5, mivScale + diff));
      applyMivTransform();
      touchStartDist = currentDist;
    }
  }, { passive: true });

  stage.addEventListener('touchend', () => {
    mivIsDragging = false;
    touchStartDist = 0;
  });
}

function applyMivTransform() {
  const canvas = document.getElementById('mivCanvas');
  const zoomLevel = document.getElementById('mivZoomLevel');
  if (canvas) {
    canvas.style.transform = `translate(${mivTranslateX}px, ${mivTranslateY}px) scale(${mivScale})`;
  }
  if (zoomLevel) {
    zoomLevel.textContent = `${Math.round(mivScale * 100)}%`;
  }
}

function openManualImageViewer(src, title) {
  ensureManualImageViewerInDOM();

  mivCurrentSrc = src || '';
  const modal = document.getElementById('manualImageViewerModal');
  const img = document.getElementById('mivImage');
  const titleEl = document.getElementById('mivImageTitle');

  if (img) {
    img.src = mivCurrentSrc;
  }
  if (titleEl) {
    titleEl.textContent = title || 'Captura de Pantalla · STF GROUP';
  }

  // Restablecer zoom y posición inicial
  mivScale = 1.0;
  mivTranslateX = 0;
  mivTranslateY = 0;
  applyMivTransform();

  if (modal) {
    modal.style.display = 'flex';
    // Forzar reflow para animación fluida sin bloqueo
    void modal.offsetWidth;
    modal.classList.add('active');
    document.body.style.overflow = 'hidden';
  }
}

function closeManualImageViewer() {
  mivIsDragging = false;
  const stage = document.getElementById('mivStage');
  if (stage) stage.classList.remove('dragging');

  const modal = document.getElementById('manualImageViewerModal');
  if (modal) {
    modal.classList.remove('active');
    modal.style.display = 'none';
    const img = document.getElementById('mivImage');
    if (img) {
      img.src = ''; // Liberar textura 4K de la memoria GPU
    }
  }
  document.body.style.overflow = '';
}

function zoomManualImage(delta) {
  mivScale = Math.min(4.5, Math.max(0.5, Number((mivScale + delta).toFixed(2))));
  applyMivTransform();
}

function resetManualImageZoom() {
  mivScale = 1.0;
  mivTranslateX = 0;
  mivTranslateY = 0;
  applyMivTransform();
}

// Delegación universal de clics para capturas del manual
document.addEventListener('click', (e) => {
  // Clic en la imagen directa dentro de una tarjeta del manual
  const targetImg = e.target.closest('.msc-img');
  if (targetImg) {
    e.preventDefault();
    e.stopPropagation();
    const card = targetImg.closest('.manual-screenshot-card');
    const badge = card ? card.querySelector('.msc-badge-overlay') : null;
    const title = badge ? badge.textContent.replace(/^[^\w\s]+/, '').trim() : (targetImg.alt || 'Captura STF');
    openManualImageViewer(targetImg.src, title);
    return;
  }

  // Clic en el botón "Ver Imagen Completa"
  const zoomBtn = e.target.closest('.btn-zoom-img');
  if (zoomBtn) {
    e.preventDefault();
    e.stopPropagation();
    const card = zoomBtn.closest('.manual-screenshot-card');
    const img = card ? card.querySelector('.msc-img') : null;
    const badge = card ? card.querySelector('.msc-badge-overlay') : null;
    if (img) {
      const title = badge ? badge.textContent.replace(/^[^\w\s]+/, '').trim() : (img.alt || 'Captura STF');
      openManualImageViewer(img.src, title);
    }
  }
});

// Exportar funciones del visor globalmente
window.openManualImageViewer = openManualImageViewer;
window.closeManualImageViewer = closeManualImageViewer;
window.zoomManualImage = zoomManualImage;
window.resetManualImageZoom = resetManualImageZoom;
