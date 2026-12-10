import './style.css';

const API = (import.meta.env.VITE_API_URL || '').replace(/\/+$/, '');
const PASSKEY = import.meta.env.VITE_PASSKEY;
const MAX_HISTORY = 12;

const $ = (id) => document.getElementById(id);

let problems = [];
let current = null;
let busy = false;

const drafts = {};
const results = {};
const history = {};

/* ---------------------------------------------------------
   Helpers
--------------------------------------------------------- */

function el(tag, className = '', text = '') {
  const node = document.createElement(tag);
  if (className) node.className = className;
  if (text !== '') node.textContent = text;
  return node;
}

async function copyText(text, button, defaultLabel = 'Copy') {
  if (!navigator.clipboard) return;
  try {
    await navigator.clipboard.writeText(text);
    button.textContent = 'Copied!';
    setTimeout(() => {
      button.textContent = defaultLabel;
    }, 1400);
  } catch {
    button.textContent = 'Failed';
    setTimeout(() => {
      button.textContent = defaultLabel;
    }, 1400);
  }
}

function updateInputStats() {
  const val = $('input').value;
  const lines = val.length === 0 ? 0 : val.split('\n').length;
  $('input-stats').textContent = `${lines} ${lines === 1 ? 'line' : 'lines'} · ${val.length} ${val.length === 1 ? 'char' : 'chars'}`;
}

function setInputValue(value) {
  $('input').value = value;
  if (current) {
    drafts[current.id] = value;
    updateSidebarDots();
  }
  updateInputStats();
  $('input').focus();
}

/* ---------------------------------------------------------
   Gate / Session Lock
--------------------------------------------------------- */

function unlock() {
  $('gate').hidden = true;
  $('app').hidden = false;
  $('gate-error').textContent = '';
  checkHealth();
  load();
}

function lock() {
  sessionStorage.removeItem('unlocked');
  $('app').hidden = true;
  $('gate').hidden = false;
  $('passkey').value = '';
  $('gate-error').textContent = '';
  closeHelpModal();
  $('passkey').focus();
}

$('toggle-passkey').addEventListener('click', () => {
  const input = $('passkey');
  const show = input.type === 'password';
  input.type = show ? 'text' : 'password';

  const btn = $('toggle-passkey');
  btn.setAttribute('aria-pressed', String(show));
  btn.setAttribute('aria-label', show ? 'Hide passkey' : 'Show passkey');
  btn.querySelector('.eye-open').hidden = show;
  btn.querySelector('.eye-closed').hidden = !show;
});

$('gate-form').addEventListener('submit', (e) => {
  e.preventDefault();

  if (PASSKEY && $('passkey').value === PASSKEY) {
    sessionStorage.setItem('unlocked', '1');
    unlock();
    return;
  }

  $('gate-error').textContent = PASSKEY
    ? 'Wrong passkey. Check it and try again.'
    : 'No passkey is configured. Contact an ACM / CoderClub organizer.';

  const card = document.querySelector('.gate-card');
  card.classList.remove('shake');
  void card.offsetWidth;
  card.classList.add('shake');
  $('passkey').select();
});

$('lock-btn').addEventListener('click', lock);

/* ---------------------------------------------------------
   API Communication
--------------------------------------------------------- */

async function request(path, options = {}) {
  const res = await fetch(API + path, {
    ...options,
    signal: AbortSignal.timeout(15000),
  });

  let data;
  try {
    data = await res.json();
  } catch {
    throw new Error('Server returned an invalid response.');
  }

  if (!res.ok) {
    throw Object.assign(
      new Error(data.detail || data.error || 'Request failed'),
      { fromApi: true }
    );
  }

  return data;
}

function formatError(err) {
  if (err.fromApi) return err.message;
  if (err.name === 'TimeoutError') return 'Request timed out. Try again.';
  return err.message === 'Server returned an invalid response.'
    ? err.message
    : 'Could not reach the oracle server. Try again.';
}

async function checkHealth() {
  const badge = $('health-badge');
  const text = $('health-text');
  badge.className = 'status-pill checking';
  text.textContent = 'Checking Oracle…';

  try {
    const data = await request('/api/health');
    if (data?.status === 'healthy') {
      badge.className = 'status-pill online';
      text.textContent = 'Oracle Online';
    } else {
      badge.className = 'status-pill offline';
      text.textContent = 'Oracle Degraded';
    }
  } catch {
    badge.className = 'status-pill offline';
    text.textContent = 'Oracle Offline';
  }
}

/* ---------------------------------------------------------
   Problems Loading & Navigation
--------------------------------------------------------- */

async function load() {
  $('error-box').hidden = true;
  $('statement-skeleton').hidden = false;
  $('details').replaceChildren();
  $('load-sample').hidden = true;
  $('question-status').hidden = true;
  $('question-badge').textContent = 'LOADING';
  $('title').textContent = 'Loading questions…';

  try {
    const data = await request('/api/problems');
    if (!Array.isArray(data) || data.length === 0) {
      throw new Error('No questions are currently available.');
    }

    problems = data;
    $('problem-count').textContent = String(problems.length);

    $('list').replaceChildren(
      ...problems.map((p) => {
        const button = document.createElement('button');
        button.type = 'button';
        button.dataset.id = String(p.id);
        button.append(
          el('span', 'q-label', `Q${p.id}`),
          el('span', 'q-dot')
        );
        button.onclick = () => select(p.id);
        return button;
      })
    );

    $('statement-skeleton').hidden = true;
    updateProgress();
    select(problems[0].id);
  } catch (err) {
    $('statement-skeleton').hidden = true;
    $('question-badge').textContent = 'CONNECTION ISSUE';
    $('title').textContent = 'Unable to load problems';
    $('error-message').textContent = formatError(err);
    $('error-box').hidden = false;
  }
}

function updateProgress() {
  const probedCount = problems.filter((p) => Boolean(results[p.id])).length;
  $('progress-text').textContent = `${probedCount} / ${problems.length} Probed`;
}

function updateSidebarDots() {
  for (const button of $('list').children) {
    const id = button.dataset.id;
    const dot = button.querySelector('.q-dot');
    if (!dot) continue;

    dot.className = 'q-dot';
    if (results[id]) {
      dot.classList.add(results[id].error ? 'err' : 'ok');
    } else if (drafts[id]?.trim()) {
      dot.classList.add('draft');
    }
  }
}

function select(id) {
  if (current) {
    drafts[current.id] = $('input').value;
  }

  current = problems.find((p) => String(p.id) === String(id));
  if (!current) return;

  for (const button of $('list').children) {
    button.setAttribute('aria-current', String(button.dataset.id === String(id)));
  }

  $('question-badge').textContent = `PROBLEM ${String(current.id).padStart(2, '0')}`;
  $('title').textContent = current.title;
  $('load-sample').hidden = !(current.samples && current.samples.length > 0);

  // Format cards
  const infoGrid = el('div', 'info-grid');
  const inputCard = el('div', 'detail-card');
  inputCard.append(el('h3', '', 'Input Format'), el('p', '', current.input_format));

  const outputCard = el('div', 'detail-card');
  outputCard.append(el('h3', '', 'Output Format'), el('p', '', current.output_format));
  infoGrid.append(inputCard, outputCard);

  // Constraints card
  const constraintsCard = el('div', 'detail-card');
  constraintsCard.append(el('h3', '', 'Constraints'));
  const constraintsList = el('ul', 'constraint-list');
  constraintsList.append(...current.constraints.map((c) => el('li', '', c)));
  constraintsCard.append(constraintsList);

  // Sample test case cards
  const samplesSection = el('div', 'samples-section');
  current.samples.forEach((sample, idx) => {
    const card = el('div', 'sample-card');

    const head = el('div', 'sample-head');
    head.append(el('h3', '', `Sample ${idx + 1}`));
    const loadBtn = el('button', 'btn-mini', 'Load Input');
    loadBtn.type = 'button';
    loadBtn.onclick = () => setInputValue(sample.input);
    head.append(loadBtn);

    const ioGrid = el('div', 'sample-io-grid');

    const inPane = el('div', 'sample-pane');
    const inHead = el('div', 'sample-pane-head');
    inHead.append(el('h4', '', 'Input'));
    const copyInBtn = el('button', 'btn-mini', 'Copy');
    copyInBtn.type = 'button';
    copyInBtn.onclick = () => copyText(sample.input, copyInBtn);
    inHead.append(copyInBtn);
    inPane.append(inHead, el('pre', '', sample.input));

    const outPane = el('div', 'sample-pane');
    const outHead = el('div', 'sample-pane-head');
    outHead.append(el('h4', '', 'Expected Output'));
    const copyOutBtn = el('button', 'btn-mini', 'Copy');
    copyOutBtn.type = 'button';
    copyOutBtn.onclick = () => copyText(sample.output, copyOutBtn);
    outHead.append(copyOutBtn);
    outPane.append(outHead, el('pre', '', sample.output));

    ioGrid.append(inPane, outPane);
    card.append(head, ioGrid);
    samplesSection.append(card);
  });

  $('details').replaceChildren(infoGrid, constraintsCard, samplesSection);

  $('input').value = drafts[current.id] || '';
  updateInputStats();
  updateSidebarDots();
  show();
  renderHistory();
}

/* ---------------------------------------------------------
   Console Output & Probe History
--------------------------------------------------------- */

function show() {
  if (!current) return;

  const result = results[current.id];
  const outputEl = $('output');
  const metaEl = $('meta');
  const statusChip = $('question-status');

  outputEl.textContent = result ? result.text : 'Output appears here.';
  outputEl.classList.toggle('error', Boolean(result?.error));

  metaEl.className = 'meta-pill';
  if (busy && result?.running) {
    metaEl.textContent = 'Running…';
  } else if (result?.error) {
    metaEl.classList.add('error');
    metaEl.textContent = 'Input / Request Error';
  } else if (result?.time) {
    metaEl.classList.add('ok');
    metaEl.textContent = `Success · ${result.time}`;
  } else {
    metaEl.textContent = 'Ready';
  }

  if (!result || result.running) {
    statusChip.hidden = true;
  } else {
    statusChip.hidden = false;
    statusChip.className = `state-chip ${result.error ? 'err' : 'ok'}`;
    statusChip.textContent = result.error ? 'Last Run Error' : 'Probed';
  }

  $('run').disabled = busy;
  $('run-spinner').hidden = !busy;
  $('run-label').textContent = busy ? 'Running…' : 'Run Oracle';
}

function renderHistory() {
  if (!current) return;
  const entries = history[current.id] || [];
  $('history-count').textContent = `(${entries.length})`;
  $('clear-history').hidden = entries.length === 0;

  if (entries.length === 0) {
    $('history-list').replaceChildren(
      el('p', 'history-empty', 'Run inputs on this problem to compare input → output patterns.')
    );
    return;
  }

  const items = entries.map((entry) => {
    const item = el('div', `history-item${entry.error ? ' err' : ''}`);

    const top = el('div', 'history-item-top');
    const badge = el(
      'span',
      'history-badge',
      entry.error ? `Error · ${entry.timestamp}` : `${entry.time} · ${entry.timestamp}`
    );
    const reloadBtn = el('button', 'btn-mini', 'Reload');
    reloadBtn.type = 'button';
    reloadBtn.onclick = () => setInputValue(entry.input);
    top.append(badge, reloadBtn);

    const io = el('div', 'history-io');
    const inBox = el('div', 'history-code', entry.input === '' ? '(empty input)' : entry.input);
    const arrow = el('span', 'history-arrow', '→');
    const outBox = el('div', 'history-code out', entry.output === '' ? '(empty output)' : entry.output);
    io.append(inBox, arrow, outBox);

    item.append(top, io);
    return item;
  });

  $('history-list').replaceChildren(...items);
}

async function run() {
  if (busy || !current) return;

  const id = current.id;
  const input = $('input').value;
  drafts[id] = input;
  busy = true;

  results[id] = { text: 'Running oracle…', running: true };
  show();

  try {
    const data = await request(`/api/problems/${id}/run`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ input }),
    });

    const elapsed = `${data.execution_time_ms} ms`;
    results[id] = {
      text: data.output,
      time: elapsed,
      error: false,
    };

    history[id] = [
      {
        input,
        output: data.output,
        time: elapsed,
        error: false,
        timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit', second: '2-digit' }),
      },
      ...(history[id] || []),
    ].slice(0, MAX_HISTORY);
  } catch (err) {
    const msg = formatError(err);
    results[id] = {
      text: msg,
      error: true,
    };

    history[id] = [
      {
        input,
        output: msg,
        time: null,
        error: true,
        timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit', second: '2-digit' }),
      },
      ...(history[id] || []),
    ].slice(0, MAX_HISTORY);
  } finally {
    busy = false;
    updateProgress();
    updateSidebarDots();
    show();
    renderHistory();
  }
}

/* ---------------------------------------------------------
   Modal & Event Listeners
--------------------------------------------------------- */

function openHelpModal() {
  $('help-modal').hidden = false;
  $('close-help').focus();
}

function closeHelpModal() {
  $('help-modal').hidden = true;
}

$('run').addEventListener('click', run);
$('retry').addEventListener('click', () => {
  checkHealth();
  load();
});

$('load-sample').addEventListener('click', () => {
  if (current?.samples?.length) {
    setInputValue(current.samples[0].input);
  }
});

$('clear-input').addEventListener('click', () => setInputValue(''));

$('copy-output').addEventListener('click', () => {
  copyText($('output').textContent, $('copy-output'));
});

$('clear-history').addEventListener('click', () => {
  if (!current) return;
  history[current.id] = [];
  renderHistory();
});

$('input').addEventListener('input', () => {
  if (current) {
    drafts[current.id] = $('input').value;
    updateSidebarDots();
  }
  updateInputStats();
});

$('input').addEventListener('keydown', (e) => {
  if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) {
    e.preventDefault();
    run();
  }
});

$('help-btn').addEventListener('click', openHelpModal);
$('close-help').addEventListener('click', closeHelpModal);
$('close-help-primary').addEventListener('click', closeHelpModal);
$('help-modal').addEventListener('click', (e) => {
  if (e.target === $('help-modal')) closeHelpModal();
});

document.addEventListener('keydown', (e) => {
  if (e.key === 'Escape' && !$('help-modal').hidden) {
    closeHelpModal();
    return;
  }

  if ($('app').hidden || !$('help-modal').hidden || problems.length === 0 || !current) return;

  if (e.altKey && (e.key === 'ArrowDown' || e.key === 'ArrowUp')) {
    e.preventDefault();
    const idx = problems.findIndex((p) => String(p.id) === String(current.id));
    if (idx === -1) return;
    const nextIdx = e.key === 'ArrowDown'
      ? (idx + 1) % problems.length
      : (idx - 1 + problems.length) % problems.length;
    select(problems[nextIdx].id);
  }
});

// Restore session
if (sessionStorage.getItem('unlocked') === '1') {
  unlock();
}
