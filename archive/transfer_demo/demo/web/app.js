/* The UI uses recent ACTUAL points only. Forecast estimates are not fabricated. */
'use strict';
const $ = id => document.getElementById(id);
const L = window.DemoLogic;
const storageKey = 'touchline-demo-2025_26-gw20-v1';
const esc = value => String(value).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const money = value => `£${Number(value).toFixed(1)}m`;
const signed = value => `${value > 0 ? '+' : ''}${Number(value).toFixed(1)}`;
let data, byId, state, editing = null, editorChoice = null;
const clubCodes = {'Arsenal':'ARS','Aston Villa':'AVL','Bournemouth':'BOU','Brentford':'BRE','Brighton':'BHA','Burnley':'BUR','Chelsea':'CHE','Crystal Palace':'CRY','Everton':'EVE','Fulham':'FUL','Leeds':'LEE','Liverpool':'LIV','Man City':'MCI','Man Utd':'MUN','Newcastle':'NEW',"Nott'm Forest":'NFO','Nottingham Forest':'NFO','Spurs':'TOT','Sunderland':'SUN','West Ham':'WHU','Wolves':'WOL'};
const clubColors = {'Arsenal':'#df485a','Aston Villa':'#95576d','Bournemouth':'#d9515e','Brentford':'#d9666e','Brighton':'#6595cf','Burnley':'#a3737e','Chelsea':'#6484ca','Crystal Palace':'#6387c0','Everton':'#667bc0','Fulham':'#dadde4','Leeds':'#e3d9b0','Liverpool':'#d65e6b','Man City':'#86b9cb','Man Utd':'#d86566','Newcastle':'#7d8792','Spurs':'#d9dce7','Sunderland':'#d77376','West Ham':'#956578','Wolves':'#d6ae58'};
const code = club => clubCodes[club] || club.slice(0,3).toUpperCase();
function shortName(player) {
  const known = {"Francisco Evanilson de Lima Barbosa":"Evanilson", "Igor Thiago Nascimento Rodrigues":"Igor Thiago", "João Pedro Junqueira de Jesus":"João Pedro", "Carlos Henrique Casimiro":"Casemiro"};
  return known[player.name] || player.name.split(' ').slice(-1)[0];
}
function shirt(player) {
  const fill = clubColors[player.team] || '#9386b8';
  return `<svg class="shirt" viewBox="0 0 44 45" aria-hidden="true"><path fill="${fill}" stroke="#ffffffa0" stroke-width="1" d="M13 4 5 10 1 20 9 24 12 18 12 42 32 42 32 18 35 24 43 20 39 10 31 4 26 2Q22 9 18 2Z"/><path fill="none" stroke="#ffffff80" stroke-width="2" d="M18 3Q22 9 26 3"/><text x="22" y="27" text-anchor="middle" font-size="8" font-family="sans-serif" font-weight="700" fill="#ffffff">${esc(code(player.team))}</text></svg>`;
}
function notice(message) { $('toast').textContent = message; $('toast').classList.add('show'); }
function save() {
  try { localStorage.setItem(storageKey, JSON.stringify({squad:state.squad, bank:state.bank})); }
  catch { /* The page still works when browser storage is unavailable. */ }
}
function outgoing() { return state.squad[state.selected]; }
function playerFor(slot) { return slot?.element ? byId.get(String(slot.element)) : null; }
function pool(slot = outgoing()) {
  return L.candidates(data.players, state.squad, slot, state.bank, state.includeLow, state.ranking);
}
function validateImported(rows, complete = true) {
  const errors = L.issues(rows, byId, complete);
  for (const slot of rows) {
    const p = playerFor(slot);
    if (p && ['name','position','team'].some(k => slot[k] !== p[k])) errors.push('Player identity does not match this season.');
  }
  if (errors.length) throw new Error([...new Set(errors)].join(' '));
  return rows.map(s => ({...s, element:s.element ? String(s.element) : null, selling_price_millions:Number(s.selling_price_millions)}));
}
function normalizeOrder(rows) {
  return Object.keys(L.POSITIONS).flatMap(pos => rows.filter(s => s.position === pos));
}
function renderPitch() {
  let index = 0;
  $('pitch-players').innerHTML = Object.entries(L.POSITIONS).map(([position, count]) => {
    const cards = Array.from({length:count}, () => {
      const i = index++, slot = state.squad[i], p = playerFor(slot);
      return `<button class="pitch-player ${i === state.selected ? 'selected':''}" data-slot="${i}" aria-label="${p ? esc(p.name) : `Empty ${position} slot`}" aria-pressed="${i === state.selected}" title="${p ? esc(p.name) : 'Choose player'} — double-click to edit">${p ? shirt(p) : '<span class="empty-shirt">＋</span>'}<span class="player-name">${p ? esc(shortName(p)) : 'Add player'}</span><span class="player-price">${p ? `${esc(code(p.team))} · ${money(slot.selling_price_millions)}` : position}</span></button>`;
    }).join('');
    const label = {GK:'GOALKEEPERS',DEF:'DEFENDERS',MID:'MIDFIELDERS',FWD:'FORWARDS'}[position];
    return `<div class="position-row"><span class="row-label">${label}</span><div class="player-row">${cards}</div></div>`;
  }).join('');
  $('pitch-players').querySelectorAll('[data-slot]').forEach(button => {
    button.onclick = () => {
      state.selected = Number(button.dataset.slot); state.mode = 'player';
      if (!outgoing().element) openEditor(state.selected);
      render();
    };
    button.ondblclick = () => openEditor(Number(button.dataset.slot));
  });
}
function render() {
  const complete = state.squad.filter(s => s.element).length;
  const value = state.squad.reduce((sum,s) => sum + (s.element ? Number(s.selling_price_millions) : 0), 0);
  $('squad-value').textContent = money(value);
  $('bank').style.width = `${Math.max(3, state.bank.toFixed(1).length)}ch`;
  $('squad-count').innerHTML = `${complete}<small> / 15</small>`;
  const errors = L.issues(state.squad, byId);
  $('squad-health').textContent = errors.length ? errors[0] : 'Positions and club limits checked';
  renderPitch();
  document.querySelectorAll('[data-mode]').forEach(b => { b.classList.toggle('active', b.dataset.mode === state.mode); b.setAttribute('aria-pressed', String(b.dataset.mode === state.mode)); });
  const slot = outgoing(), p = playerFor(slot);
  if (p) $('position').value = p.position;
  $('position').disabled = state.mode !== 'position';
  $('outgoing').innerHTML = p ? `<div class="outgoing-card"><div class="club-avatar">${esc(code(p.team))}</div><div class="outgoing-copy"><span class="tiny-label">${state.mode === 'squad' ? 'CURRENT SELECTION' : 'EXPLORING A REPLACEMENT FOR'}</span><strong>${esc(p.name)}</strong><button class="edit-player" id="edit-selected" aria-label="Edit selected player">✎</button><small>${esc(p.position)} · Selling at ${money(slot.selling_price_millions)}</small></div><div class="budget-value"><strong>${money(Number(slot.selling_price_millions) + state.bank)}</strong><small>available to spend</small></div></div>` : '<div class="empty-state">Choose a player on the pitch to fill a squad slot.</div>';
  if ($('edit-selected')) $('edit-selected').onclick = () => openEditor(state.selected);
  if (state.mode === 'squad') renderReview();
  else {
    const options = pool();
    $('results-label').textContent = 'Affordable alternatives';
    $('pool-size').textContent = `${options.length} eligible`;
    $('candidates').innerHTML = options.length ? options.slice(0,3).map((candidate,i) => candidateCard(candidate, i, slot)).join('') : `<div class="empty-state">${p ? 'No alternatives meet these constraints. Try changing the bank balance or including low-evidence players.' : 'Add or select a squad player to see alternatives.'}</div>`;
  }
  $('candidates').querySelectorAll('[data-compare]').forEach(b => b.onclick = () => showComparison(b.dataset.compare, Number(b.dataset.outgoing)));
  save();
}
function candidateCard(p, rank, slot, prefix = '') {
  const old = playerFor(slot), delta = old ? p.recent_points - old.recent_points : 0;
  const slotIndex = state.squad.indexOf(slot);
  const metric = state.ranking === 'value' ? L.valueScore(p).toFixed(1) : p.recent_points;
  return `<article class="candidate">${prefix ? `<div class="review-outgoing">${esc(prefix)}</div>` : ''}<div class="candidate-main"><span class="rank">0${rank+1}</span><div class="club-avatar">${esc(code(p.team))}</div><div class="candidate-copy"><strong class="candidate-name">${esc(p.name)}</strong><div class="candidate-meta">${esc(p.position)} · ${money(p.price)} · ${p.minutes} recent min${p.low_evidence ? '<span class="tag">Low evidence</span>' : ''}</div></div><div class="candidate-value">${metric}<small>${state.ranking === 'value' ? 'recent pts / £m' : 'recent points'}</small></div></div><div class="candidate-bottom"><span>${p.recent_points} recent pts <span class="${delta >= 0 ? 'positive':'negative'}">(${signed(delta)} vs outgoing)</span></span><button data-compare="${esc(p.id)}" data-outgoing="${slotIndex}">Compare <span>↗</span></button></div></article>`;
}
function renderReview() {
  const options = state.squad.filter(s => s.element).map(slot => {
    const candidate = pool(slot)[0], old = playerFor(slot);
    return candidate ? {slot, candidate, difference:state.ranking === 'value' ? L.valueScore(candidate) - L.valueScore(old) : candidate.recent_points - old.recent_points} : null;
  }).filter(Boolean).sort((a,b) => b.difference - a.difference).slice(0,3);
  $('results-label').textContent = 'Individual comparisons to explore';
  $('pool-size').textContent = 'Assessed separately';
  $('candidates').innerHTML = options.length ? options.map((item,i) => candidateCard(item.candidate, i, item.slot, `Explore alternatives to ${playerFor(item.slot).name}`)).join('') : '<div class="empty-state">Fill the squad and adjust the budget to explore comparisons.</div>';
}
function fixturesFor(p) {
  const start = data.scenario.decision_gameweek;
  return Array.from({length:data.scenario.horizon_gameweeks}, (_,i) => {
    const gw = start + i;
    const fixtures = data.fixtures.filter(f => Number(f.GW) === gw && (f.home_team === p.team || f.away_team === p.team));
    return `GW${gw}: ${fixtures.length ? fixtures.map(f => f.home_team === p.team ? `${code(f.away_team)} (H)` : `${code(f.home_team)} (A)`).join(' + ') : 'Blank'}`;
  });
}
function showComparison(id, slotIndex) {
  const p = byId.get(String(id)), slot = state.squad[slotIndex], old = playerFor(slot);
  if (!old || !p) return;
  const stats = item => `<div class="compare-stat">Recent actual points <strong>${item.recent_points}</strong></div><div class="compare-stat">Points / purchase £m <strong>${L.valueScore(item).toFixed(1)}</strong></div><div class="compare-stat">Recent minutes <strong>${item.minutes}</strong></div><div class="compare-stat">Recent xG / xA <strong>${item.recent_xg.toFixed(2)} / ${item.recent_xa.toFixed(2)}</strong></div>`;
  $('details-title').textContent = 'The comparison is yours';
  $('details-body').innerHTML = `<p class="small-note">Historical actuals over GW${data.scenario.decision_gameweek - data.scenario.recent_gameweeks}–${data.scenario.decision_gameweek - 1}. These are not future-point estimates.</p><div class="compare-grid"><div><span class="tiny-label">YOUR PLAYER · SELL ${money(slot.selling_price_millions)}</span><h3>${esc(old.name)}</h3>${stats(old)}</div><div><span class="tiny-label">ALTERNATIVE · BUY ${money(p.price)}</span><h3>${esc(p.name)}</h3>${stats(p)}</div></div><p class="field-label">RECORDED UPCOMING FIXTURES · ${esc(code(p.team))}</p><div class="fixture-pills">${fixturesFor(p).map(f => `<span>${esc(f)}</span>`).join('')}</div><p class="small-note">${p.low_evidence ? 'Limited recent minutes: treat this comparison cautiously. ' : ''}${p.price_is_stale === 'true' ? `Price is from GW${p.price_gameweek}, earlier than the last completed gameweek. ` : ''}The calendar reflects realised historical fixtures. Injury availability and deadline-time schedule knowledge are not established.</p><button class="button button-purple full-width" id="try-player">Try in demo squad · bank after ${money((L.moneyUnits(state.bank) + L.moneyUnits(slot.selling_price_millions) - L.moneyUnits(p.price)) / 10)}</button><p class="small-note">A reversible browser-only edit. This does not recommend or execute a real transfer.</p>`;
  $('try-player').onclick = () => {
    if (!pool(slot).some(candidate => candidate.id === p.id)) { notice('This player no longer meets the current constraints.'); return; }
    state.bank = (L.moneyUnits(state.bank) + L.moneyUnits(slot.selling_price_millions) - L.moneyUnits(p.price)) / 10;
    state.squad[slotIndex] = {element:p.id, name:p.name, position:p.position, team:p.team, selling_price_millions:p.price};
    state.selected = slotIndex; $('bank').value = state.bank.toFixed(1);
    $('details').close(); render(); notice('Demo squad updated. Reload the example at any time to reset.');
  };
  $('details').showModal();
}
function openEditor(index) {
  editing = index; editorChoice = state.squad[index].element;
  $('player-search').value = ''; $('editor-error').textContent = '';
  $('selling-price').value = state.squad[index].selling_price_millions || '';
  $('editor-position').textContent = `Choose a ${state.squad[index].position} from the saved season. Other squad players are excluded.`;
  searchPlayers(); $('editor').showModal(); $('player-search').focus();
}
function searchPlayers() {
  if (editing === null) return;
  const position = state.squad[editing].position, query = $('player-search').value.toLocaleLowerCase();
  const owned = new Set(state.squad.filter((s,i) => i !== editing && s.element).map(s => s.element));
  const players = data.players.filter(p => p.position === position && !owned.has(p.id) && `${p.name} ${p.team}`.toLocaleLowerCase().includes(query)).sort((a,b) => a.name.localeCompare(b.name));
  $('player-search-results').innerHTML = players.length ? players.slice(0,60).map(p => `<button type="button" class="search-result ${editorChoice === p.id ? 'chosen':''}" data-choice="${esc(p.id)}"><span class="club-avatar">${esc(code(p.team))}</span><span><strong>${esc(p.name)}</strong><small>${esc(p.team)} · ${p.minutes} recent minutes</small></span><span class="result-price">${money(p.price)}</span></button>`).join('') : '<p class="loading">No matching players in this season.</p>';
  $('player-search-results').querySelectorAll('[data-choice]').forEach(b => b.onclick = () => { editorChoice = b.dataset.choice; $('selling-price').value = byId.get(editorChoice).price.toFixed(1); searchPlayers(); });
}
function saveSlot() {
  const p = byId.get(String(editorChoice));
  if (!p) { $('editor-error').textContent = 'Choose a player first.'; return; }
  const selling = Number($('selling-price').value);
  const slot = {element:p.id, name:p.name, position:p.position, team:p.team, selling_price_millions:selling};
  const proposed = state.squad.map((s,i) => i === editing ? slot : s);
  const errors = L.issues(proposed, byId, false);
  if (errors.length) { $('editor-error').textContent = errors.join(' '); return; }
  state.squad = proposed; state.selected = editing; state.mode = 'player';
  $('editor').close(); render(); notice('Squad slot saved. Bank balance is unchanged by manual squad entry.');
}
function loadExample() {
  state.squad = normalizeOrder(data.squad.map(s => ({...s, element:String(s.element), selling_price_millions:Number(s.selling_price_millions)})));
  state.bank = data.scenario.bank_millions;
  state.selected = state.squad.findIndex(s => s.position === 'MID');
  state.mode = 'player'; $('bank').value = state.bank.toFixed(1); render();
}
async function init() {
  try {
    const response = await fetch('/api/demo');
    if (!response.ok) throw new Error('The local data service did not respond.');
    data = await response.json(); byId = new Map(data.players.map(p => [p.id,p]));
    state = {squad:[], bank:data.scenario.bank_millions, selected:0, mode:'player', ranking:'value', includeLow:false};
    $('season-label').textContent = `${data.scenario.season.replace('_','/')} · Before GW${data.scenario.decision_gameweek}`;
    $('method-source').textContent = `${data.scenario.source_csv}. Player history ends at GW${data.scenario.decision_gameweek - 1}. No API, account or runtime language model is used.`;
    let cachedText = null;
    try { cachedText = localStorage.getItem(storageKey); } catch { /* Optional persistence. */ }
    loadExample();
    try {
      const cached = JSON.parse(cachedText);
      if (cached) {
        if (!Array.isArray(cached.squad) || cached.squad.length !== 15 ||
            Object.entries(L.POSITIONS).some(([pos,n]) => cached.squad.filter(s => s.position === pos).length !== n))
          throw new Error('Invalid stored squad slots');
        state.squad = normalizeOrder(validateImported(cached.squad, false));
        if (!Number.isFinite(cached.bank) || cached.bank < 0 || Math.abs(cached.bank * 10 - Math.round(cached.bank * 10)) > 1e-7) throw new Error('Invalid cached bank');
        state.bank = cached.bank; $('bank').value = state.bank.toFixed(1); render();
      }
    } catch { notice('Using the saved example. Browser-saved data was unavailable or incompatible.'); }
    $('load-example').onclick = () => { loadExample(); notice('Fictional example restored. All prices belong to this historical scenario.'); };
    $('clear-squad').onclick = () => {
      state.squad = Object.entries(L.POSITIONS).flatMap(([position,n]) => Array.from({length:n}, () => ({element:null, position, selling_price_millions:0})));
      state.selected = 0; state.mode = 'player'; render(); notice('Choose each empty slot to enter your squad. You can reload the example at any time.');
    };
    $('bank').onchange = () => {
      const value = Number($('bank').value);
      if (!Number.isFinite(value) || value < 0 || Math.abs(value*10 - Math.round(value*10)) > 1e-7) { $('bank').value = state.bank.toFixed(1); notice('Enter a non-negative bank balance in steps of £0.1m.'); return; }
      state.bank = value; render();
    };
    document.querySelectorAll('[data-mode]').forEach(b => b.onclick = () => { state.mode = b.dataset.mode; render(); });
    $('position').onchange = () => { const index = state.squad.findIndex(s => s.position === $('position').value); if (index >= 0) state.selected = index; render(); };
    $('ranking').onchange = () => { state.ranking = $('ranking').value; render(); };
    $('include-low').onchange = () => { state.includeLow = $('include-low').checked; render(); };
    $('nav-squad').onclick = () => { state.mode = 'player'; render(); $('nav-squad').classList.add('active'); $('nav-players').classList.remove('active'); };
    $('nav-players').onclick = () => { state.mode = 'position'; render(); $('nav-players').classList.add('active'); $('nav-squad').classList.remove('active'); $('position').focus(); };
    $('nav-method').onclick = $('about-data').onclick = () => $('method').showModal();
    $('player-search').oninput = searchPlayers; $('save-slot').onclick = saveSlot;
    $('import-button').onclick = () => $('csv-upload').click();
    $('csv-upload').onchange = async () => {
      try {
        const file = $('csv-upload').files[0]; if (!file) return;
        if (file.size > 100000) throw new Error('Use a squad CSV smaller than 100 KB.');
        state.squad = normalizeOrder(validateImported(L.parseCSV(await file.text())));
        state.selected = state.squad.findIndex(s => s.position === 'MID'); render(); notice('Squad imported locally. Check selling prices and bank before comparing.');
      } catch (error) { notice(`Import not applied: ${error.message}`); }
      $('csv-upload').value = '';
    };
    $('download-squad').onclick = () => {
      const errors = L.issues(state.squad, byId); if (errors.length) { notice(errors.join(' ')); return; }
      const fields = ['element','name','position','team','selling_price_millions'];
      const quote = value => `"${String(value).replace(/"/g,'""')}"`;
      const csv = [fields.join(','), ...state.squad.map(s => fields.map(k => quote(s[k])).join(','))].join('\n');
      const url = URL.createObjectURL(new Blob([csv], {type:'text/csv;charset=utf-8'}));
      const link = document.createElement('a'); link.href = url; link.download = 'touchline-demo-squad.csv'; link.click(); setTimeout(() => URL.revokeObjectURL(url), 1000);
    };
  } catch (error) { notice(`${error.message} Start the demo with Python: demo/serve_demo.py.`); $('candidates').innerHTML = '<div class="empty-state">Saved demo data could not be loaded. Check the local server output.</div>'; }
}
init();
