
import './style.css';

const API = (import.meta.env.VITE_API_URL || '').replace(/\/+$/, '');
const PASSKEY = import.meta.env.VITE_PASSKEY;

const $ = (id) => document.getElementById(id);

let problems = [];
let current = null;

const drafts = {};
const results = {};

let busy = false;

function unlock() {
  $('gate').hidden = true;
  $('app').hidden = false;
  load();
}

// Passkey verification
$('gate-form').addEventListener('submit', (e) => {
  e.preventDefault();

  if (PASSKEY && $('passkey').value === PASSKEY) {
    sessionStorage.setItem('unlocked', '1');
    unlock();
  } else {
    $('gate-error').textContent = PASSKEY
      ? 'Wrong passkey. Check it and try again.'
      : 'No passkey is configured. Tell an organizer.';

    $('passkey').select();
  }
});

// API request handler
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

function message(err) {
  if (err.fromApi) return err.message;

  if (err.name === 'TimeoutError') {
    return 'Request timed out. Try again.';
  }

  return err.message === 'Server returned an invalid response.'
    ? err.message
    : 'Could not reach the server. Try again.';
}

// Safe HTML element creation
function el(tag, text = '') {
  const node = document.createElement(tag);
  node.textContent = text;
  return node;
}

// Load all questions
async function load() {
  $('retry').hidden = true;
  $('title').textContent = 'Loading questions…';

  try {
    const data = await request('/api/problems');

    if (!Array.isArray(data) || data.length === 0) {
      throw new Error('No questions are currently available.');
    }

    problems = data;

    $('list').replaceChildren(
      ...problems.map((p) => {
        const button = el('button', `Q${p.id}`);

        button.type = 'button';
        button.dataset.id = p.id;
        button.onclick = () => select(p.id);

        return button;
      })
    );

    select(problems[0].id);

  } catch (err) {
    $('title').textContent = message(err);
    $('retry').hidden = false;
  }
}

// Select a question
function select(id) {
  if (current) {
    drafts[current.id] = $('input').value;
  }

  current = problems.find(
    (p) => String(p.id) === String(id)
  );

  if (!current) return;

  for (const button of $('list').children) {
    button.setAttribute(
      'aria-current',
      String(button.dataset.id === String(id))
    );
  }

  $('title').textContent = current.title;

  const constraints = el('ul');

  constraints.append(
    ...current.constraints.map((c) => el('li', c))
  );

  const samples = current.samples.flatMap((sample, i) => [
    el('h3', `Sample ${i + 1}`),
    el('h4', 'Input'),
    el('pre', sample.input),
    el('h4', 'Output'),
    el('pre', sample.output),
  ]);

  $('details').replaceChildren(
    el('h3', 'Input format'),
    el('p', current.input_format),

    el('h3', 'Output format'),
    el('p', current.output_format),

    el('h3', 'Constraints'),
    constraints,

    ...samples
  );

  $('input').value = drafts[id] || '';

  show();
}

// Update output and button state
function show() {
  if (!current) return;

  const result = results[current.id];

  $('output').textContent =
    result ? result.text : 'Output appears here.';

  $('output').classList.toggle(
    'error',
    Boolean(result?.error)
  );

  $('meta').textContent =
    result?.time ?? 'Ctrl + Enter also runs';

  $('run').disabled = busy;
}

// Run the selected question
async function run() {
  if (busy || !current) return;

  const id = current.id;
  const input = $('input').value;

  busy = true;

  results[id] = { text: 'Running…' };
  show();

  try {
    const data = await request(`/api/problems/${id}/run`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ input }),
    });

    results[id] = {
      text: data.output,
      time: `Ran in ${data.execution_time_ms} ms`,
    };

  } catch (err) {
    results[id] = {
      text: message(err),
      error: true,
    };

  } finally {
    busy = false;
    show();
  }
}

// Event listeners
$('run').addEventListener('click', run);
$('retry').addEventListener('click', load);

$('input').addEventListener('keydown', (e) => {
  if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) {
    e.preventDefault();
    run();
  }
});

// Restore session
if (sessionStorage.getItem('unlocked') === '1') {
  unlock();
}
