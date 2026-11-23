/* Pure squad constraints and descriptive baseline ranking. No forecasting model. */
(function (root) {
  const POSITIONS = {GK: 2, DEF: 5, MID: 5, FWD: 3};
  const moneyUnits = value => Math.round(Number(value) * 10);
  const valueScore = player => player.recent_points / player.price;
  function issues(squad, byId, complete = true) {
    const errors = [], ids = squad.filter(s => s.element).map(s => String(s.element));
    if (new Set(ids).size !== ids.length) errors.push('A player appears more than once.');
    const clubs = {}, positions = {};
    for (const slot of squad) {
      if (!slot.element) continue;
      const p = byId.get(String(slot.element));
      if (!p) { errors.push('A player is not in this season’s catalogue.'); continue; }
      if (slot.position !== p.position) errors.push('A player is in the wrong position.');
      positions[p.position] = (positions[p.position] || 0) + 1;
      clubs[p.team] = (clubs[p.team] || 0) + 1;
      const selling = Number(slot.selling_price_millions);
      if (!Number.isFinite(selling) || selling <= 0 || Math.abs(selling * 10 - Math.round(selling * 10)) > 1e-7)
        errors.push('Selling prices must be positive, in steps of £0.1m.');
    }
    if (Object.values(clubs).some(n => n > 3)) errors.push('A squad can contain at most three players from one club.');
    if (complete && (ids.length !== 15 || Object.entries(POSITIONS).some(([p, n]) => positions[p] !== n)))
      errors.push('Complete the squad with 2 GK, 5 DEF, 5 MID and 3 FWD.');
    return [...new Set(errors)];
  }
  function candidates(players, squad, outgoing, bank, includeLow, ranking) {
    if (!outgoing || !outgoing.element || !Number.isFinite(bank) || bank < 0) return [];
    const owned = new Set(squad.filter(s => s.element).map(s => String(s.element)));
    const clubs = {};
    for (const slot of squad) if (slot.element && slot !== outgoing) clubs[slot.team] = (clubs[slot.team] || 0) + 1;
    const budget = moneyUnits(outgoing.selling_price_millions) + moneyUnits(bank);
    return players.filter(p => p.position === outgoing.position && !owned.has(p.id) &&
      moneyUnits(p.price) <= budget && (clubs[p.team] || 0) < 3 && (includeLow || !p.low_evidence))
      .sort((a, b) => (ranking === 'points' ? b.recent_points - a.recent_points : valueScore(b) - valueScore(a)) ||
        b.minutes - a.minutes || a.name.localeCompare(b.name));
  }
  function parseCSV(text) {
    const rows = []; let row = [], field = '', quoted = false;
    text = text.replace(/^\uFEFF/, '');
    for (let i = 0; i < text.length; i++) {
      const c = text[i];
      if (c === '"') { if (quoted && text[i + 1] === '"') { field += '"'; i++; } else quoted = !quoted; }
      else if (c === ',' && !quoted) { row.push(field); field = ''; }
      else if ((c === '\n' || c === '\r') && !quoted) {
        if (c === '\r' && text[i + 1] === '\n') i++;
        row.push(field); if (row.some(Boolean)) rows.push(row); row = []; field = '';
      } else field += c;
    }
    if (quoted) throw new Error('CSV contains an unclosed quoted field.');
    row.push(field); if (row.some(Boolean)) rows.push(row);
    const header = rows.shift();
    const required = ['element', 'name', 'position', 'team', 'selling_price_millions'];
    if (!header || header.join(',') !== required.join(',')) throw new Error('Use the example squad CSV column format.');
    return rows.map(cells => {
      if (cells.length !== required.length) throw new Error('A CSV row has the wrong number of columns.');
      return Object.fromEntries(required.map((key, i) => [key, cells[i]]));
    });
  }
  const api = {POSITIONS, moneyUnits, valueScore, issues, candidates, parseCSV};
  if (typeof module !== 'undefined') module.exports = api;
  else root.DemoLogic = api;
})(typeof globalThis !== 'undefined' ? globalThis : this);
