/* The workbench is a static snapshot. Never read project paths from URL parameters. */
(() => {
'use strict';
const $ = id => document.getElementById(id);
const data = JSON.parse($('workspace-data').textContent);
const {map, members, tasks, boards, issues, menu} = data;
const pages = new Map(menu.map(page => [page.pageId, page]));
const paths = {
  'project-map':'M9 3h6v5H9z M3 16h6v5H3z M15 16h6v5h-6z M12 8v4H6v4 M12 12h6v4',
  whiteboard:'M3 4h18v13H3z M2 4h20 M12 17v4 M8 21l4-4 4 4 M7 13l4-4 2.5 2.5L17 8',
  members:'M15 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2 M12 7.5a3.5 3.5 0 1 1-7 0 3.5 3.5 0 1 1 7 0 M16 4a3.5 3.5 0 0 1 0 7 M18 15a4 4 0 0 1 4 4v2',
  tasks:'M3 3h18v18H3z M9 3v18 M15 3v18 M6 7v5 M12 7v8 M18 7v2',
  audit:'M4 20V3h11l4 4v3 M14 3v5h5 M8 8h2 M8 12h2 M4 20h6 M20 15a4 4 0 1 1-8 0 4 4 0 1 1 8 0 M19 18l3 3',
  file:'M5 3h9l5 5v13H5z M14 3v6h5 M9 13h6 M9 17h4',
  project:'M3 19V5h7l2.5 3H21v11z',
  menu:'M3 5h18 M3 12h18 M3 19h18',
  sidebar:'M3 4h18v16H3z M9 4v16',
  full:'M8 4H4v4 M16 4h4v4 M20 16v4h-4 M4 16v4h4',
  exit:'M4 8h4V4 M20 8h-4V4 M4 16h4v4 M20 16h-4v4',
  close:'M5 5l14 14 M5 19 19 5',
  help:'M22 12a10 10 0 1 1-20 0 10 10 0 1 1 20 0 M9 9a3 3 0 1 1 4.7 2.5q-1.7 1-1.7 2.5 M12 17v.1',
  search:'M17 10a7 7 0 1 1-14 0 7 7 0 1 1 14 0 M15 15l6 6',
  next:'m9 6 6 6-6 6',
  arrow:'M4 12h16 M14 6l6 6-6 6',
  download:'M12 3v12 M7 10l5 5 5-5 M4 16v4h16v-4',
  error:'M12 3 2 21h20z M12 9v5 M12 17v.1',
  check:'m4 12 5 5L20 6',
  empty:'M3 5h18v14H3z M7 10h10 M7 14h5',
  restore:'M4 11a8 8 0 1 1 2 7 M4 5v6h6'
};
function el(tag, cls, ...children) {
  const node = document.createElement(tag);
  if (cls) node.className = cls;
  node.append(...children.filter(item => item !== null && item !== undefined));
  return node;
}
const div = (cls, ...nodes) => el('div', cls, ...nodes);
const label = (text, cls) => el('span', cls, text);
const code = text => el('code', '', text);
function icon(name, size = 18) {
  const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
  const path = document.createElementNS(svg.namespaceURI, 'path');
  path.setAttribute('d', Object.hasOwn(paths, name) ? paths[name] : paths.file);
  svg.append(path);
  const attrs = {viewBox:'0 0 24 24', width:size, height:size, stroke:'currentColor', fill:'none',
    'stroke-width':1.65, 'stroke-linecap':'round', 'stroke-linejoin':'round', 'aria-hidden':true};
  for (const [key, v] of Object.entries(attrs)) svg.setAttribute(key, v);
  return svg;
}
function button(cls, click, ...nodes) {
  const b = el('button', cls, ...nodes);
  b.type = 'button';
  b.onclick = click;
  return b;
}
function tool(b, name, title) {
  b.replaceChildren(icon(name, 19));
  b.title = title;
  b.setAttribute('aria-label', title);
  return b;
}
function select(title, options, value) {
  const s = el('select');
  s.setAttribute('aria-label', title);
  for (const [key, text] of options) s.add(new Option(text, key));
  if (value !== undefined && options.some(([key]) => key === value)) s.value = value;
  return s;
}
function status(text, tone = '') {
  return label(text, 'status ' + tone);
}
function section(title, ...nodes) {
  return el('section', 'details', el('h3', '', title), ...nodes);
}
function empty(title, hint, glyph = 'empty') {
  return div('empty', icon(glyph, 32), el('strong', '', title), hint && label(hint));
}
function matches(term, ...tokens) {
  return tokens.join(' ').toLowerCase().includes(term.trim().toLowerCase());
}
function download(name, value) {
  const url = URL.createObjectURL(new Blob([JSON.stringify(value, null, 2)], {type:'application/json'}));
  const a = el('a');
  a.href = url;
  a.download = name + '.json';
  a.click();
  setTimeout(() => URL.revokeObjectURL(url), 2000);
}

// Only these named parameters may cross from an isolated page to the workspace.
const parameters = ['taskId','planRevision','roleId','moduleId','featureId','flowId','path','nodeId'];
function route(id, options = {}) {
  const query = new URLSearchParams({pageId:id});
  for (const name of parameters) {
    const v = options?.[name];
    if ((typeof v === 'string' && v) || typeof v === 'number') query.set(name, v);
  }
  return '#' + query;
}
function openPage(id, options) {
  if (!pages.has(id)) return false;
  const hash = route(id, options);
  if (location.hash === hash) renderRoute();
  else location.hash = hash;
  return true;
}
function link(title, id, options, cls = 'link') {
  const a = el('a', cls, title);
  a.href = route(id, options);
  a.onclick = e => {
    if (!e.ctrlKey && !e.altKey && !e.shiftKey && !e.metaKey) {
      e.preventDefault();
      openPage(id, options);
    }
  };
  return a;
}
const small = matchMedia('(max-width: 820px)');
const shell = $('workspace'), sidebar = $('sidebar'), toggle = $('toggle'), main = $('main');
const dialog = $('dialog');
function showNav(show) {
  toggle.setAttribute('aria-expanded', show);
  tool(toggle, small.matches ? 'menu' : 'sidebar', show ? '收起菜单' : '展开菜单');
  sidebar.inert = !show;
  shell.classList.toggle('show-nav', show);
  $('scrim').hidden = !small.matches || !show;
  $('panel').inert = !$('scrim').hidden;
  if (!$('scrim').hidden) $('close-nav').focus();
}
function closeNav() { showNav(false); toggle.focus(); }
function initNav() {
  const groups = new Map();
  for (const page of menu) {
    if (!groups.has(page.group)) {
      const group = el('section', 'group', el('h2', '', page.group));
      groups.set(page.group, group);
      $('menu').append(group);
    }
    const item = link('', page.pageId, {}, 'nav-item');
    item.dataset.page = page.pageId;
    item.append(icon(page.builtin ? page.pageId : 'file', 19), label(page.title, 'item-name'));
    const count = page.pageId === 'audit' ? issues.length :
      page.pageId === 'tasks' ? tasks.filter(t => !t.taskComplete).length : 0;
    if (count) item.append(label(count, 'count'));
    groups.get(page.group).append(item);
  }
  $('project').append(icon('project', 17),label(data.project));
  $('project').title = data.project;
  tool($('close-nav'), 'close', '关闭菜单').onclick = closeNav;
  $('scrim').onclick = closeNav;
  toggle.onclick = () => showNav(!shell.classList.contains('show-nav'));
  small.onchange = () => showNav(!small.matches);
  showNav(!small.matches);
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && !$('scrim').hidden) closeNav();
    if (e.key === '/' && !dialog.open && $('scrim').hidden &&
        !e.target.matches('input,select,textarea,[contenteditable]') && $('search')) {
      e.preventDefault();
      $('search').focus();
    }
  });
  const full = $('fullscreen');
  full.hidden = !document.fullscreenEnabled;
  full.onclick = async () => {
    try {
      if (document.fullscreenElement) await document.exitFullscreen();
      else await document.documentElement.requestFullscreen();
    } catch { full.hidden = true; }
  };
  document.onfullscreenchange = () => tool(full, document.fullscreenElement ? 'exit' : 'full',
    document.fullscreenElement ? '退出全屏' : '进入全屏');
  document.onfullscreenchange();
  tool($('help'), 'help', '工作台说明').onclick = () => showDetails('工作台说明', '本地快照',
    section('更新项目', el('p', '', '工作台展示上次构建时的项目数据。修改角色或任务后，在技能目录执行以下命令并刷新页面。'),
      el('pre', '', 'python scripts/task_ops.py --root <项目目录> build-workspace')),
    section('维护页面', el('p', '', '组长通过 create-page、update-page、update-page-data 和 update-menu 维护自定义页面。')),
    section('使用提示', el('p', '', '按 / 聚焦当前页面的搜索框，按 Esc 关闭详情。可复制浏览器地址返回当前页面。任务白板的现场批注请导出保存。')));
}
function showDetails(title, subtitle, ...parts) {
  const heading = el('h2', '', title);
  heading.id = 'dialog-title';
  const close = tool(button('tool', () => dialog.close()), 'close', '关闭详情');
  dialog.replaceChildren(div('dialog-bar', div('grow', heading, code(subtitle)), close), ...parts);
  if (!dialog.open) dialog.showModal();
  dialog.scrollTop = 0;
}
dialog.onclick = e => {
  if (e.target !== dialog) return;
  const b = dialog.getBoundingClientRect();
  if (e.clientX < b.left || e.clientX > b.right || e.clientY < b.top || e.clientY > b.bottom) dialog.close();
};
let current, customFrame, diagramLayout;
const boardFrames = new Map();
function renderRoute() {
  const query = new URLSearchParams(location.hash.slice(1));
  const id = query.get('pageId') || data.defaultPage;
  current = pages.get(id) || pages.get('project-map');
  if (dialog.open) dialog.close();
  if (small.matches) showNav(false);
  for (const a of $('menu').querySelectorAll('a')) {
    if (a.dataset.page === current.pageId) a.setAttribute('aria-current','page');
    else a.removeAttribute('aria-current');
  }
  document.title = current.title + ' · ' + data.project + ' · ANS';
  main.setAttribute('aria-label', current.title);
  $('group').textContent = current.group;
  $('actions').replaceChildren();
  const signal = current.pageId === 'whiteboard' ? ['invalid-whiteboard','unreadable-boards'] :
    ['members','tasks'].includes(current.pageId) ? ['invalid-task','unreadable-tasks','legacy-task','agent-conflict'] : [];
  const skipped = issues.find(i => signal.includes(i.code));
  if (skipped) {
    const jump = link('部分记录需核对','audit',{path:skipped.path},'warning');
    jump.title = skipped.message;
    jump.prepend(icon('error',16));
    $('actions').append(jump);
  }
  customFrame = null;
  diagramLayout?.disconnect();
  diagramLayout = null;
  // Keep opened boards mounted so a sidebar visit never erases unsaved annotations.
  for (const child of [...main.children]) {
    if (child.hasAttribute('data-board')) child.hidden = true;
    else child.remove();
  }
  main.scrollTop = 0;
  const args = Object.fromEntries(query);
  const renderers = {'project-map':renderMap, whiteboard:renderBoard, members:renderMembers, tasks:renderTasks, audit:renderAudit};
  if (current.builtin) renderers[current.pageId](args);
  else renderCustom(current.pageId);
}

// Only the original, trusted templates enter these frames. Adapt them after their
// own scripts initialize, keeping exports and the signed briefing bytes intact.
const embeddedStyle = `
:root{--blue:#1550d2;--line:#d6dfea}
header .brand{display:none}
.wrap{width:min(calc(100% - 2 * clamp(18px,3vw,48px)),1550px)}
header .top,header .bar{display:flex;align-items:center;justify-content:space-between;flex-direction:row;gap:12px;padding:0;min-height:54px;height:auto}
header .bar{min-height:66px;flex-wrap:wrap;padding-block:8px}
header .bar .actions{margin-left:auto}
header nav{margin:0;height:54px;gap:clamp(14px,2.1vw,34px)}
header nav button{font-size:14px}
header #export{border-radius:4px}
h1{letter-spacing:-.4px}
.search input{border-radius:4px}
.board{background-color:#fcfdff}
.team{border-color:#8593aa}
.person{border-color:#a1aec0}
.module strong{padding-block:6px}
@media (min-width:981px){
 .title{padding:23px 0}
 .board{padding-block:27px}
 .teams{margin-top:48px}
 .module>*{min-height:40px}
 .lead strong,.lead span{padding-block:9px}
}
@media (min-width:981px) and (max-height:745px){
 .board{padding-block:18px}
 .teams{margin-top:32px}
 .title{padding:16px 0}
 .module>*{min-height:36px}
}
@media (max-width:720px){
 .wrap{width:calc(100% - 32px)}
 header nav button svg,#export svg{display:none}
 header nav{gap:15px}
 header .top{gap:6px}
 .summary{gap:8px}
}
@media (max-width:490px){
 header .top{flex-wrap:wrap;position:relative}
 header nav{gap:9px;height:45px}
 header nav button{font-size:13px}
 header .top #export{font-size:0;gap:0;padding:6px;flex-shrink:0}
 header .top #export svg{display:block}
 .bar .actions{width:100%;justify-content:space-between}
}
@media (max-width:355px){
 header nav{gap:7px}
 header nav button{font-size:12px}
 header nav .badge{display:none}
 .metric{font-size:12px}
}`;
function trustedFrame(html, title, ready) {
  const frame = el('iframe', 'embed');
  frame.title = title;
  frame.allow = 'fullscreen';
  frame.onload = () => {
    const doc = frame.contentDocument;
    if (!doc || !doc.querySelector('header')) return;
    const style = doc.createElement('style');
    style.textContent = embeddedStyle;
    doc.head.append(style);
    ready(doc);
  };
  frame.srcdoc = html;
  return frame;
}
// Runs in the map's own window to preserve its live file and feature references.
function locateMap() {
  window.locate = ({roleId, moduleId, featureId, flowId, path}) => {
    if (path && byPath.has(path.toLowerCase())) {
      go('files');
      inspectFile(byPath.get(path.toLowerCase()));
      return;
    }
    for (const r of members) {
      if (roleId && roleId !== r.roleId) continue;
      if (roleId && !moduleId && !featureId && !flowId) return inspect(r);
      for (const m of r.modules) {
        if (moduleId && moduleId !== m.moduleId) continue;
        if (featureId || flowId) {
          const f = m.features.find(item => (!featureId || item.featureId === featureId) &&
            (!flowId || item.flowId === flowId));
          if (f) return inspect(r,m,f);
          if (featureId || m.flowId !== flowId) continue;
        }
        if (moduleId || flowId) return inspect(r,m);
      }
    }
    query.value = path || flowId || featureId || moduleId || roleId || '';
    render();
  };
}
function renderMap(args) {
  const frame = trustedFrame(data.mapHtml, current.title, doc => {
    const tab = doc.querySelector('[data-tab="map"]');
    if (tab) tab.lastChild.textContent = '角色结构';
    const tabAudit = doc.querySelector('[data-tab="issues"]');
    if (tabAudit) tabAudit.onclick = () => openPage('audit');
    doc.getElementById('export').setAttribute('aria-label','导出项目地图 JSON');
    const script = doc.createElement('script');
    script.textContent = '(' + locateMap.toString() + ')()';
    doc.body.append(script);
    frame.contentWindow.locate(args);
  });
  main.append(frame);
}
function boardByTask(taskId, rev) {
  return boards.filter(b => b.taskId === taskId && (!rev || String(b.planRevision) === String(rev)))
    .sort((a,b) => b.planRevision - a.planRevision)[0];
}
function renderBoard({taskId,planRevision}) {
  const board = taskId ? boardByTask(taskId, planRevision) : boards.find(b => !b.taskId) || boards[0];
  if (!board) {
    main.append(empty('未找到这一版白板', '请核对任务编号和方案版本，或更新工作台。', 'whiteboard'),
      div('center', link('查看项目白板', 'whiteboard')));
    return;
  }
  if (boards.length > 1) {
    const choices = boards.map((b,i) => [String(i), b.taskId ? b.taskId + ' · r' + b.planRevision + '  ' + b.title : '项目白板']);
    const picker = select('选择白板版本', choices, String(boards.indexOf(board)));
    picker.onchange = () => openPage('whiteboard', boards[picker.value]);
    $('actions').append(picker);
  }
  if (!boardFrames.has(board)) {
    const frame = trustedFrame(board.html, current.title, doc => {
      const bar = doc.querySelector('.bar');
      const caption = doc.createElement('strong');
      caption.textContent = '需求白板';
      caption.style.fontSize = '17px';
      bar.prepend(caption);
      const flowId = JSON.parse(doc.getElementById('board-data').textContent).board.flowId;
      if (flowId) {
        const jump = doc.createElement('button');
        jump.textContent = '查看对应流程 ↗';
        jump.onclick = () => openPage('project-map', {flowId});
        bar.insertBefore(jump, bar.querySelector('.actions'));
      }
    });
    frame.dataset.board = '';
    boardFrames.set(board,frame);
    main.append(frame);
  }
  boardFrames.get(board).hidden = false;
}
function metric(amount, title) {
  return div('metric', el('strong','',amount), title);
}
function sheet(metrics, placeholder) {
  const page = div('sheet');
  const search = el('input');
  search.id = 'search';
  search.type = 'search';
  search.placeholder = placeholder;
  search.setAttribute('aria-label', placeholder);
  const head = div('heading', div('heading-left', el('h1','',current.title), div('metrics', ...metrics)));
  if (placeholder) head.append(el('label','search',icon('search',17),search,el('kbd','','/')));
  const toolbar = div('toolbar'), view = div('view');
  page.append(head, toolbar, view);
  main.append(page);
  return {search, toolbar, view};
}
function fields(rows) {
  const list = el('dl', 'fields');
  for (const [key, value] of rows) {
    if (value !== undefined && value !== null && value !== '') list.append(el('dt','',key),el('dd','',value));
  }
  return list;
}
const memberById = id => members.find(m => m.roleId === id);
const taskById = id => tasks.find(t => t.taskId === id);
const stateNames = {
  pending:'待开始', queued:'排队中', running:'执行中', blocked:'受阻', failed:'检查失败',
  'awaiting-verification':'待验收', verified:'已通过', stale:'需复验'
};
const tones = {running:'blue',verified:'green',blocked:'amber',failed:'red',stale:'amber','awaiting-verification':'blue'};
function nodeState(n) {
  return n.status === 'verified' && n.currentAcceptanceValid === false ? 'stale' : n.status;
}
function memberState(m) {
  if (m.agentAction === 'unknown') return ['unknown','待核对','amber'];
  if (m.active) return ['busy','占用中','blue'];
  if (m.agentAction === 'restore') return ['restore','待恢复','amber'];
  if (issues.some(i => ['invalid-task','unreadable-tasks'].includes(i.code))) return ['unknown','待核对','amber'];
  if (m.workerId) return ['idle','空闲','green'];
  return ['new','未绑定',''];
}
function assignmentLink(a) {
  return link(a.taskId + ' / ' + a.nodeId, 'tasks', a);
}
function memberDetails(m) {
  const state = memberState(m);
  const currentTask = m.active && assignmentLink(m.active);
  const modules = m.modules.map(module => {
    const destination = {roleId:m.roleId,moduleId:module.moduleId};
    const card = div('module-detail', link(module.moduleName, 'project-map', destination),
      code(module.moduleId), module.description ? el('p','',module.description) : null);
    const features = div('chips');
    for (const f of module.features) {
      features.append(link(f.featureName, 'project-map', {...destination,featureId:f.featureId},'chip'));
    }
    card.append(features);
    return card;
  });
  showDetails(m.roleName, m.roleId,
    section('智能体与任务', fields([['组别',m.group],['状态',status(state[1],state[2])],
      ['实例编号',m.workerId ? code(m.workerId) : '—'],['当前任务',currentTask],
      ['执行阶段',m.active && (stateNames[m.active.status] || m.active.status)]])),
    section('等待队列 · ' + m.queue.length, ...(m.queue.length
      ? m.queue.map(q => div('queue-item',code(String(q.position).padStart(2,'0')),assignmentLink(q)))
      : [label('暂无排队节点','muted')])),
    section('负责模块 · ' + modules.length, ...modules, link('在项目地图中查看 →', 'project-map', m)));
}
function renderMembers(args) {
  const counts = members.map(memberState);
  const {search,toolbar,view} = sheet([
    metric(members.length,'名组员'), metric(counts.filter(c=>c[0]==='busy').length,'人占用中'),
    metric(members.reduce((n,m)=>n + m.queue.length,0),'个节点排队')
  ], '搜索组员、模块或智能体编号');
  const filter = select('智能体状态', [['','全部状态'],...new Map(counts.map(([key,text]) => [key,text]))]);
  const result = el('strong');
  toolbar.append(result, filter);
  function draw() {
    const filtered = members.filter(m => (!filter.value || filter.value === memberState(m)[0]) &&
      matches(search.value,m.roleName,m.roleId,m.workerId,m.group,...m.modules.flatMap(x=>[x.moduleName,x.moduleId])));
    result.textContent = '成员目录 · ' + filtered.length;
    view.replaceChildren();
    if (!filtered.length) {
      view.append(empty(members.length ? '未找到组员' : '还没有组员', members.length ? '请尝试其他关键词或状态。' : '登记组员后，重新构建即可查看分工。','members'));
      return;
    }
    const table = div('directory');
    const grid = 'member-grid';
    table.append(div(grid + ' columns', ...['组员','负责模块','智能体','当前任务','排队',''].map(v => label(v))));
    filtered.forEach((m,i) => {
      const [,text,tone] = memberState(m);
      const id = div('identity',code(String(i+1).padStart(2,'0')),div('grow',el('strong','',m.roleName),code(m.roleId)));
      const coverage = div('chips', ...m.modules.map(mod => label(mod.moduleName, 'tag')));
      if (!m.modules.length) coverage.append(label('无模块记录', 'muted'));
      const worker = div('agent',status(text,tone), m.workerId && code(m.workerId));
      const active = m.active ? div('assignment',code(m.active.taskId),label(m.active.nodeId,'muted')) : label('—','muted');
      const count = label(m.queue.length,'queue-count');
      const row = button(grid + ' record', () => memberDetails(m), id, coverage, worker, active, count, icon('next',16));
      row.setAttribute('aria-label', '查看' + m.roleName + '详情');
      table.append(row);
    });
    view.append(table);
  }
  filter.onchange = search.oninput = draw;
  draw();
  const selected = memberById(args.roleId);
  if (selected) memberDetails(selected);
}

function taskDetails(t, selected) {
  const board = boardByTask(t.taskId,t.planRevision);
  const nodes = [...t.nodes].sort((a,b) => Number(b.nodeId===selected) - Number(a.nodeId===selected));
  const rows = nodes.map(n => {
    const key = nodeState(n);
    const role = memberById(n.roleId);
    const owner = n.roleName || role?.roleName || n.roleId;
    const queue = role?.queue.find(q => q.taskId === t.taskId && q.nodeId === n.nodeId);
    const details = div('node', div('row',el('strong','',n.nodeId),status(stateNames[key] || key,tones[key])),
      fields([
        ['负责组员',role ? link(owner,'members',n) : owner],
        ['模块与功能',n.moduleId && link([n.moduleName || n.moduleId,n.featureName || n.featureId].filter(Boolean).join(' / '),'project-map',n)],
        ['排队位置',queue && '第 ' + queue.position + ' 位'],
        [n.active ? '执行批次' : '上次批次',n.attemptId],
        [n.active ? '执行实例' : '上次实例',n.workerId],['前置节点',n.dependsOn?.join('、')]
      ]));
    if (n.writeSet?.length) details.append(el('details','write-list',el('summary','', '文件写集 · ' + n.writeSet.length),
      ...n.writeSet.map(path => link(path,'project-map',{path}))));
    return details;
  });
  const title = t.taskComplete ? '已完成' : t.recordedTaskComplete ? '需复验' : '未完成';
  showDetails('任务 ' + t.taskId, 'r' + t.planRevision + ' · ' + title,
    fields([['需求版本',t.requirement],['设计版本',t.design],
      ['讲解白板',board ? link('查看本版白板 →','whiteboard',board) : '此版本暂无白板'],
      ['讲解记录',t.whiteboardCurrent ? status('当前版本有效','green') : status('缺少有效记录','amber')]]),
    section('任务节点 · ' + t.nodes.length,...rows));
}
function renderTasks(args) {
  const all = tasks.flatMap(t => t.nodes.map(n => ({t,n})));
  const {search,toolbar,view} = sheet([
    metric(tasks.length, '项任务'), metric(all.length,'个节点'), metric(tasks.filter(t=>t.taskComplete).length,'项完成')
  ], tasks.length ? '搜索任务、节点、组员或文件' : '');
  if (!tasks.length) {
    toolbar.remove();
    const broken = issues.filter(i => ['invalid-task','unreadable-tasks','legacy-task'].includes(i.code));
    view.append(empty(broken.length ? '暂无可用任务' : '暂无任务',
      broken.length ? '有任务记录无法读取，请查看审计报告。' : '创建任务后，重新构建工作台即可按阶段查看节点。','tasks'),
      div('center',broken.length ? link('查看审计报告 →','audit') : link('查看团队分工 →','members')));
    return;
  }
  const phase = select('筛选阶段', [['','全部阶段'],...Object.entries(stateNames)]);
  const roles = select('筛选组员', [['','全部组员'],...new Map(all.map(({n})=>[n.roleId,n.roleName || n.roleId]))], args.roleId);
  const filter = select('筛选任务', [['','全部任务'],...tasks.map(t=>[t.taskId,t.taskId])],args.taskId);
  const result = el('strong');
  toolbar.append(result,div('controls',filter,roles,phase));
  const lanes = [
    ['待开始',['pending','queued'],''],
    ['执行中',['running','blocked','failed'],'blue'],
    ['待验收',['awaiting-verification','stale'],'amber'],
    ['已通过',['verified'],'green']
  ];
  function draw() {
    const shown = all.filter(({n,t}) => (!filter.value || filter.value === t.taskId) &&
      (!roles.value || roles.value === n.roleId) && (!phase.value || phase.value === nodeState(n)) &&
      matches(search.value, t.taskId,n.nodeId,n.roleId,n.roleName,n.moduleId,n.moduleName,n.featureId,n.featureName,...(n.writeSet || [])));
    result.textContent = '任务节点 · ' + shown.length;
    view.replaceChildren();
    if (!shown.length) {
      view.append(empty('没有匹配节点','请调整关键词或筛选条件。'));
      return;
    }
    const board = div('kanban');
    for (const [title,states,tone] of lanes) {
      const rows = shown.filter(({n}) => states.includes(nodeState(n)) || (title === '待开始' && !Object.hasOwn(stateNames,nodeState(n))));
      const column = el('section','lane', el('h2','',label('', 'dot ' + tone),title,code(rows.length)));
      if (!rows.length) column.append(div('no-items','暂无节点'));
      for (const {t,n} of rows) {
        const key = nodeState(n);
        const sub = [n.moduleName || n.moduleId,n.featureName || n.featureId].filter(Boolean).join(' / ');
        const card = button('ticket', () => taskDetails(t,n.nodeId),
          div('row',code(t.taskId),code('r'+t.planRevision)),el('strong','',n.nodeId),
          sub ? label(sub,'muted') : null,div('row',label(n.roleName || n.roleId),status(stateNames[key] || key,tones[key])));
        column.append(card);
      }
      board.append(column);
    }
    view.append(board);
  }
  filter.onchange = roles.onchange = phase.onchange = search.oninput = draw;
  draw();
  const task = taskById(args.taskId);
  if (task) taskDetails(task,args.nodeId);
}
function renderAudit(args) {
  const errors = issues.filter(i => i.severity === 'error').length;
  const {search,toolbar,view} = sheet([
    metric(errors,'个错误'), metric(issues.length-errors,'条提醒'),metric(map.summary.unowned,'个文件待归属')
  ],'搜索路径、组员、问题或流程编号');
  const types = {
    'unowned-file':'文件待归属', 'missing-file':'文件缺失', 'duplicate-owner':'多处认领',
    'duplicate-flow':'流程标识重复', 'invalid-write-set':'无效写集', 'outside-boundary':'超出边界',
    'missing-core-files':'缺少核心文件表', 'invalid-manifest':'组员清单异常', 'invalid-task':'任务记录异常',
    'unreadable-tasks':'调度目录不可读', 'agent-conflict':'智能体冲突', 'legacy-task':'旧版任务',
    'invalid-whiteboard':'无效白板', 'unreadable-boards':'白板目录不可读', 'empty-roster':'尚无组员'
  };
  const group = select('问题类型', [['','全部类型'],...new Map(issues.map(i => [i.code,types[i.code] || i.code]))]);
  const levels = select('严重程度', [['','全部级别'],['error','错误'],['warning','提醒']]);
  const exportButton = button('secondary',()=>download('audit',{project:data.project,summary:map.summary,issues}),
                              icon('download',15),'导出 JSON');
  const result = el('strong');
  toolbar.append(result,div('controls',levels,group,exportButton));
  const paths = new Set(map.files.map(f=>f.path));
  search.value = args.path || args.flowId || args.roleId || '';
  function draw() {
    const rows = issues.filter(i => (!levels.value || levels.value===i.severity) &&
      (!group.value || group.value===i.code) && matches(search.value,i.code,i.message,i.path,
      i.roleId,i.moduleId,i.featureId,i.flowId,i.taskId,memberById(i.roleId)?.roleName));
    result.textContent = '问题清单 · ' + rows.length;
    view.replaceChildren();
    if (!rows.length) {
      view.append(issues.length ? empty('没有匹配问题','请调整筛选条件或关键词。')
        : empty('未发现问题','本次快照的检查已通过。','check'));
      return;
    }
    const table = div('audit-list',div('audit-grid columns',...['级别','检查项','文件或责任范围','定位'].map(t => label(t))));
    function appendPage(start) {
      const end = Math.min(start+100,rows.length);
      for (let j=start;j<end;j++) {
        const i = rows[j];
        const ref = i.features?.[0] || i.owners?.[0] || i;
        const destination = i.path && paths.has(i.path) ? {path:i.path} : ref;
        const task = taskById(i.taskId);
        const target = task ? link('查看任务 →','tasks',task) :
          (destination.path && paths.has(destination.path) || memberById(ref.roleId) || ref.flowId)
            ? link('查看地图 →','project-map',destination) : label('—','muted');
        const scope = [i.path,i.taskId,i.roleId,i.moduleId,i.featureId,i.flowId].filter(Boolean);
        const severity = i.severity==='error' ? status('错误','red') : status('提醒','amber');
        table.append(div('audit-grid audit-item',severity,div('grow',label(i.message),code(i.code)),
          code(scope.join(' · ') || '项目'),target));
      }
      if (end<rows.length) {
        const more = button('load-more',()=>{more.remove();appendPage(end)},'继续显示 · 还有 '+(rows.length-end)+' 条');
        table.append(more);
      }
    }
    appendPage(0);
    view.append(table);
  }
  levels.onchange = group.onchange = search.oninput = draw;
  draw();
}

// A self-contained API factory is also installed inside sandboxed documents.
// No callback, DOM reference, credential or other page's HTML crosses the boundary.
function createAPI(project, directory, getData, navigate) {
  const clone = value => JSON.parse(JSON.stringify(value));
  return Object.freeze({
    getProject: () => project,
    getData: () => clone(getData()),
    getMembers: () => clone(directory.members),
    getModules: roleId => clone(directory.modules.filter(m => !roleId || m.roleId === roleId)),
    getFeatures: (roleId,moduleId) => clone(directory.features.filter(f =>
      (!roleId || f.roleId === roleId) && (!moduleId || f.moduleId === moduleId))),
    openPage: navigate
  });
}
const directory = {
  members: members.map(({roleId,roleName,group}) => ({roleId,roleName,group})),
  modules: members.flatMap(({roleId,modules}) => modules.map(({moduleId,moduleName,flowId,description}) =>
    ({roleId,moduleId,moduleName,flowId,description}))),
  features: members.flatMap(({roleId,modules}) => modules.flatMap(({moduleId,features}) =>
    features.map(({featureId,featureName,flowId,description}) => ({roleId,moduleId,featureId,featureName,flowId,description}))))
};
function currentData() {
  if (!current.builtin) return data.pages[current.pageId].data;
  return {
    'project-map':map, members:{members}, tasks:{tasks}, audit:{issues},
    whiteboard:{boards:boards.map(({taskId,planRevision,title}) => ({taskId,planRevision,title}))}
  }[current.pageId];
}
function mountCustom(page) {
  const frame = el('iframe', 'embed');
  customFrame = frame;
  frame.title = page.title;
  frame.setAttribute('sandbox','allow-scripts');
  frame.referrerPolicy = 'no-referrer';
  // Serialize as JSON rather than JavaScript literals, even for __proto__ keys.
  const payload = JSON.stringify(JSON.stringify([data.project,directory,page.data,[...pages.keys()]]))
    .replace(/</g,'\\u003c').replace(/\u2028/g,'\\u2028').replace(/\u2029/g,'\\u2029');
  const bridge = `(() => {
    const [project,directory,own,ids] = JSON.parse(` + payload + `);
    window.ANS = (` + createAPI.toString() + `)(project,directory,() => own,(pageId,options) => {
      if (!ids.includes(pageId)) return false;
      parent.postMessage({type:'ANS.openPage',pageId,options},'*');
      return true;
    });
  })();`;
  const policy = "default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; img-src data:; base-uri 'none'; form-action 'none'";
  frame.srcdoc = '<!doctype html><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="' +
    policy + '"><script>' + bridge + '<\/script>' + page.html;
  main.append(frame);
}
window.addEventListener('message', event => {
  if (!customFrame || event.source !== customFrame.contentWindow || event.origin !== 'null' ||
      event.data?.type !== 'ANS.openPage') return;
  openPage(event.data.pageId,event.data.options);
});
function renderArchitecture(view, model) {
  const nodes = Array.isArray(model.nodes) ? model.nodes : [];
  const edges = Array.isArray(model.edges) ? model.edges : [];
  const names = new Map(), boxes = new Map();
  const diagram = div('architecture');
  nodes.forEach((n,i) => {
    if (n == null) return;
    const id = String(n.id ?? (typeof n === 'object' ? i : n));
    const title = String(n.title ?? n.label ?? n.name ?? id);
    names.set(id,title);
    const block = div('component',code(String(i+1).padStart(2,'0')),el('strong','',title),
      n.description && el('p','',String(n.description)));
    diagram.append(block);
    boxes.set(id, block);
  });
  if (diagram.children.length) view.append(diagram);
  if (edges.length) {
    const flows = section('连接关系');
    const links = [];
    for (const edge of edges) {
      const from = String(edge?.from ?? edge?.source ?? edge?.[0] ?? '');
      const to = String(edge?.to ?? edge?.target ?? edge?.[1] ?? '');
      flows.append(div('edge',label(names.get(from) || from),icon('arrow'),label(names.get(to) || to),
        label(edge?.label ?? edge?.[2] ?? '', 'muted')));
      if (from !== to && boxes.has(from) && boxes.has(to)) {
        const connector = div('connector',icon('arrow',22));
        links.push({a:boxes.get(from),b:boxes.get(to),connector});
        diagram.append(connector);
      }
    }
    view.append(flows);
    // Only draw arrows over a shared gutter. Keep every relation in the text list.
    if (links.length) {
      diagramLayout = new ResizeObserver(() => {
        const gap = parseFloat(getComputedStyle(diagram).gap);
        for (const {a,b,connector} of links) {
          const dx = b.offsetLeft - a.offsetLeft, dy = b.offsetTop - a.offsetTop;
          const left = dx > 0 ? a : b, upper = dy > 0 ? a : b;
          const horizontal = !dy && Math.abs(Math.abs(dx) - left.offsetWidth - gap) < 2;
          const vertical = !dx && Math.abs(Math.abs(dy) - upper.offsetHeight - gap) < 2;
          connector.hidden = !(horizontal || vertical);
          if (connector.hidden) continue;
          connector.style.left = (horizontal ? left.offsetLeft + left.offsetWidth + gap/2 : a.offsetLeft + a.offsetWidth/2) + 'px';
          connector.style.top = (vertical ? upper.offsetTop + upper.offsetHeight + gap/2 : a.offsetTop + a.offsetHeight/2) + 'px';
          const angle = horizontal ? (dx > 0 ? 0 : 180) : (dy > 0 ? 90 : -90);
          connector.style.transform = 'translate(-50%,-50%) rotate(' + angle + 'deg)';
        }
      });
      diagramLayout.observe(diagram);
    }
  }
  if (!view.children.length) view.append(empty('尚未添加节点','更新页面数据中的 nodes 和 edges 即可显示架构。','project-map'));
}
function renderData(value) {
  const row = item => item && typeof item === 'object' && !Array.isArray(item);
  const keys = Array.isArray(value) && row(value[0]) ? Object.keys(value[0]) : [];
  const tabular = keys.length && value.every(item => row(item) && Object.keys(item).length === keys.length &&
    keys.every(key => Object.hasOwn(item,key) && (item[key] === null || typeof item[key] !== 'object')));
  if (!tabular) return el('pre','json',JSON.stringify(value,null,2));
  const table = el('table','data-table');
  table.setAttribute('aria-label',current.title);
  const head = table.createTHead().insertRow();
  for (const key of keys) head.append(el('th','',key));
  const body = table.createTBody();
  for (const item of value) {
    const line = body.insertRow();
    for (const key of keys) line.insertCell().textContent = item[key] ?? '—';
  }
  return div('overflow',table);
}
function renderCustom(id) {
  const page = data.pages[id];
  if (page.template === 'html') return mountCustom(page);
  const {toolbar,view} = sheet([]);
  toolbar.remove();
  if (page.template === 'architecture') renderArchitecture(view,page.data);
  else view.append(renderData(page.data));
}
window.ANS = createAPI(data.project,directory,currentData,openPage);
initNav();
window.addEventListener('hashchange',renderRoute);
renderRoute();
})();
