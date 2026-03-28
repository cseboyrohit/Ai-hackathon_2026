// ─── Config ───────────────────────────────────────────────────────
const API_URL = 'http://localhost:8000';  // Change if deployed elsewhere

// ─── State ────────────────────────────────────────────────────────
let currentLang = 'en';
let currentReply = '';
const counts = { urgent: 0, support: 0, normal: 0, spam: 0 };

// ─── Init ─────────────────────────────────────────────────────────
window.addEventListener('load', () => {
  checkApiStatus();
  loadStats();
  setInterval(checkApiStatus, 10000);
});

// ─── API Status Check ─────────────────────────────────────────────
async function checkApiStatus() {
  try {
    const res = await fetch(`${API_URL}/`, { signal: AbortSignal.timeout(3000) });
    if (res.ok) {
      document.querySelector('.dot').className = 'dot online';
      document.getElementById('status-text').textContent = 'API Connected';
    }
  } catch {
    document.querySelector('.dot').className = 'dot offline';
    document.getElementById('status-text').textContent = 'API Offline — demo mode';
  }
}

// ─── Language Toggle ──────────────────────────────────────────────
function setLang(lang, btn) {
  currentLang = lang;
  document.querySelectorAll('.lang-btn').forEach(b => b.classList.remove('active'));
  btn.classList.add('active');
}

// ─── Classify Email ───────────────────────────────────────────────
async function classifyEmail() {
  const sender  = document.getElementById('email-from').value.trim() || 'user@example.com';
  const subject = document.getElementById('email-subject').value.trim();
  const body    = document.getElementById('email-body').value.trim();

  if (!subject && !body) {
    document.getElementById('email-subject').focus();
    return;
  }

  const btn = document.getElementById('classify-btn');
  btn.disabled = true;
  btn.innerHTML = '<span class="spinner"></span>Classifying...';

  try {
    const res = await fetch(`${API_URL}/api/classify`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ sender, subject, body, language: currentLang }),
      signal: AbortSignal.timeout(8000)
    });

    if (!res.ok) throw new Error('API error');
    const data = await res.json();
    renderResult(data, sender, subject, body);

  } catch (err) {
    // Fallback: client-side classify if backend offline
    const fallback = clientSideClassify(sender, subject, body);
    renderResult(fallback, sender, subject, body);
  }

  btn.disabled = false;
  btn.innerHTML = 'Classify Email';
  clearInputs();
}

// ─── Render Result ────────────────────────────────────────────────
function renderResult(data, sender, subject, body) {
  const icons  = { urgent:'🔴', support:'🟡', normal:'🔵', spam:'⚫' };
  const labels = { urgent:'URGENT', support:'SUPPORT', normal:'NORMAL', spam:'SPAM' };

  document.getElementById('result-empty').style.display = 'none';
  const card = document.getElementById('result-card');
  card.className = 'result-card show';

  // Badge
  const badge = document.getElementById('result-badge');
  badge.className = 'result-badge ' + data.category;
  badge.innerHTML = `${icons[data.category]} ${labels[data.category]}`;

  // Meta
  document.getElementById('result-meta').innerHTML =
    `Confidence: ${Math.round(data.confidence * 100)}%<br>
     Ticket: <span style="color:var(--accent2)">${data.ticket_id || 'LOCAL'}</span><br>
     Dept: ${data.department}`;

  // Confidence bars
  const barsHtml = Object.entries(data.scores).map(([cat, pct]) => `
    <div class="confidence-row">
      <span class="confidence-label">${cat}</span>
      <div class="confidence-bar">
        <div class="confidence-fill ${cat}" id="bar-${cat}" style="width:0%"></div>
      </div>
      <span class="confidence-pct">${pct}%</span>
    </div>`).join('');
  document.getElementById('confidence-bars').innerHTML = barsHtml;

  setTimeout(() => {
    Object.entries(data.scores).forEach(([cat, pct]) => {
      const el = document.getElementById('bar-' + cat);
      if (el) el.style.width = pct + '%';
    });
  }, 50);

  // Reply
  currentReply = data.auto_reply;
  document.getElementById('reply-text').textContent = data.auto_reply;

  // Update stats
  counts[data.category]++;
  document.getElementById('count-' + data.category).textContent = counts[data.category];

  // Add to queue table
  addToQueue(sender, subject, data);
}

// ─── Queue Table ──────────────────────────────────────────────────
function addToQueue(sender, subject, data) {
  const icons  = { urgent:'🔴', support:'🟡', normal:'🔵', spam:'⚫' };
  const labels = { urgent:'URGENT', support:'SUPPORT', normal:'NORMAL', spam:'SPAM' };

  const qBody = document.getElementById('queue-body');
  if (qBody.querySelector('.empty-row')) qBody.innerHTML = '';

  const now = new Date();
  const time = now.getHours().toString().padStart(2,'0') + ':' + now.getMinutes().toString().padStart(2,'0');
  const shortSubject = subject.length > 45 ? subject.slice(0,45) + '…' : (subject || '(no subject)');

  const tr = document.createElement('tr');
  tr.style.animation = 'rowIn .3s ease';
  tr.innerHTML = `
    <td class="ticket-id">${data.ticket_id || 'LOCAL'}</td>
    <td class="sender-name">${sender}</td>
    <td class="subject-text">${shortSubject}</td>
    <td><span class="tag ${data.category}">${icons[data.category]} ${labels[data.category]}</span></td>
    <td class="priority-badge">${'★'.repeat(Math.round(data.priority_score/2))} ${data.priority_score}/10</td>
    <td class="time-cell">${time}</td>`;

  qBody.insertBefore(tr, qBody.firstChild);

  const total = Object.values(counts).reduce((a,b)=>a+b,0);
  document.getElementById('queue-count').textContent = total + ' email' + (total!==1?'s':'');
}

// ─── Load Stats from API ──────────────────────────────────────────
async function loadStats() {
  try {
    const res = await fetch(`${API_URL}/api/stats`, { signal: AbortSignal.timeout(3000) });
    if (!res.ok) return;
    const data = await res.json();
    ['urgent','support','normal','spam'].forEach(cat => {
      document.getElementById('count-' + cat).textContent = data[cat] || counts[cat];
    });
  } catch { /* use local counts */ }
}

// ─── Copy Reply ───────────────────────────────────────────────────
function copyReply() {
  navigator.clipboard.writeText(currentReply).then(() => {
    const btn = document.querySelector('.copy-btn');
    const orig = btn.textContent;
    btn.textContent = '✓ Copied';
    setTimeout(() => btn.textContent = orig, 2000);
  });
}

// ─── Clear Inputs ─────────────────────────────────────────────────
function clearInputs() {
  ['email-from','email-subject','email-body'].forEach(id => {
    document.getElementById(id).value = '';
  });
}

// ─── Client-side Fallback Classifier ─────────────────────────────
function clientSideClassify(sender, subject, body) {
  const text = (subject + ' ' + body).toLowerCase();
  const scores = { urgent:0, support:0, normal:5, spam:0 };

  ['urgent','asap','critical','emergency','down','crash','jaldi','turant']
    .forEach(w => { if(text.includes(w)) scores.urgent += 10; });
  ['help','support','login','password','account','cannot','issue','madad']
    .forEach(w => { if(text.includes(w)) scores.support += 8; });
  ['won','prize','claim','free','lucky','million','congratulations']
    .forEach(w => { if(text.includes(w)) scores.spam += 12; });

  if(/[A-Z]{4,}/.test(subject)) scores.spam += 8;
  if(subject.split('!').length > 2) scores.spam += 10;
  if(text.includes('urgent') && text.includes('production')) scores.urgent += 20;

  const total = Object.values(scores).reduce((a,b)=>a+b,1);
  const pct = Object.fromEntries(Object.entries(scores).map(([k,v])=>[k, Math.round(v/total*100)]));
  const cat = Object.entries(scores).sort((a,b)=>b[1]-a[1])[0][0];

  const replies = {
    urgent:  `Dear User,\n\nYour email has been flagged as URGENT. Our on-call team has been notified.\n\nTicket ID: #LOCAL-${Math.floor(Math.random()*99999)}\n\nBest regards,\nMailMind Support`,
    support: `Dear User,\n\nThank you for contacting support. We will get back to you within 2-4 hours.\n\nTicket ID: #LOCAL-${Math.floor(Math.random()*99999)}\n\nBest regards,\nSupport Team`,
    normal:  `Dear User,\n\nThank you for your email. We will respond shortly.\n\nBest regards,\nAdmin Team`,
    spam:    `This email has been flagged as potential spam by our system.`
  };

  const depts = { urgent:'Engineering / On-Call', support:'Customer Support', normal:'General Admin', spam:'Spam Filter' };
  const prios = { urgent:9, support:6, normal:3, spam:1 };

  return {
    category: cat,
    confidence: scores[cat]/total,
    scores: pct,
    auto_reply: replies[cat],
    department: depts[cat],
    priority_score: prios[cat],
    ticket_id: `LOCAL-${Math.floor(Math.random()*99999)}`,
    language_detected: 'Auto-detected'
  };
}

// Queue row animation
const style = document.createElement('style');
style.textContent = `@keyframes rowIn { from{opacity:0;transform:translateX(-8px)} to{opacity:1;transform:translateX(0)} }`;
document.head.appendChild(style);
