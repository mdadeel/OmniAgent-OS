const $ = (id) => document.getElementById(id);
const views = ['walkthrough', 'results', 'changes'];
const statuses = [
  ['FRESH', 'fresh', 'Fresh'],
  ['STALE', 'stale', 'Stale'],
  ['UNKNOWN', 'unknown', 'Unknown'],
  ['NO_DATE', 'missing_date', 'No date'],
  ['ALREADY_STALE', 'already_stale', 'Already tagged'],
];
const statusLabel = Object.fromEntries(statuses.map(([id, , label]) => [id, label]));

function node(tag, text, cls) {
  const item = document.createElement(tag);
  if (text !== undefined) item.textContent = text;
  if (cls) item.className = cls;
  return item;
}

function icon(name) {
  const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
  const use = document.createElementNS(svg.namespaceURI, 'use');
  svg.setAttribute('class', 'icon');
  svg.setAttribute('aria-hidden', 'true');
  use.setAttribute('href', `#i-${name}`);
  svg.append(use);
  return svg;
}

function prose(target, text) {
  target.replaceChildren(
    ...text
      .split(/`([^`]+)`/g)
      .map((part, i) => (i % 2 ? node('code', part) : document.createTextNode(part))),
  );
}

function prettyDate(date) {
  return new Intl.DateTimeFormat('en', { dateStyle: 'medium', timeZone: 'UTC' }).format(new Date(date));
}

function setView(view, { update = false, moveFocus = false } = {}) {
  for (const id of views) {
    const active = id === view;
    $(id).hidden = !active;
    $(`tab-${id}`).setAttribute('aria-selected', active);
    $(`tab-${id}`).tabIndex = active ? 0 : -1;
  }
  if (update && location.hash !== `#${view}`) history.pushState(null, '', `#${view}`);
  if (moveFocus) $(`tab-${view}`).focus();
}

function installTabs() {
  const sync = () => {
    const target = location.hash.slice(1);
    if (!target || views.includes(target)) setView(target || views[0]);
  };
  sync();
  window.addEventListener('hashchange', sync);
  for (const [index, view] of views.entries()) {
    const tab = $(`tab-${view}`);
    tab.addEventListener('click', () => setView(view, { update: true }));
    tab.addEventListener('keydown', (event) => {
      const next = { ArrowLeft: index + 2, ArrowRight: index + 1, Home: 0, End: 2 }[event.key];
      if (next === undefined) return;
      event.preventDefault();
      setView(views[next % views.length], { update: true, moveFocus: true });
    });
  }
  document
    .querySelectorAll('[data-view]')
    .forEach((button) =>
      button.addEventListener('click', () =>
        setView(button.dataset.view, { update: true, moveFocus: true }),
      ),
    );
  $('feature-link').addEventListener('click', (event) => {
    event.preventDefault();
    setView('walkthrough', { update: true, moveFocus: true });
  });
}

function highlight(text, path) {
  if (!path.endsWith('.py')) return [document.createTextNode(text || ' ')];
  const pattern =
    /(?<comment>#.*)|(?<string>"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*')|(?<keyword>\b(?:def|if|in|return|with|as|try|except|for|else|continue|not|or|and|None|True|False)\b)|(?<number>\b\d+\b)/g;
  const parts = [];
  let index = 0;
  for (const match of text.matchAll(pattern)) {
    const kind = Object.keys(match.groups).find((key) => match.groups[key] !== undefined);
    parts.push(
      document.createTextNode(text.slice(index, match.index)),
      node('span', match[0], `syntax-${kind}`),
    );
    index = match.index + match[0].length;
  }
  parts.push(document.createTextNode(text.slice(index) || (text ? '' : ' ')));
  return parts;
}

function installFlow(steps) {
  const stepIcons = ['file', 'sliders', 'layers', 'chart'];
  const fmtNumber = (index) => String(index + 1).padStart(2, '0');
  let active = 0;
  const buttons = steps.map((step, index) => {
    const item = node('li');
    const button = node('button');
    const head = node('span', undefined, 'node-head');
    head.setAttribute('aria-hidden', 'true');
    head.append(icon(stepIcons[index % stepIcons.length]), node('span', fmtNumber(index), 'node-index'));
    button.type = 'button';
    button.setAttribute('aria-controls', 'step-text source');
    button.append(head, node('span', step.name, 'node-name'));
    item.append(button);
    $('flow').append(item);
    button.addEventListener('click', () => selectStep(index));
    return button;
  });

  function showSource(index) {
    const source = steps[active].sources[index];
    $('source-file').textContent = source.path;
    $('source-range').textContent = `L${source.start}–${source.end}`;
    $('source-link').href = source.url;
    const lines = source.lines.map((text, i) => {
      const line = node('span', undefined, 'line');
      const num = node('span', source.start + i, 'line-no');
      num.setAttribute('aria-hidden', 'true');
      const code = node('span', undefined, 'line-code');
      code.append(...highlight(text, source.path), document.createTextNode('\n'));
      line.append(num, code);
      return line;
    });
    $('snippet').replaceChildren(...lines);
    $('code-scroll').scrollTo(0, 0);
  }

  function selectStep(index) {
    active = index;
    const step = steps[index];
    buttons.forEach((button, i) => button.setAttribute('aria-pressed', i === index));
    $('step-number').textContent = fmtNumber(index);
    $('step-title').textContent = step.name;
    prose($('step-text'), step.text);
    $('source-select').replaceChildren(...step.sources.map(({ label }, i) => new Option(label, i)));
    showSource(0);
  }

  $('step-count').textContent = `${steps.length} steps`;
  $('source-select').addEventListener('change', (event) => showSource(Number(event.target.value)));
  $('jump-source').addEventListener('click', () => $('source').focus());
  selectStep(0);
}

function showReport(report) {
  const date = prettyDate(report.reference_date);
  const summary = `${report.total_sections} sections · Checked ${date} (UTC)`;
  $('snapshot-meta').textContent = summary;
  $('results-meta').textContent = summary;
  $('ci-exit').textContent = `CI exit ${report.exit_code}`;
  $('results-description').textContent =
    `Output from the real checker against ${report.file} at the source revision. This is a snapshot, not a live health check.`;
  $('ci-note').textContent =
    `${report.needs_attention} of ${report.total_sections} sections count toward a failing CI check. Previously tagged stale sections are reported separately.`;

  for (const prefix of ['snapshot', 'results']) {
    for (const [status, key, label] of statuses) {
      const cls = `status-${status.toLowerCase()}`;
      const count = report[key];
      if (count > 0) {
        const bar = node('span', undefined, cls);
        bar.style.flexGrow = count;
        $(`${prefix}-bar`).append(bar);
      }
      const item = node('li', undefined, cls);
      item.append(node('span', undefined, 'swatch'), node('span', label), node('strong', count));
      $(`${prefix}-legend`).append(item);
    }
  }

  const filter = $('status-filter');
  statuses.forEach(([id, key, label]) => filter.add(new Option(`${label} (${report[key]})`, id)));
  function drawTable() {
    const rows = report.sections.filter((row) => filter.value === 'all' || filter.value === row.status);
    $('report-rows').replaceChildren(
      ...rows.map((row) => {
        const tr = node('tr');
        const status = node('span', undefined, `cell-status status-${row.status.toLowerCase()}`);
        status.append(node('span', undefined, 'swatch'), node('span', statusLabel[row.status]));
        const td = node('td');
        td.append(status);
        tr.append(
          node('td', row.heading || '(Untitled section)'),
          td,
          node('td', row.last_updated),
          node('td', row.detail),
        );
        return tr;
      }),
    );
    if (!rows.length) {
      const row = $('report-rows').insertRow();
      const empty = row.insertCell();
      empty.colSpan = 4;
      empty.textContent = 'No sections match this status.';
    }
  }
  filter.addEventListener('change', drawTable);
  drawTable();
}

function showHistory(guide) {
  $('handoff-link').href = `${guide.repo}/blob/${guide.commit}/.ai/session.md`;
  if (!guide.changes.length) {
    $('history-status').textContent = 'No matching commits are available in this checkout.';
    if (!guide.shallow) $('history-status').textContent = 'No matching commits were found.';
  } else if (guide.shallow) {
    $('history-status').textContent =
      'This checkout has partial Git history; older changes may be missing.';
  }
  for (const entry of guide.changes) {
    const item = node('li');
    const content = node('div');
    const link = node('a', entry.message);
    const date = node('time', prettyDate(entry.day));
    date.dateTime = entry.day;
    link.href = entry.url;
    content.append(link, node('code', entry.sha.slice(0, 7)), node('p', entry.paths.join(' · ')));
    item.append(icon('git'), content, date);
    $('history').append(item);
  }
}

function populate(guide) {
  $('guide-title').textContent = guide.title;
  $('category').textContent = guide.category;
  $('description').textContent = guide.description;
  $('sha').textContent = guide.commit.slice(0, 7);
  $('revision').href = `${guide.repo}/tree/${guide.commit}`;
  $('guide-source').href = './memory-freshness.md';
  $('entry').href = `${guide.repo}/blob/${guide.commit}/${guide.entry}`;
  $('entry').querySelector('code').textContent = guide.entry;
  $('threshold').textContent = `${guide.report.threshold_days}-day default threshold`;
  prose($('overview'), guide.overview);
  prose($('limit'), guide.limit);
  prose($('reason'), guide.reason);
  $('decision-link').href = guide.decisions[0].url;
  $('decision-link').querySelector('span').textContent = guide.decisions[0].label;
  if (guide.changedSources.length) {
    $('drift').hidden = false;
    $('drift').textContent =
      `The guide shows the pinned revision. Cited sources to review in this checkout: ${guide.changedSources.join(', ')}.`;
  }
  $('feature-search').addEventListener('input', (event) => {
    const matches = `${guide.title} ${guide.category}`
      .toLowerCase()
      .includes(event.target.value.trim().toLowerCase());
    $('feature-link').hidden = !matches;
    $('no-features').hidden = matches;
  });
  $('copy').addEventListener('click', async () => {
    try {
      await navigator.clipboard.writeText($('command').textContent);
      $('copy-status').textContent = 'Command copied.';
    } catch {
      const range = document.createRange();
      range.selectNodeContents($('command'));
      const selection = window.getSelection();
      selection.removeAllRanges();
      selection.addRange(range);
      $('copy-status').textContent = 'Command selected. Copy it using your browser.';
    }
  });
  installFlow(guide.steps);
  showReport(guide.report);
  showHistory(guide);
  installTabs();
  $('load-status').hidden = true;
  $('guide').hidden = false;
}

try {
  const response = await fetch('guide.json');
  if (!response.ok) throw new Error(`HTTP ${response.status}`);
  populate(await response.json());
} catch (error) {
  $('load-status').textContent =
    'The feature guide couldn’t load. Rebuild the Explorer and reload this page.';
  console.error(error);
}
