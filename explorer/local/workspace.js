const $ = (id) => document.getElementById(id);
let project = '0';
let selected = 'session.md';
let mode = 'read';
let snapshot;
let fingerprint = '';
let listFingerprint = '';
let request = 0;
let feedbackTimer;
const labels = {
  'session.md': 'Active handoff',
  'context.md': 'Project context',
  'memory.md': 'Project memory',
  'architecture.md': 'Architecture',
  'decisions.md': 'Decisions',
  'session-history.md': 'Session history',
  'tasks.md': 'Tasks',
};
const label = (path) =>
  labels[path] ||
  path
    .split('/')
    .pop()
    .replace(/\.md$/i, '')
    .replaceAll('-', ' ')
    .replace(/^./, (first) => first.toUpperCase());

function node(tag, text, cls) {
  const element = document.createElement(tag);
  if (text !== undefined) element.textContent = text;
  if (cls) element.className = cls;
  return element;
}

function statusName(item) {
  const { status } = item;
  if (!status) return item.tracked ? 'Tracked' : 'Local only';
  if (status === '??') return 'Untracked';
  if (isConflict(status)) return 'Merge conflict';
  const names = { A: 'Added', D: 'Deleted', M: 'Modified', T: 'Type changed' };
  const [index, worktree] = status;
  return [
    index !== ' ' && `${names[index] || 'Changed'} · staged`,
    worktree !== ' ' && `${names[worktree] || 'Changed'} · unstaged`,
  ]
    .filter(Boolean)
    .join(' / ');
}

function relativeTime(iso) {
  if (!iso) return '';
  const then = new Date(iso);
  if (Number.isNaN(then.getTime())) return '';
  const seconds = Math.round((Date.now() - then.getTime()) / 1000);
  if (seconds < 60) return 'just now';
  // Count whole units; rounding would show "2d ago" for last night's commit.
  const minutes = Math.floor(seconds / 60);
  if (minutes < 60) return `${minutes}m ago`;
  const hours = Math.floor(minutes / 60);
  if (hours < 24) return `${hours}h ago`;
  const days = Math.floor(hours / 24);
  if (days < 30) return `${days}d ago`;
  return then.toLocaleDateString();
}

// Relative labels age on their own, so refresh them on every poll instead of
// only when the note list or history is redrawn.
function tickTimes() {
  for (const element of document.querySelectorAll('[data-time]')) {
    const label = relativeTime(element.dataset.time);
    if (label && label !== element.textContent) element.textContent = label;
  }
}

function isConflict(status) {
  return ['DD', 'AU', 'UD', 'UA', 'DU', 'AA', 'UU'].includes(status);
}

function inline(target, source) {
  // Treat Markdown as text, never HTML. Format only simple inline notation.
  const token = /(`[^`]+`|\*\*[^*]+\*\*|\[[^\]]+\]\([^)]+\))/g;
  for (const part of source.split(token)) {
    if (part.startsWith('`') && part.endsWith('`')) target.append(node('code', part.slice(1, -1)));
    else if (part.startsWith('**') && part.endsWith('**'))
      target.append(node('strong', part.slice(2, -2)));
    else {
      const link = /^\[([^\]]+)\]\(([^)]+)\)$/.exec(part);
      if (link) {
        target.append(node('strong', link[1]), document.createTextNode(' '), node('code', link[2]));
      } else target.append(document.createTextNode(part));
    }
  }
  return target;
}

function markdown(source) {
  const result = document.createDocumentFragment();
  const lines = source.replace(/<!--[^]*?(?:-->|$)/g, '').split(/\r?\n/);
  let list;
  let paragraph = [];
  function flush() {
    if (paragraph.length) result.append(inline(node('p'), paragraph.join(' ')));
    paragraph = [];
  }
  const cells = (line) =>
    line
      .trim()
      .replace(/^\||\|$/g, '')
      .split('|')
      .map((cell) => cell.trim());
  for (let i = 0; i < lines.length; i++) {
    const line = lines[i].trim();
    const bullet = /^([-*+] |\d+[.)] )(.*)/.exec(line);
    if (!bullet) list = null;
    if (!line) {
      flush();
      continue;
    }
    const heading = /^(#{1,6})\s+(.+)$/.exec(line);
    if (heading) {
      flush();
      if (heading[2] === 'Current task') result.append(inline(node('h3'), heading[2]));
      else result.append(inline(node(`h${Math.min(heading[1].length + 2, 6)}`), heading[2]));
    } else if (line.startsWith('```') || line.startsWith('~~~')) {
      flush();
      const fence = line.slice(0, 3);
      const code = [];
      while (i + 1 < lines.length && !lines[++i].trim().startsWith(fence)) code.push(lines[i]);
      const pre = node('pre');
      pre.tabIndex = 0;
      pre.append(node('code', code.join('\n')));
      result.append(pre);
    } else if (
      line.startsWith('|') &&
      /^\|?[\s:|\-]+$/.test(lines[i + 1] || '') &&
      (lines[i + 1] || '').includes('-')
    ) {
      flush();
      const wrapper = node('div', undefined, 'md-table');
      wrapper.tabIndex = 0;
      const table = node('table');
      const head = table.createTHead().insertRow();
      cells(line).forEach((cell) => {
        const th = inline(node('th'), cell);
        th.scope = 'col';
        head.append(th);
      });
      const body = table.createTBody();
      i++;
      while ((lines[i + 1] || '').trim().startsWith('|')) {
        const row = body.insertRow();
        cells(lines[++i]).forEach((cell) => inline(row.insertCell(), cell));
      }
      wrapper.append(table);
      result.append(wrapper);
    } else if (bullet) {
      flush();
      const tag = /^\d/.test(bullet[1]) ? 'OL' : 'UL';
      if (list?.tagName !== tag) {
        list = node(tag.toLowerCase());
        result.append(list);
      }
      list.append(inline(node('li'), bullet[2]));
    } else if (/^(---+|\*\*\*+)$/.test(line)) {
      flush();
      result.append(node('hr'));
    } else if (line.startsWith('> ')) {
      flush();
      result.append(inline(node('blockquote'), line.slice(2)));
    } else paragraph.push(line);
  }
  flush();
  return result;
}

function drawBriefing(data) {
  const brief = $('briefing');
  const grid = $('briefing-grid');
  // The handoff note already shows these fields; summarize it only beside other notes.
  if (!data.summary?.goal || data.note?.path === 'session.md') {
    brief.hidden = true;
    return;
  }
  brief.hidden = false;
  const rows = [
    ['Goal', data.summary.goal],
    ['Next step', data.summary.next_step],
    ['Blocker', data.summary.blocker],
    ['Checkpoint', data.summary.checkpoint],
  ].filter(([, v]) => v);
  grid.replaceChildren(
    ...rows.map(([term, value]) => {
      const dt = node('dt', term);
      const dd = node('dd', undefined);
      inline(dd, value);
      return [dt, dd];
    }).flat(),
  );
}

function drawAttention(data) {
  const panel = $('attention');
  const list = $('attention-list');
  const items = [];
  if (data.note && data.note.error) {
    items.push({ level: 'critical', text: `Could not read ${data.note.path}: ${data.note.error}` });
  }
  for (const item of data.notes) {
    if (isConflict(item.status)) {
      items.push({ level: 'critical', text: `Merge conflict in ${item.path}`, path: item.path,
        label: `View merge conflict in ${item.path}` });
    } else if (item.status && item.status.includes('D') && !item.available) {
      items.push({ level: 'warn', text: `${item.path} was deleted`, path: item.path,
        label: `View deleted note ${item.path}` });
    }
  }
  if (data.note && data.note.truncated) {
    items.push({ level: 'warn', text: `${data.note.path} exceeds the preview limit, so its text or diff may be cut short. Open locally for the full file.` });
  }
  // Show the most severe first, then cap the list to avoid alert fatigue.
  items.sort((a, b) => (a.level === 'critical' ? 0 : 1) - (b.level === 'critical' ? 0 : 1));
  const visible = items.slice(0, 3);
  const count = items.length - visible.length;
  panel.hidden = visible.length === 0;
  if (visible.length) {
    $('attention-count').textContent = items.length > 1 ? `${items.length} items` : '';
    list.replaceChildren(...visible.map((item) => {
      const li = node('li', undefined, `attention-item ${item.level}`);
      const dot = node('span', undefined, 'attention-dot');
      dot.setAttribute('aria-hidden', 'true');
      li.append(dot, node('span', item.text));
      if (item.path) {
        const btn = node('button', 'View', 'attention-link');
        btn.type = 'button';
        btn.setAttribute('aria-label', item.label);
        btn.addEventListener('click', () => select(item.path, 'diff', true));
        li.append(btn);
      }
      return li;
    }));
    if (count > 0) list.append(node('li', `+ ${count} more`, 'attention-more'));
  }
}

function drawStatusBadge(data) {
  const badge = $('status-badge');
  const text = $('status-text');
  if (!data.git) {
    badge.hidden = true;
    return;
  }
  badge.hidden = false;
  badge.title = 'Git status of the Markdown notes under .ai/ only';
  const conflicts = data.notes.filter((n) => isConflict(n.status)).length;
  const changed = data.notes.filter((n) => n.status).length;
  if (conflicts > 0) {
    badge.className = 'status-badge conflict';
    text.textContent = `${conflicts} note${conflicts > 1 ? 's' : ''} in conflict`;
  } else if (changed > 0) {
    badge.className = 'status-badge dirty';
    text.textContent = `${changed} uncommitted note${changed > 1 ? 's' : ''}`;
  } else {
    badge.className = 'status-badge clean';
    text.textContent = 'Notes clean';
  }
}

function drawNotes(data) {
  const filter = $('note-search').value.trim().toLowerCase();
  const next = JSON.stringify([data.notes, filter, selected]);
  if (next === listFingerprint) return;
  listFingerprint = next;
  const visible = data.notes.filter((item) =>
    `${item.path} ${label(item.path)}`.toLowerCase().includes(filter),
  );
  $('note-count').textContent = data.limited ? `${data.notes.length}+` : data.notes.length;
  $('note-empty').hidden = visible.length > 0;
  $('note-empty').textContent = data.notes.length
    ? 'No matching notes.'
    : 'No .ai Markdown files found.';
  $('note-list').replaceChildren(
    ...visible.map((item) => {
      const li = node('li');
      const button = node('button', undefined, 'note-link');
      button.type = 'button';
      button.dataset.note = item.path;
      if (item.path === selected) button.setAttribute('aria-current', 'true');
      button.append(node('span', label(item.path)));
      if (item.modified) {
        const stamp = node('span', relativeTime(item.modified), 'note-time');
        stamp.dataset.time = item.modified;
        button.append(stamp);
      }
      if (item.status) {
        const mark = node('span', undefined, 'mark');
        mark.setAttribute('aria-hidden', 'true');
        button.append(mark, node('span', ` (${statusName(item)})`, 'sr-only'));
      }
      button.addEventListener('click', () => select(item.path, 'read', true));
      li.append(button);
      return li;
    }),
  );
}

function drawReader(data) {
  const { note } = data;
  const meta = data.notes.find((item) => item.path === note?.path);
  $('reader-title').textContent = note ? label(note.path) : 'No project notes yet';
  $('reader-path').textContent = note ? `.ai/${note.path}` : '';
  $('reader-kind').textContent = !note
    ? 'PROJECT MEMORY'
    : note.path === 'session.md'
      ? 'CURRENT WORK'
      : 'PROJECT NOTE';
  $('reader-toolbar').hidden = !note;
  $('reader-status').hidden = !meta;
  $('reader-status').classList.toggle('clean', !meta?.status);
  $('reader-status').textContent = meta ? statusName(meta) : '';
  $('copy-resume').hidden = note?.path !== 'session.md' || !note.available;
  $('read-mode').setAttribute('aria-pressed', mode === 'read');
  $('diff-mode').setAttribute('aria-pressed', mode === 'diff');
  const warning =
    note?.error ||
    (note?.truncated
      ? 'A version of this file exceeds the preview limit. Open it locally for the complete text or diff.'
      : '');
  $('reader-alert').hidden = !warning;
  $('reader-alert').textContent = warning;
  const content = $('note-content');
  if (!note) {
    content.replaceChildren(
      node(
        'p',
        'Run the OmniAgent installer in this project, then refresh to see its handoff and memory files.',
      ),
    );
    return;
  }
  if (mode === 'diff') {
    const hint = node(
      'p',
      data.git
        ? 'Saved working copy compared with HEAD. Staged and unstaged edits are shown together.'
        : 'This project has no Git history to compare.',
    );
    if (!note.diff.length) {
      const message = note.truncated
        ? 'Diff unavailable for this large note.'
        : 'No content changes to show for this note.';
      content.replaceChildren(hint, node('p', message, 'muted'));
      return;
    }
    const pre = node('pre', undefined, 'diff');
    pre.tabIndex = 0;
    pre.setAttribute('aria-label', 'Unified note diff');
    pre.append(
      ...note.diff.map((line) =>
        node(
          'span',
          line || ' ',
          line.startsWith('+')
            ? 'diff-add'
            : line.startsWith('-')
              ? 'diff-remove'
              : line.startsWith('@@')
                ? 'diff-hunk'
                : '',
        ),
      ),
    );
    content.replaceChildren(hint, pre);
    if (note.diffTruncated)
      content.append(node('p', 'Only the first 500 diff lines are shown.', 'muted'));
    return;
  }
  content.replaceChildren(
    note.available
      ? note.content
        ? markdown(note.content)
        : node('p', note.error || 'This note is empty.')
      : node(
          'p',
          'This file is not present in the working copy. Open Local diff to inspect removed lines.',
        ),
  );
}

function drawActivity(data) {
  const changes = data.notes.filter((item) => item.status);
  $('change-count').textContent = changes.length;
  $('changes-empty').hidden = changes.length > 0;
  $('changes-empty').textContent = data.git
    ? 'No pending Git changes in the listed notes.'
    : 'No Git repository detected. Saved notes still update here.';
  $('changes-list').replaceChildren(
    ...changes.map((item) => {
      const li = node('li');
      const button = node('button', undefined, 'file-change');
      button.type = 'button';
      button.append(node('span', `.ai/${item.path}`), node('span', statusName(item)));
      button.addEventListener('click', () => select(item.path, 'diff', true));
      li.append(button);
      return li;
    }),
  );
  $('history-empty').hidden = data.history.length > 0;
  $('history-empty').textContent = data.git
    ? 'No commits have touched .ai/ on this branch yet.'
    : 'Git commit history is unavailable.';
  $('commit-list').replaceChildren(
    ...data.history.map(({ sha, date, author, subject }) => {
      const li = node('li');
      const detail = node('p');
      const time = node('time', relativeTime(date + 'T00:00:00') || date);
      time.dateTime = date;
      time.dataset.time = date + 'T00:00:00';
      detail.append(node('code', sha), time);
      if (author) detail.append(document.createTextNode(' · '), node('span', author, 'commit-author'));
      li.append(node('strong', subject), detail);
      return li;
    }),
  );
}

async function get(path) {
  const response = await fetch(path, { cache: 'no-store' });
  if (!response.ok) throw new Error(`HTTP ${response.status}`);
  return response.json();
}

async function update({ focus = false } = {}) {
  const current = ++request;
  try {
    const data = await get(`/api/workspace?${new URLSearchParams({ project, note: selected })}`);
    if (current !== request) return;
    $('refresh-error').hidden = true;
    $('loading').hidden = true;
    $('dashboard').hidden = false;
    $('sync-time').textContent =
      `Checked ${new Intl.DateTimeFormat(undefined, { timeStyle: 'medium' }).format(new Date())}`;
    selected = data.note?.path || 'session.md';
    snapshot = data;
    drawNotes(data);
    tickTimes();
    const next = JSON.stringify([data, mode]);
    if (next !== fingerprint) {
      fingerprint = next;
      $('project-title').textContent = data.title;
      $('branch').textContent = data.git?.branch || 'No Git repository';
      $('revision').textContent = data.git?.revision ? `HEAD ${data.git.revision}` : '';
      drawReader(data);
      document.title = `${data.note ? label(data.note.path) : 'Project memory'} · ${data.title} · OmniAgent Explorer`;
      drawActivity(data);
      drawBriefing(data);
      drawAttention(data);
      drawStatusBadge(data);
    }
    if (focus) {
      $('reader-title').tabIndex = -1;
      $('reader-title').focus();
    }
  } catch {
    if (current !== request) return;
    const target = snapshot ? $('refresh-error') : $('loading');
    target.hidden = false;
    target.textContent = 'Could not read this workspace. Check the local server and try refreshing.';
  }
}

function select(path, view, focus = false) {
  selected = path;
  mode = view;
  update({ focus });
}

$('project-select').addEventListener('change', (event) => {
  project = event.target.value;
  snapshot = undefined;
  fingerprint = '';
  listFingerprint = '';
  $('note-list').replaceChildren();
  $('dashboard').hidden = true;
  $('loading').hidden = false;
  $('loading').textContent = 'Loading project memory…';
  $('note-search').value = '';
  select('session.md', 'read');
});
$('note-search').addEventListener('input', () => {
  if (snapshot) drawNotes(snapshot);
});
$('refresh').addEventListener('click', () => update());
$('read-mode').addEventListener('click', () => select(selected, 'read'));
$('diff-mode').addEventListener('click', () => select(selected, 'diff'));
$('copy-resume').addEventListener('click', async () => {
  const message =
    'Read .ai/session.md. Check the current branch and saved changes, then tell me the next step before editing. Flag any mismatch or unverified test result.';
  try {
    await navigator.clipboard.writeText(message);
    $('feedback').textContent = 'Resume prompt copied.';
  } catch {
    $('feedback').textContent = message;
  }
  $('feedback').hidden = false;
  clearTimeout(feedbackTimer);
  feedbackTimer = setTimeout(() => {
    $('feedback').hidden = true;
  }, 6000);
});

try {
  const projects = await get('/api/projects');
  $('project-select').replaceChildren(...projects.map(({ id, label: title }) => new Option(title, id)));
  $('project-select').disabled = projects.length < 2;
  await update();
  setInterval(() => {
    if (!document.hidden) update();
  }, 5000);
} catch {
  $('loading').textContent = 'Could not connect to Explorer. Start the local server and reload.';
}
