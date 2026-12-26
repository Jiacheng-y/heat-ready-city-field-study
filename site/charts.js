const css = n => getComputedStyle(document.documentElement).getPropertyValue(n).trim();
const tip = d3.select('#tip');
const hover = (sel, html) => sel.on('pointerenter pointermove', (e, d) => {
  tip.html(html(d)).style('opacity', 1);
  const b = tip.node().getBoundingClientRect();
  tip.style('left', Math.max(8, Math.min(e.clientX + 14, innerWidth - b.width - 8)) + 'px').style('top', (e.clientY + 18 + b.height > innerHeight ? e.clientY - b.height - 12 : e.clientY + 18) + 'px');
}).on('pointerleave', () => tip.style('opacity', 0));
function svg(id, w, h, label) { const el = d3.select(id); el.selectAll('svg').remove(); return el.insert('svg', 'details').attr('viewBox', `0 0 ${w} ${h}`).attr('role', 'img').attr('aria-label', label); }
function table(id, head, rows) {
  if (d3.select(id).select('details').size()) return;
  const d = d3.select(id).append('details'); d.append('summary').text('Show data as a table');
  const t = d.append('div').attr('class', 'scroll').append('table');
  t.append('tr').selectAll('th').data(head).join('th').text(x => x);
  t.selectAll('tr.r').data(rows).join('tr').attr('class', 'r').selectAll('td').data(r => r).join('td').text(x => x ?? 'not published');
}
const width = id => Math.max(300, Math.min(1040, document.querySelector(id).clientWidth));
const ramp = (a, b) => d3.scaleLinear().domain([a, (a + b) / 2, b]).range([css('--lo'), css('--hot'), css('--hi')]).interpolate(d3.interpolateLab);
const f1 = d3.format('.1f'), f0 = d3.format(',.0f');

function bars(id, rows, { fmt = f1, lab = 190, max, unit = '', label, color = '--hot', ci = false, head }) {
  if (!document.querySelector(id)) return;
  const w = width(id), rh = 34, l = Math.min(lab, w * .47), s = svg(id, w, rows.length * rh + 4, label);
  const x = d3.scaleLinear([0, max || d3.max(rows, r => ci ? r.hi : r.v)], [0, w - l - 62]);
  const g = s.selectAll('g').data(rows).join('g').attr('transform', (d, i) => `translate(0,${i * rh})`);
  g.append('text').attr('x', l - 10).attr('y', 21).attr('text-anchor', 'end').style('fill', css('--ink')).text(d => d.k);
  g.append('path').attr('fill', d => css(d.c || color)).attr('d', d => { const b = x(d.v), r = Math.min(4, b); return `M${l},7h${b - r}q${r},0 ${r},${r}v${18 - 2 * r}q0,${r} ${-r},${r}h${-(b - r)}z`; });
  if (ci) g.append('line').attr('x1', d => l + x(d.lo)).attr('x2', d => l + x(d.hi)).attr('y1', 16).attr('y2', 16).attr('stroke', css('--ink')).attr('stroke-width', 1.2);
  g.append('text').attr('class', 'k').attr('x', d => l + x(ci ? d.hi : d.v) + 7).attr('y', 21).text(d => fmt(d.v) + unit);
  g.append('rect').attr('width', w).attr('height', rh).attr('fill', 'transparent');
  hover(g, d => `<b>${d.k}</b><br>${fmt(d.v)}${unit}${d.t ? '<br>' + d.t : ''}`);
  table(id, head, rows.map(r => [r.k, fmt(r.v) + unit]));
}

function draw(D) {
  // summer nights
  if (document.querySelector('#c-temp')) { const id = '#c-temp', w = width(id), h = w < 600 ? 290 : 380, m = { l: 34, r: w < 600 ? 88 : 150, t: 12, b: 26 }, s = svg(id, w, h, 'Line chart: Phoenix summer nights rose from about 74 to 85 degrees since the 1950s, Casa Grande from about 69 to 75');
    const x = d3.scaleLinear([1948, 2025], [m.l, w - m.r]), y = d3.scaleLinear([64, 88], [h - m.b, m.t]);
    s.append('g').attr('class', 'grid').selectAll('line').data(y.ticks(6)).join('line').attr('x1', m.l).attr('x2', w - m.r).attr('y1', y).attr('y2', y);
    s.append('g').selectAll('text').data(y.ticks(6)).join('text').attr('x', m.l - 8).attr('y', d => y(d) + 4).attr('text-anchor', 'end').text(d => d);
    s.append('g').selectAll('text').data(w < 600 ? [1950, 1980, 2010] : [1950, 1960, 1970, 1980, 1990, 2000, 2010, 2020]).join('text').attr('x', x).attr('y', h - 6).attr('text-anchor', 'middle').text(d => d);
    for (const [k, c, n] of [['pn', '--hot', 'Phoenix'], ['cn', '--cool', 'Casa Grande']]) {
      s.append('path').datum(D.temp).attr('fill', 'none').attr('stroke', css(c)).attr('stroke-width', 2).attr('d', d3.line().x(d => x(d.y)).y(d => y(d[k])));
      const e = D.temp.at(-1); s.append('circle').attr('cx', x(e.y)).attr('cy', y(e[k])).attr('r', 4).attr('fill', css(c));
      s.append('text').attr('class', 'k').attr('x', x(e.y) + 10).attr('y', y(e[k]) - 2).text(n); s.append('text').attr('x', x(e.y) + 10).attr('y', y(e[k]) + 14).text(f1(e[k]) + '°F'); }
    const c = s.append('line').attr('y1', m.t).attr('y2', h - m.b).attr('stroke', css('--mute')).style('opacity', 0);
    s.append('rect').attr('x', m.l).attr('width', w - m.l - m.r).attr('height', h).attr('fill', 'transparent').on('pointermove', e => {
      const yr = x.invert(d3.pointer(e)[0]), d = d3.least(D.temp, t => Math.abs(t.y - yr)); c.attr('x1', x(d.y)).attr('x2', x(d.y)).style('opacity', 1);
      tip.html(`<b>${d.y}</b><br>Phoenix ${f1(d.pn)}°F<br>Casa Grande ${f1(d.cn)}°F`).style('opacity', 1).style('left', Math.min(e.clientX + 14, innerWidth - 190) + 'px').style('top', e.clientY + 18 + 'px');
    }).on('pointerleave', () => { tip.style('opacity', 0); c.style('opacity', 0); });
    table(id, ['Year', 'Phoenix night', 'Casa Grande night', 'Phoenix day', 'Casa Grande day'], D.temp.map(d => [d.y, f1(d.pn), f1(d.cn), f1(d.pd), f1(d.cd)])); }
  // hour by month
  if (document.querySelector('#c-hour')) { const id = '#c-hour', w = width(id), l = 34, cw = (w - l) / 24, ch = w < 600 ? 20 : 25, M = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split(' '), s = svg(id, w, ch * 12 + 24, 'Heatmap of average temperature by hour and month. July and August afternoons and evenings are hottest');
    const all = D.hourly.flat(), c = ramp(d3.min(all), d3.max(all)), hr = h => h === 0 ? '12 am' : h < 12 ? h + ' am' : h === 12 ? '12 pm' : h - 12 + ' pm';
    d3.select('#hl').text(Math.round(d3.min(all)) + '°F'); d3.select('#hh').text(Math.round(d3.max(all)) + '°F');
    const cells = D.hourly.flatMap((r, i) => r.map((v, h) => ({ i, h, v })));
    hover(s.selectAll('rect').data(cells).join('rect').attr('x', d => l + d.h * cw).attr('y', d => d.i * ch).attr('width', cw - 1.5).attr('height', ch - 1.5).attr('rx', 2).attr('fill', d => c(d.v)), d => `<b>${M[d.i]}, ${hr(d.h)}</b><br>${f1(d.v)}°F on average`);
    s.selectAll('text.m').data(M).join('text').attr('x', 0).attr('y', (d, i) => i * ch + ch / 2 + 4).text(d => d);
    s.selectAll('text.h').data([0, 6, 12, 18]).join('text').attr('x', d => l + d * cw).attr('y', ch * 12 + 18).text(hr);
    table(id, ['Month', ...d3.range(24).map(hr)], D.hourly.map((r, i) => [M[i], ...r])); }
  // map
  if (document.querySelector('#c-map')) {
  const metrics = [['lst_day', 'Ground temperature, 11 am', v => f1(v) + '°F'], ['lst_night', 'Ground temperature, 1:30 am', v => f1(v) + '°F'], ['median_income', 'Median household income', v => '$' + f0(v)], ['hispanic_pct', 'Hispanic or Latino residents', v => f0(v) + '%'], ['no_vehicle_hh_pct', 'Households with no vehicle', v => f1(v) + '%'], ['ndvi', 'Greenness (NDVI)', v => d3.format('.2f')(v)]];
  const sel = d3.select('#metric'); if (!sel.selectAll('option').size()) sel.selectAll('option').data(metrics).join('option').attr('value', d => d[0]).text(d => d[1]);
  const map = () => { const id = '#c-map', w = width(id), k = Math.cos(33.5 * Math.PI / 180), X = [-112.75, -111.55], Y = [33.1, 33.95], sc = w / ((X[1] - X[0]) * k), h = (Y[1] - Y[0]) * sc;
    const [key, name, fmt] = metrics.find(m => m[0] === sel.property('value')), F = D.geo.features, ext = d3.extent(F, f => f.properties[key]), c = ramp(...ext), s = svg(id, w, h, name + ' by census area').style('overflow', 'hidden');
    d3.select('#ml').text(fmt(ext[0])); d3.select('#mh').text(fmt(ext[1]));
    const P = p => ((p[0] - X[0]) * k * sc).toFixed(1) + ',' + ((Y[1] - p[1]) * sc).toFixed(1);
    hover(s.selectAll('path').data(F).join('path').attr('fill-rule', 'evenodd').attr('d', f => f.geometry.coordinates.flat().map(r => 'M' + r.map(P).join('L') + 'Z').join('')).attr('fill', f => f.properties[key] == null ? css('--panel') : c(f.properties[key])).attr('stroke', css('--bg')).attr('stroke-width', 1.5),
      f => { const p = f.properties; return `<b>${p.name}</b><br>${f1(p.lst_day)}°F by day, ${f1(p.lst_night)}°F at night<br>$${f0(p.median_income)} median income<br>${f1(p.no_vehicle_hh_pct)}% of homes with no vehicle`; });
    table(id, ['Area', ...metrics.map(m => m[1])], d3.sort(F, f => -f.properties.lst_day).map(f => [f.properties.name, ...metrics.map(m => m[2](f.properties[m[0]]))])); };
  sel.on('change', map); map();
  const a = D.people.groups.hottest7, b = D.people.groups.coolest7;
  d3.select('#t-groups').html('<tr><th></th><th class="n">Hottest</th><th class="n">Coolest</th></tr>' + [['Ground at 11 am', 'lst_day', v => f1(v) + '°F'], ['Median income', 'median_income', v => '$' + f0(v)], ['In poverty', 'poverty_pct', v => f1(v) + '%'], ['Hispanic or Latino', 'hispanic_pct', v => f0(v) + '%'], ['No vehicle', 'no_vehicle_hh_pct', v => f1(v) + '%'], ['Commute by transit', 'transit_pct', v => f1(v) + '%'], ['Work from home', 'wfh_pct', v => f0(v) + '%'], ['Residents', 'population', f0]].map(([n, k, f]) => `<tr><td>${n}</td><td class="n">${f(a[k])}</td><td class="n">${f(b[k])}</td></tr>`).join(''));
  bars('#c-death', [['American Indian or Alaska Native', 35, 20], ['Black', 17, 42], ['White', 8.3, 198], ['Hispanic or Latino', 6.3, 89], ['Asian or Pacific Islander', 3.8, 8], ['All residents', 7.9, 358, '--mute']].map(([k, v, n, c]) => ({ k, v, c, t: n + ' deaths' })), { lab: 240, label: 'Bar chart of heat death rates by race and ethnicity', head: ['Group', 'Deaths per 100,000'] });
  }
  // monthly boardings
  if (document.querySelector('#c-month')) { const id = '#c-month', w = width(id), h = 270, M = 'JFMAMJJASOND', s = svg(id, w, h, 'Column chart: daily boardings peak in April near 152 thousand and fall to 105 thousand in July');
    const v = D.people.boardings_2025_by_month.map((n, i) => ({ i, n, v: n / new Date(2025, i + 1, 0).getDate() / 1000 })), y = d3.scaleLinear([0, 160], [h - 24, 18]), bw = w / 12;
    const g = s.selectAll('g').data(v).join('g'); g.append('path').attr('fill', d => css(d.i > 4 && d.i < 8 ? '--hot' : '--mute')).attr('d', d => { const x = d.i * bw + 2, W = Math.min(bw - 4, 30), t = y(d.v); return `M${x},${h - 24}V${t + 4}q0,-4 4,-4h${W - 8}q4,0 4,4V${h - 24}z`; });
    g.append('text').attr('x', d => d.i * bw + 2 + Math.min(bw - 4, 30) / 2).attr('y', h - 6).attr('text-anchor', 'middle').text(d => M[d.i]);
    g.filter(d => d.i === 3 || d.i === 6).append('text').attr('class', 'k').attr('x', d => d.i * bw + 2 + Math.min(bw - 4, 30) / 2).attr('y', d => y(d.v) - 6).attr('text-anchor', 'middle').text(d => f0(d.v));
    hover(g, d => `<b>${d3.timeFormat('%B')(new Date(2025, d.i))}</b><br>${f0(d.v * 1000)} boardings a day<br>${f0(d.n)} in the month`);
    table(id, ['Month', 'Boardings', 'Per day'], v.map(d => [d3.timeFormat('%B')(new Date(2025, d.i)), f0(d.n), f0(d.v * 1000)])); }
  // dip strip
  if (document.querySelector('#c-dip')) { const id = '#c-dip', w = width(id), h = 270, x = d3.scaleLinear([-20, 10], [14, w - 14]), s = svg(id, w, h, 'Dot plot: Phoenix had the largest summer dip, minus 18 percent, against a median of minus 5 percent'), short = c => c.split(/--|,/)[0];
    const n = D.dip.map(d => ({ ...d, x: x(Math.min(d.v, 10)), y: 135 })); const sim = d3.forceSimulation(n).force('x', d3.forceX(d => x(Math.min(d.v, 10))).strength(1)).force('y', d3.forceY(135).strength(.08)).force('c', d3.forceCollide(7.5)).stop(); for (let i = 0; i < 160; i++) sim.tick();
    s.append('g').attr('class', 'grid').selectAll('line').data([-20, -10, 0, 10]).join('line').attr('x1', x).attr('x2', x).attr('y1', 30).attr('y2', h - 28);
    s.selectAll('text.t').data([-20, -10, 0, 10]).join('text').attr('x', x).attr('y', h - 8).attr('text-anchor', (d, i) => i === 0 ? 'start' : i === 3 ? 'end' : 'middle').text(d => (d > 0 ? '+' : '') + d + '%');
    hover(s.selectAll('circle').data(n).join('circle').attr('cx', d => d.x).attr('cy', d => d.y).attr('r', d => d.city.startsWith('Phoenix') ? 8 : 6).attr('fill', d => css(d.city.startsWith('Phoenix') ? '--hot' : '--mute')).attr('stroke', css('--bg')).attr('stroke-width', 1.5), d => `<b>${short(d.city)}</b><br>${d.v > 0 ? '+' : ''}${f1(d.v)}%`);
    for (const [c, dy, name] of [['Phoenix', w < 450 ? -44 : -18, 'Phoenix −18%'], ['Las Vegas', 62, 'Las Vegas −5%'], ['Seattle', -30, 'Seattle +8%']]) { const p = n.find(d => d.city.startsWith(c)); s.append('line').attr('x1', p.x).attr('x2', p.x).attr('y1', p.y + (dy > 0 ? 7 : -8)).attr('y2', p.y + dy + (dy > 0 ? -12 : 4)).attr('stroke', css('--mute')); s.append('text').attr('class', 'k').attr('x', Math.max(2, Math.min(p.x, w - 80))).attr('y', p.y + dy).attr('text-anchor', c === 'Phoenix' ? 'start' : 'middle').text(name); }
    table(id, ['Region', 'Summer change'], D.dip.map(d => [short(d.city), f1(d.v) + '%'])); }
  // reddit
  d3.select('#nposts').text(f0(D.frames.posts_screened));
  if (document.querySelector('#c-pain')) { const id = '#c-pain', B = D.reddit.codebook, A = D.reddit.A.counts, T = D.reddit.B.counts, K = d3.sort(['P1', 'P2', 'P3', 'P4', 'P5', 'P6', 'P7', 'P8', 'P9'], k => -Math.max(A[k].pct, T[k].pct)), w = width(id), rh = 46, l = Math.min(190, w * .46), s = svg(id, w, K.length * rh, 'Paired bars of pain points'), x = d3.scaleLinear([0, 40], [0, w - l - 40]);
    const g = s.selectAll('g').data(K).join('g').attr('transform', (d, i) => `translate(0,${i * rh})`);
    g.append('text').attr('x', l - 10).attr('y', 24).attr('text-anchor', 'end').style('fill', css('--ink')).each(function (k) { const t = B[k].split(' '), e = d3.select(this), long = B[k].length * 6.8 > l; if (!long) return e.text(B[k]); const c = Math.ceil(t.length / 2); e.append('tspan').attr('x', l - 10).attr('dy', -7).text(t.slice(0, c).join(' ')); e.append('tspan').attr('x', l - 10).attr('dy', 15).text(t.slice(c).join(' ')); });
    [[A, '--hot', 4], [T, '--cool', 21]].forEach(([S, c, y]) => { g.append('rect').attr('x', l).attr('y', y).attr('height', 15).attr('rx', 2).attr('width', k => x(S[k].pct)).attr('fill', css(c)); g.append('line').attr('x1', k => l + x(S[k].ci[0])).attr('x2', k => l + x(S[k].ci[1])).attr('y1', y + 7.5).attr('y2', y + 7.5).attr('stroke', css('--ink')); g.append('text').attr('x', k => l + x(S[k].ci[1]) + 5).attr('y', y + 12).text(k => f0(S[k].pct) + '%'); });
    g.append('rect').attr('width', w).attr('height', rh).attr('fill', 'transparent'); hover(g, k => `<b>${B[k]}</b><br>Heat and travel: ${A[k].n} of 97<br>Other transit: ${T[k].n} of 63`);
    table(id, ['Theme', 'Heat and travel', 'Other transit'], K.map(k => [B[k], `${A[k].n} of 97`, `${T[k].n} of 63`]));
    bars('#c-adapt', d3.sort(['A1', 'A2', 'A3', 'A4', 'A5', 'A6', 'A8', 'A9'], k => -A[k].n).map(k => ({ k: B[k].replace('Stop going out on foot or bike in summer', 'Stop walking or biking').replace('Use transit or shops to cool down', 'Cool off on transit or in shops').replace('Acclimatise and push through', 'Get used to it'), v: A[k].pct, lo: A[k].ci[0], hi: A[k].ci[1], t: A[k].n + ' of 97 comments' })), { fmt: f0, unit: '%', ci: true, lab: 205, label: 'Bar chart of adaptations', head: ['Adaptation', 'Share'] }); }
  bars('#c-cost', [['Deaths', 898], ['Lost labor productivity', 855.2], ['Energy', 115.8], ['Road repair', 4.1], ['Illness', 3.5]].map(([k, v]) => ({ k, v })), { fmt: v => '$' + (v < 10 ? f1(v) : f0(v)) + 'M', label: 'Bar chart of projected yearly heat costs', head: ['Type of cost', 'Yearly cost'] });
  bars('#c-ins', D.insurance.map(d => ({ k: String(d.y), v: d.deaths, c: d.days > 0 ? '--hot' : '--mute', t: d.days > 0 ? `Trigger met on ${d.days} days` : 'Trigger never met' })), { fmt: f0, lab: 50, label: 'Bar chart of yearly heat deaths, 2015 to 2025. The insurance trigger would have paid only in 2023 and 2024', head: ['Year', 'Deaths'] });
  bars('#c-fare', [['Phoenix, fiscal 2025', D.finance.recovery, '--hot'], ['Target, fiscal 2027–28', 10, '--mute'], ['Target, fiscal 2029–31', 15, '--mute'], ['Target, fiscal 2032 on', 20, '--mute']].map(([k, v, c]) => ({ k, v, c })), { unit: '%', label: 'Bar chart comparing Phoenix fare recovery of 7.5 percent with targets of 10, 15 and 20 percent', head: ['', 'Share of cost'] });
}
fetch('site/data.json').then(r => r.json()).then(D => {
  draw(D); let t, lw = innerWidth; addEventListener('resize', () => { if (innerWidth === lw) return; lw = innerWidth; clearTimeout(t); t = setTimeout(() => draw(D), 150); });
  matchMedia('(prefers-color-scheme: dark)').addEventListener('change', () => draw(D));
}).catch(() => document.querySelectorAll('figure div[id^=c-]').forEach(e => e.textContent = 'This chart could not load. The data is in data/processed in the repository.'));
