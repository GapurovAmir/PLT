const API = 'https://jsonplaceholder.typicode.com';
const tabs = document.querySelectorAll('.tab');
const title = document.querySelector('#levelTitle');
const description = document.querySelector('#levelDescription');
const controls = document.querySelector('#controls');
const statusBox = document.querySelector('#status');
const summary = document.querySelector('#summary');
const results = document.querySelector('#results');
const reload = document.querySelector('#reload');

let level = 'basic';
let cachedPosts = [];
let cachedTodos = [];
let activeController = null;
let searchTimer = null;

const config = {
  basic: ['Базовый уровень — публикации', 'Загрузка первых 10 публикаций: ID и заголовок.'],
  medium: ['Средний уровень — поиск публикаций', 'Поиск по заголовку среди загруженных публикаций.'],
  advanced: ['Повышенный уровень — дашборд задач', 'Статистика выполненных и невыполненных задач с фильтром по userId.']
};

function setStatus(message, kind = '') {
  statusBox.textContent = message;
  statusBox.className = `status ${kind}`;
}
function clearView() {
  results.replaceChildren();
  summary.replaceChildren();
}
function stat(label, value) {
  const el = document.createElement('div');
  el.className = 'stat';
  const strong = document.createElement('strong');
  strong.textContent = String(value);
  const span = document.createElement('span');
  span.textContent = label;
  el.append(strong, span);
  summary.append(el);
}
function makeCard(heading, lines = [], badgeText = '', badgeClass = '') {
  const card = document.createElement('article');
  card.className = 'item';
  if (badgeText) {
    const badge = document.createElement('span');
    badge.className = `badge ${badgeClass}`;
    badge.textContent = badgeText;
    card.append(badge);
  }
  const h3 = document.createElement('h3');
  h3.textContent = heading;
  card.append(h3);
  for (const line of lines) {
    const p = document.createElement('p');
    p.textContent = line;
    card.append(p);
  }
  results.append(card);
}
function addInput(placeholder, id, type = 'text') {
  const input = document.createElement('input');
  input.id = id;
  input.placeholder = placeholder;
  input.type = type;
  input.setAttribute('aria-label', placeholder);
  controls.append(input);
  return input;
}
function addSelect(label, options, id) {
  const select = document.createElement('select');
  select.id = id;
  select.setAttribute('aria-label', label);
  for (const [value, text] of options) {
    const option = document.createElement('option');
    option.value = value;
    option.textContent = text;
    select.append(option);
  }
  controls.append(select);
  return select;
}
async function fetchJson(url, signal) {
  const response = await fetch(url, { signal });
  if (!response.ok) throw new Error(`HTTP ${response.status}`);
  return response.json();
}
async function loadBasic() {
  clearView();
  setStatus('Загрузка публикаций…');
  reload.disabled = true;
  try {
    const posts = await fetchJson(`${API}/posts?_limit=10`);
    for (const post of posts) makeCard(post.title, [`ID публикации: ${post.id}`, `ID пользователя: ${post.userId}`], `Публикация №${post.id}`);
    stat('Загружено публикаций', posts.length);
    setStatus(`Успешно загружено: ${posts.length}`, 'success');
  } catch (error) {
    setStatus(`Ошибка загрузки: ${error.message}. Проверьте соединение и повторите запрос.`, 'error');
  } finally {
    reload.disabled = false;
  }
}
async function loadMedium() {
  clearView();
  controls.replaceChildren();
  const input = addInput('Введите часть заголовка…', 'searchPosts');
  setStatus('Загрузка публикаций для поиска…');
  reload.disabled = true;
  try {
    if (!cachedPosts.length) cachedPosts = await fetchJson(`${API}/posts`);
    function renderMatches() {
      const query = input.value.trim().toLocaleLowerCase();
      results.replaceChildren();
      const matches = cachedPosts.filter(post => post.title.toLocaleLowerCase().includes(query));
      for (const post of matches) makeCard(post.title, [`ID публикации: ${post.id}`, `ID пользователя: ${post.userId}`], `Публикация №${post.id}`);
      stat('Всего публикаций', cachedPosts.length);
      stat('Найдено', matches.length);
      if (!matches.length) {
        const empty = document.createElement('p');
        empty.className = 'empty';
        empty.textContent = 'Совпадений нет. Измените поисковый запрос.';
        results.append(empty);
      }
      setStatus(query ? `Результаты поиска: ${matches.length}` : 'Показаны все публикации.', 'success');
    }
    input.addEventListener('input', () => {
      clearTimeout(searchTimer);
      searchTimer = setTimeout(renderMatches, 250);
    });
    renderMatches();
  } catch (error) {
    setStatus(`Ошибка загрузки: ${error.message}. Нажмите «Повторить запрос».`, 'error');
  } finally {
    reload.disabled = false;
  }
}
async function loadAdvanced() {
  clearView();
  controls.replaceChildren();
  const userSelect = addSelect('Фильтр по пользователю', [['all', 'Все пользователи'], ...Array.from({length: 10}, (_, i) => [String(i + 1), `Пользователь ${i + 1}`])], 'userFilter');
  setStatus('Загрузка задач…');
  reload.disabled = true;
  try {
    cachedTodos = await fetchJson(`${API}/todos`);
    function renderTodos() {
      results.replaceChildren();
      summary.replaceChildren();
      const userId = userSelect.value;
      const todos = userId === 'all' ? cachedTodos : cachedTodos.filter(todo => todo.userId === Number(userId));
      const done = todos.filter(todo => todo.completed).length;
      const pending = todos.length - done;
      stat('Всего задач', todos.length);
      stat('Выполнено', done);
      stat('Не выполнено', pending);
      for (const todo of todos) {
        makeCard(todo.title, [`ID задачи: ${todo.id}`, `ID пользователя: ${todo.userId}`],
          todo.completed ? 'Выполнено' : 'Не выполнено', todo.completed ? 'done' : 'todo');
      }
      setStatus(`Данные обновлены. Отображается задач: ${todos.length}`, 'success');
    }
    userSelect.addEventListener('change', renderTodos);
    renderTodos();
  } catch (error) {
    setStatus(`Ошибка загрузки: ${error.message}. Нажмите «Повторить запрос».`, 'error');
  } finally {
    reload.disabled = false;
  }
}
async function loadCurrent() {
  if (activeController) activeController.abort();
  activeController = new AbortController();
  if (level === 'basic') return loadBasic();
  if (level === 'medium') return loadMedium();
  return loadAdvanced();
}
function switchLevel(next) {
  level = next;
  tabs.forEach(tab => tab.classList.toggle('active', tab.dataset.level === level));
  title.textContent = config[level][0];
  description.textContent = config[level][1];
  controls.replaceChildren();
  loadCurrent();
}
tabs.forEach(tab => tab.addEventListener('click', () => switchLevel(tab.dataset.level)));
reload.addEventListener('click', () => {
  if (level === 'medium') cachedPosts = [];
  loadCurrent();
});
loadCurrent();
