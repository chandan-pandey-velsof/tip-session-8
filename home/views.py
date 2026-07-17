from django.http import HttpResponse


def index(request):
    html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>TriangleIP Analytics Portal</title>
<link rel='stylesheet' href='/static/tip_design.css'>
<style>
  body { margin:0; background:var(--tip-bg,#f5f7fa); font-family:'Be Vietnam Pro',sans-serif; }
  .tip-page { max-width:1100px; margin:0 auto; padding:24px 20px 60px; }
  .tip-navbar { display:flex; align-items:center; gap:8px; padding:12px 24px; background:#fff; border-bottom:1px solid var(--tip-border,#e2e8f0); margin-bottom:24px; flex-wrap:wrap; }
  .tip-navbar-brand { font-weight:700; font-size:18px; color:var(--tip-primary); text-decoration:none; margin-right:24px; }
  .tip-nav-tabs { display:flex; gap:4px; }
  .tip-nav-tab { padding:8px 18px; border-radius:6px; cursor:pointer; font-size:14px; font-weight:500; color:var(--tip-text-secondary,#64748b); background:transparent; border:1px solid transparent; transition:all .15s; }
  .tip-nav-tab:hover { background:var(--tip-bg,#f5f7fa); }
  .tip-nav-tab.active { background:var(--tip-primary); color:#fff; border-color:var(--tip-primary); }
  .tab-panel { display:none; }
  .tab-panel.active { display:block; }
  .tip-stats-row { display:grid; grid-template-columns:repeat(auto-fit,minmax(200px,1fr)); gap:16px; margin-bottom:24px; }
  .tip-card { background:#fff; border-radius:10px; padding:20px; box-shadow:0 1px 3px rgba(0,0,0,.06); border:1px solid var(--tip-border,#e2e8f0); margin-bottom:16px; }
  .tip-card-value { font-size:28px; font-weight:700; color:var(--tip-primary); }
  .tip-card-label { font-size:13px; color:var(--tip-text-secondary,#64748b); margin-top:4px; }
  .tip-search-box { display:flex; gap:8px; margin-bottom:20px; flex-wrap:wrap; }
  .tip-search-box input, .tip-search-box textarea { flex:1; min-width:200px; padding:10px 14px; border:1px solid var(--tip-border,#e2e8f0); border-radius:6px; font-size:14px; font-family:inherit; }
  .tip-search-box textarea { min-height:120px; resize:vertical; }
  .tip-btn { padding:10px 20px; border-radius:6px; font-size:14px; font-weight:600; cursor:pointer; border:none; transition:all .15s; }
  .tip-btn-primary { background:var(--tip-primary); color:#fff; }
  .tip-btn-primary:hover { opacity:.9; }
  .tip-btn-primary:disabled { opacity:.5; cursor:not-allowed; }
  .tip-tag { display:inline-block; padding:3px 10px; border-radius:12px; font-size:12px; font-weight:600; margin-right:6px; margin-bottom:4px; }
  .tip-tag-success { background:#dcfce7; color:#166534; }
  .tip-tag-warning { background:#fef3c7; color:#92400e; }
  .tip-tag-error { background:#fee2e2; color:#991b1b; }
  .tip-tag-primary { background:#dbeafe; color:#1e40af; }
  .tip-tag-default { background:#f1f5f9; color:#475569; }
  .tip-table-wrap { overflow-x:auto; margin-bottom:16px; }
  .tip-table { width:100%; border-collapse:collapse; font-size:14px; }
  .tip-table th { text-align:left; padding:10px 14px; background:var(--tip-bg,#f5f7fa); font-weight:600; color:var(--tip-text-secondary,#64748b); border-bottom:2px solid var(--tip-border,#e2e8f0); }
  .tip-table td { padding:10px 14px; border-bottom:1px solid var(--tip-border,#e2e8f0); }
  .placeholder-msg { text-align:center; padding:60px 20px; color:var(--tip-text-secondary,#64748b); font-size:15px; }
  .loading-msg { text-align:center; padding:40px 20px; color:var(--tip-text-secondary,#64748b); font-size:14px; }
  .error-card { border-left:4px solid #ef4444; }
  .error-card .error-title { color:#ef4444; font-weight:700; margin-bottom:4px; }
  .error-card .error-detail { color:var(--tip-text-secondary,#64748b); font-size:13px; }
  .suggestions-dropdown { position:absolute; top:100%; left:0; right:0; background:#fff; border:1px solid var(--tip-border,#e2e8f0); border-radius:6px; box-shadow:0 4px 12px rgba(0,0,0,.1); z-index:100; max-height:200px; overflow-y:auto; }
  .suggestions-dropdown .suggestion-item { padding:10px 14px; cursor:pointer; font-size:14px; }
  .suggestions-dropdown .suggestion-item:hover { background:var(--tip-bg,#f5f7fa); }
  .search-wrapper { position:relative; flex:1; min-width:200px; }
  .search-wrapper input { width:100%; box-sizing:border-box; }
  .bar-chart { display:flex; align-items:flex-end; gap:12px; height:220px; padding:10px 0; }
  .bar-group { display:flex; gap:4px; align-items:flex-end; flex:1; justify-content:center; }
  .bar { width:32px; border-radius:4px 4px 0 0; transition:height .3s; min-height:2px; position:relative; }
  .bar-allowed { background:var(--tip-primary); }
  .bar-rejected { background:#f97316; }
  .bar-label { text-align:center; font-size:11px; color:var(--tip-text-secondary,#64748b); margin-top:6px; white-space:nowrap; overflow:hidden; text-overflow:ellipsis; }
  .bar-value { position:absolute; top:-18px; left:50%; transform:translateX(-50%); font-size:10px; font-weight:600; color:var(--tip-text-secondary,#64748b); white-space:nowrap; }
  .chart-legend { display:flex; gap:16px; margin-bottom:12px; font-size:13px; }
  .chart-legend span { display:flex; align-items:center; gap:4px; }
  .legend-dot { width:12px; height:12px; border-radius:3px; display:inline-block; }
  .predictor-result-item { display:flex; align-items:center; gap:12px; padding:12px 0; border-bottom:1px solid var(--tip-border,#e2e8f0); }
  .predictor-result-item:last-child { border-bottom:none; }
  .rating-badge { font-size:20px; font-weight:800; width:44px; height:44px; border-radius:50%; display:flex; align-items:center; justify-content:center; color:#fff; flex-shrink:0; }
  .rating-5 { background:#16a34a; }
  .rating-4 { background:#2563eb; }
  .rating-3 { background:#f59e0b; }
  .rating-2 { background:#f97316; }
  .rating-1 { background:#ef4444; }
  .gau-chips { display:flex; flex-wrap:wrap; gap:4px; }
  .diagnostics-table { font-size:12px; }
  .diagnostics-table td { padding:6px 10px; vertical-align:top; }
  .diagnostics-table td:first-child { font-weight:600; white-space:nowrap; color:var(--tip-text-secondary,#64748b); width:160px; }
  .word-count { font-size:12px; color:var(--tip-text-secondary,#64748b); margin-top:4px; }
  .word-count.warn { color:#f59e0b; }
  .word-count.ok { color:#16a34a; }
</style>
</head>
<body>

<nav class="tip-navbar">
  <a class="tip-navbar-brand" href="/">TriangleIP</a>
  <div class="tip-nav-tabs">
    <div class="tip-nav-tab active" data-tab="patent" onclick="switchTab('patent')">Patent Lookup</div>
    <div class="tip-nav-tab" data-tab="examiner" onclick="switchTab('examiner')">Examiner Analysis</div>
    <div class="tip-nav-tab" data-tab="predictor" onclick="switchTab('predictor')">Art Unit Predictor</div>
  </div>
</nav>

<div class="tip-page">
  <h1 class="tip-page-title">Analytics Portal</h1>

  <!-- ==================== PATENT LOOKUP TAB ==================== -->
  <div id="tab-patent" class="tab-panel active">
    <div class="tip-card">
      <h3 style="margin:0 0 12px;">Search Patent / Application</h3>
      <div class="tip-search-box">
        <input type="text" id="patent-input" placeholder="e.g. 16/687,273 or US8623891 or EP1514569A1" />
        <button class="tip-btn tip-btn-primary" id="patent-btn" onclick="searchPatent()">Search</button>
      </div>
    </div>
    <div id="patent-status"></div>
    <div id="patent-results"></div>
  </div>

  <!-- ==================== EXAMINER ANALYSIS TAB ==================== -->
  <div id="tab-examiner" class="tab-panel">
    <div class="tip-card">
      <h3 style="margin:0 0 12px;">Search Examiner</h3>
      <div class="tip-search-box">
        <div class="search-wrapper">
          <input type="text" id="examiner-input" placeholder="Type at least 2 characters to search..." autocomplete="off" />
          <div id="examiner-suggestions" class="suggestions-dropdown" style="display:none;"></div>
        </div>
        <button class="tip-btn tip-btn-primary" id="examiner-btn" onclick="analyzeExaminer()" disabled>Analyze</button>
      </div>
    </div>
    <div id="examiner-status"></div>
    <div id="examiner-results"></div>
  </div>

  <!-- ==================== ART UNIT PREDICTOR TAB ==================== -->
  <div id="tab-predictor" class="tab-panel">
    <div class="tip-card">
      <h3 style="margin:0 0 12px;">Predict Group Art Units</h3>
      <div class="tip-search-box" style="flex-direction:column;align-items:stretch;">
        <textarea id="predictor-textarea" placeholder="Describe your invention in at least 50 words..."></textarea>
        <div class="word-count" id="predictor-wordcount">0 words — minimum 50 required</div>
        <div style="display:flex;gap:8px;">
          <button class="tip-btn tip-btn-primary" id="predictor-btn" onclick="predictGAU()" disabled>Predict</button>
        </div>
      </div>
    </div>
    <div id="predictor-status"></div>
    <div id="predictor-results"></div>
  </div>

  <!-- ==================== DIAGNOSTICS ==================== -->
  <div class="tip-card" style="margin-top:32px;">
    <details>
      <summary style="font-weight:600;cursor:pointer;">Diagnostics</summary>
      <div style="margin-top:12px;">
        <div class="tip-table-wrap">
          <table class="tip-table diagnostics-table" id="diag-table">
            <tbody>
              <tr><td>Request</td><td id="diag-request"></td></tr>
              <tr><td>Active Tab</td><td id="diag-tab"></td></tr>
              <tr><td>API Calls</td><td id="diag-calls"></td></tr>
              <tr><td>Input Parameters</td><td id="diag-input"></td></tr>
              <tr><td>Output Parameters</td><td id="diag-output"></td></tr>
              <tr><td>Field Mapping</td><td id="diag-mapping"></td></tr>
            </tbody>
          </table>
        </div>
      </div>
    </details>
  </div>
</div>

<script>
const USER_REQUEST = "Build a TriangleIP Analytics Portal with a top navigation bar of three tabs: Patent Lookup, Examiner Analysis, and Art Unit Predictor. Clicking a tab switches the main content without a full page reload, and each tab keeps its own state and error handling. Default to the Patent Lookup tab. Patent Lookup tab: a search box for a patent/application number; on submit call the patent-lookup search API and show title, patent number, status, filing date, grant date, examiner, and group art unit in cards. Examiner Analysis tab: a search box with live suggestions (min 2 chars) from the examiner suggest API; when I pick a name call BOTH the overview and allowance-rate APIs and show four stat cards (Total Applications, Grant Rate %, Average Pendency, Average Office Actions) and a bar chart of allowed vs rejected counts per category. Art Unit Predictor tab: a textarea (min 50 words) for an invention description; on Predict call the predictor API and list the predicted group art units with their confidence rating and allowance rate. Each tab shows a placeholder before any input, a loading state while fetching, and an error card on failure. Use only real API data, and include a Diagnostics panel that reflects whichever tab is active.";

let activeTab = 'patent';
let selectedExaminer = '';
let diagData = { calls: [], input: '', output: '', mapping: '' };

// ==================== TAB SWITCHING ====================
function switchTab(tab) {
  activeTab = tab;
  document.querySelectorAll('.tip-nav-tab').forEach(t => t.classList.toggle('active', t.dataset.tab === tab));
  document.querySelectorAll('.tab-panel').forEach(p => p.classList.toggle('active', p.id === 'tab-' + tab));
  updateDiagnostics();
}

// ==================== DIAGNOSTICS ====================
function updateDiagnostics() {
  document.getElementById('diag-request').textContent = USER_REQUEST;
  document.getElementById('diag-tab').textContent = activeTab;
  document.getElementById('diag-calls').innerHTML = diagData.calls.length ? diagData.calls.map(c => '<code>' + c + '</code>').join('<br>') : '<em style="color:var(--tip-text-secondary)">No API calls yet</em>';
  document.getElementById('diag-input').textContent = diagData.input || '<em style="color:var(--tip-text-secondary)">N/A</em>';
  document.getElementById('diag-output').textContent = diagData.output || '<em style="color:var(--tip-text-secondary)">N/A</em>';
  document.getElementById('diag-mapping').textContent = diagData.mapping || '<em style="color:var(--tip-text-secondary)">N/A</em>';
}

function resetDiag() {
  diagData = { calls: [], input: '', output: '', mapping: '' };
}

// ==================== HELPERS ====================
function showLoading(containerId) {
  document.getElementById(containerId).innerHTML = '<div class="loading-msg"><div class="tip-card">Loading...</div></div>';
}
function showError(containerId, msg) {
  document.getElementById(containerId).innerHTML = '<div class="tip-card error-card"><div class="error-title">Error</div><div class="error-detail">' + escHtml(msg) + '</div></div>';
}
function showPlaceholder(containerId, text) {
  document.getElementById(containerId).innerHTML = '<div class="placeholder-msg">' + escHtml(text) + '</div>';
}
function escHtml(s) {
  if (s == null) return '';
  return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');
}

async function tipFetch(url, options) {
  const resp = await fetch(url, options);
  if (!resp.ok) {
    let detail = 'HTTP ' + resp.status;
    try { const j = await resp.json(); detail += ': ' + (j.message || JSON.stringify(j)); } catch(e) {}
    throw new Error(detail);
  }
  return resp.json();
}

// ==================== PATENT LOOKUP ====================
document.getElementById('patent-input').addEventListener('keydown', function(e) {
  if (e.key === 'Enter') searchPatent();
});

async function searchPatent() {
  const query = document.getElementById('patent-input').value.trim();
  if (!query) return;
  resetDiag();
  diagData.calls.push('POST /tip-api/v1/patent-lookup/search');
  diagData.input = JSON.stringify({ query: query });
  showLoading('patent-results');
  document.getElementById('patent-status').innerHTML = '';
  try {
    const data = await tipFetch('/tip-api/v1/patent-lookup/search', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ query: query })
    });
    if (!data.status) throw new Error(data.message || 'API returned status: false');
    const s = data.data.result.summary;
    diagData.output = JSON.stringify({
      search_type: data.data.search_type,
      title: s.title,
      patent_number: s.patent_number,
      status: s.status,
      filing_date: s.filing_date,
      grant_date: s.grant_date,
      examiner_name: s.examiner_name,
      group_art_unit: s.group_art_unit
    }, null, 2);
    diagData.mapping = 'data.result.summary.title -> Title card\\ndata.result.summary.patent_number -> Patent Number card\\ndata.result.summary.status -> Status card\\ndata.result.summary.filing_date -> Filing Date card\\ndata.result.summary.grant_date -> Grant Date card\\ndata.result.summary.examiner_name -> Examiner card\\ndata.result.summary.group_art_unit -> GAU card';

    const statusTag = s.status ? '<span class="tip-tag ' + (s.status.includes('Patent') ? 'tip-tag-success' : s.status.includes('Abandon') ? 'tip-tag-error' : 'tip-tag-warning') + '">' + escHtml(s.status) + '</span>' : '';
    document.getElementById('patent-results').innerHTML = `
      <div class="tip-stats-row">
        <div class="tip-card"><div class="tip-card-value" style="font-size:16px;font-weight:600;line-height:1.4;">${escHtml(s.title || 'N/A')}</div><div class="tip-card-label">Title</div></div>
        <div class="tip-card"><div class="tip-card-value">${escHtml(s.patent_number || 'N/A')}</div><div class="tip-card-label">Patent Number</div></div>
        <div class="tip-card"><div style="margin-bottom:4px;">${statusTag}</div><div class="tip-card-label">Status</div></div>
      </div>
      <div class="tip-stats-row">
        <div class="tip-card"><div class="tip-card-value" style="font-size:18px;">${escHtml(s.filing_date || 'N/A')}</div><div class="tip-card-label">Filing Date</div></div>
        <div class="tip-card"><div class="tip-card-value" style="font-size:18px;">${escHtml(s.grant_date || 'N/A')}</div><div class="tip-card-label">Grant Date</div></div>
        <div class="tip-card"><div class="tip-card-value" style="font-size:16px;">${escHtml(s.examiner_name || 'N/A')}</div><div class="tip-card-label">Examiner</div></div>
        <div class="tip-card"><div class="tip-card-value">${escHtml(s.group_art_unit || 'N/A')}</div><div class="tip-card-label">Group Art Unit</div></div>
      </div>
      <div class="tip-card" style="font-size:13px;color:var(--tip-text-secondary);">
        <strong>Application #:</strong> ${escHtml(s.application_number || 'N/A')} &nbsp;|&nbsp;
        <strong>Type:</strong> ${escHtml(s.application_type || 'N/A')} &nbsp;|&nbsp;
        <strong>Entity:</strong> ${escHtml(s.entity_status || 'N/A')} &nbsp;|&nbsp;
        <strong>Class:</strong> ${escHtml(s.class_subclass || 'N/A')}
      </div>`;
  } catch (err) {
    showError('patent-results', err.message);
    diagData.output = 'Error: ' + err.message;
  }
  updateDiagnostics();
}

// ==================== EXAMINER ANALYSIS ====================
let examinerDebounce = null;
const examinerInput = document.getElementById('examiner-input');
const examinerSuggBox = document.getElementById('examiner-suggestions');

examinerInput.addEventListener('input', function() {
  const q = this.value.trim();
  selectedExaminer = '';
  document.getElementById('examiner-btn').disabled = true;
  if (q.length < 2) { examinerSuggBox.style.display = 'none'; return; }
  clearTimeout(examinerDebounce);
  examinerDebounce = setTimeout(() => fetchExaminerSuggestions(q), 300);
});

examinerInput.addEventListener('keydown', function(e) {
  if (e.key === 'Enter') { e.preventDefault(); analyzeExaminer(); }
});

async function fetchExaminerSuggestions(q) {
  try {
    const data = await tipFetch('/tip-api/v1/examiner/suggest?q=' + encodeURIComponent(q));
    if (data.status && data.data && data.data.length) {
      examinerSuggBox.innerHTML = data.data.map(item =>
        '<div class="suggestion-item" onclick="selectExaminer(\'' + escHtml(item.id).replace(/'/g, "\\'") + '\')">' + escHtml(item.text) + '</div>'
      ).join('');
      examinerSuggBox.style.display = 'block';
    } else {
      examinerSuggBox.style.display = 'none';
    }
  } catch(e) {
    examinerSuggBox.style.display = 'none';
  }
}

function selectExaminer(name) {
  selectedExaminer = name;
  examinerInput.value = name;
  examinerSuggBox.style.display = 'none';
  document.getElementById('examiner-btn').disabled = false;
}

document.addEventListener('click', function(e) {
  if (!e.target.closest('.search-wrapper')) examinerSuggBox.style.display = 'none';
});

async function analyzeExaminer() {
  const name = selectedExaminer || examinerInput.value.trim();
  if (!name) return;
  resetDiag();
  diagData.calls.push('POST /tip-api/v1/examiner/overview', 'POST /tip-api/v1/examiner/allowance-rate');
  diagData.input = JSON.stringify({ examiner_name: name });
  showLoading('examiner-results');
  document.getElementById('examiner-status').innerHTML = '';
  try {
    const [overviewData, allowanceData] = await Promise.all([
      tipFetch('/tip-api/v1/examiner/overview', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ examiner_name: name })
      }),
      tipFetch('/tip-api/v1/examiner/allowance-rate', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ examiner_name: name })
      })
    ]);

    if (!overviewData.status) throw new Error('Overview API: ' + (overviewData.message || 'status false'));
    if (!allowanceData.status) throw new Error('Allowance API: ' + (allowanceData.message || 'status false'));

    const p = overviewData.data.ex_rule.profile;
    const pend = overviewData.data.ex_rule.pendency;
    const oa = overviewData.data.ex_rule.oa;
    const allow = allowanceData.data.ex_rule.allowance;

    diagData.output = JSON.stringify({
      'overview.profile.total': p.total,
      'overview.profile.grant_rate_text': p.grant_rate_text,
      'overview.pendency.average': pend.average,
      'overview.oa.average_oa': oa.average_oa,
      'allowance.allowance.series': allow.allowance.series,
      'allowance.allowance_rej.series': allow.allowance_rej.series,
      'allowance.allowance.categories': allow.allowance.categories
    }, null, 2);
    diagData.mapping = 'data.ex_rule.profile.total -> Total Applications card\\ndata.ex_rule.profile.grant_rate_text -> Grant Rate card\\ndata.ex_rule.pendency.average -> Avg Pendency card\\ndata.ex_rule.oa.average_oa -> Avg Office Actions card\\ndata.ex_rule.allowance.allowance.series -> Allowed bar chart\\ndata.ex_rule.allowance.allowance_rej.series -> Rejected bar chart\\ndata.ex_rule.allowance.allowance.categories -> Category labels';

    const totalApps = p.total;
    const grantRate = p.grant_rate_text;
    const avgPend = pend.average;
    const avgOA = oa.average_oa;

    // Build bar chart
    const cats = allow.allowance.categories || [];
    const allowedSeries = allow.allowance.series || [];
    const rejectedSeries = allow.allowance_rej.series || [];
    const maxVal = Math.max(...allowedSeries, ...rejectedSeries, 1);

    let barsHtml = '';
    cats.forEach((cat, i) => {
      const aVal = allowedSeries[i] || 0;
      const rVal = rejectedSeries[i] || 0;
      const aH = Math.max((aVal / maxVal) * 180, 2);
      const rH = Math.max((rVal / maxVal) * 180, 2);
      barsHtml += '<div style="flex:1;text-align:center;min-width:60px;">' +
        '<div class="bar-group">' +
          '<div class="bar bar-allowed" style="height:' + aH + 'px;"><span class="bar-value">' + aVal + '</span></div>' +
          '<div class="bar bar-rejected" style="height:' + rH + 'px;"><span class="bar-value">' + rVal + '</span></div>' +
        '</div>' +
        '<div class="bar-label">' + escHtml(cat) + '</div>' +
      '</div>';
    });

    document.getElementById('examiner-results').innerHTML = `
      <div class="tip-stats-row">
        <div class="tip-card"><div class="tip-card-value">${escHtml(totalApps)}</div><div class="tip-card-label">Total Applications</div></div>
        <div class="tip-card"><div class="tip-card-value">${escHtml(grantRate)}%</div><div class="tip-card-label">Grant Rate</div></div>
        <div class="tip-card"><div class="tip-card-value" style="font-size:20px;">${escHtml(avgPend)}</div><div class="tip-card-label">Avg Pendency</div></div>
        <div class="tip-card"><div class="tip-card-value">${escHtml(avgOA)}</div><div class="tip-card-label">Avg Office Actions</div></div>
      </div>
      <div class="tip-card">
        <h3 style="margin:0 0 8px;">Allowance vs Rejection by Category</h3>
        <div class="chart-legend">
          <span><span class="legend-dot" style="background:var(--tip-primary);"></span> Allowed</span>
          <span><span class="legend-dot" style="background:#f97316;"></span> Rejected</span>
        </div>
        <div class="bar-chart">${barsHtml}</div>
        <div style="font-size:12px;color:var(--tip-text-secondary);margin-top:8px;">
          Total Allowed: ${allow.allowance.total || 0} &nbsp;|&nbsp; Total Rejected: ${allow.allowance_rej.total || 0}
        </div>
      </div>
      <div class="tip-card" style="font-size:13px;color:var(--tip-text-secondary);">
        <strong>Examiner:</strong> ${escHtml(p.name || name)} &nbsp;|&nbsp;
        <strong>Experience:</strong> ${escHtml(p.experience)} yrs &nbsp;|&nbsp;
        <strong>GAU:</strong> ${escHtml(p.gau)} &nbsp;|&nbsp;
        <strong>Range:</strong> ${escHtml(p.app_range)}
      </div>`;
  } catch (err) {
    showError('examiner-results', err.message);
    diagData.output = 'Error: ' + err.message;
  }
  updateDiagnostics();
}

// ==================== ART UNIT PREDICTOR ====================
const predictorTextarea = document.getElementById('predictor-textarea');
const predictorWordcount = document.getElementById('predictor-wordcount');
const predictorBtn = document.getElementById('predictor-btn');

predictorTextarea.addEventListener('input', function() {
  const words = this.value.trim().split(/\\s+/).filter(w => w.length > 0).length;
  predictorWordcount.textContent = words + ' words' + (words < 50 ? ' — minimum 50 required' : ' — ready to predict');
  predictorWordcount.className = 'word-count ' + (words < 50 ? 'warn' : 'ok');
  predictorBtn.disabled = words < 50;
});

async function predictGAU() {
  const text = predictorTextarea.value.trim();
  const words = text.split(/\\s+/).filter(w => w.length > 0).length;
  if (words < 50) return;
  resetDiag();
  diagData.calls.push('POST /tip-api/v1/predictor/predict (multipart/form-data)');
  diagData.input = 'data_text: <' + words + ' words>, type: gau';
  showLoading('predictor-results');
  document.getElementById('predictor-status').innerHTML = '';
  try {
    const formData = new FormData();
    formData.append('data_text', text);
    formData.append('type', 'gau');

    const data = await tipFetch('/tip-api/v1/predictor/predict', {
      method: 'POST',
      body: formData
    });

    if (!data.status) throw new Error(data.message || 'API returned status: false');

    const rating = data.data.rating || [];
    const allowance = data.data.allowance || [];
    const gauTitles = data.data.gau_titles || {};

    diagData.output = JSON.stringify({
      'rating': rating,
      'allowance': allowance.slice(0, 5),
      'gau_titles_sample': Object.entries(gauTitles).slice(0, 5)
    }, null, 2);
    diagData.mapping = 'data.rating[].rating -> Confidence rating badge\\ndata.rating[].group_art_units -> GAU chips\\ndata.allowance[].group_art -> GAU identifier\\ndata.allowance[].allowance_rate -> Allowance rate\\ndata.gau_titles -> GAU title lookup';

    // Build allowance lookup
    const allowanceMap = {};
    allowance.forEach(a => { allowanceMap[a.group_art] = a.allowance_rate; });

    let resultsHtml = '';
    if (rating.length === 0) {
      resultsHtml = '<div class="placeholder-msg">No predictions returned.</div>';
    } else {
      rating.forEach(r => {
        const ratingNum = parseInt(r.rating) || 1;
        const gaus = (r.group_art_units || '').split(',').map(g => g.trim()).filter(g => g);
        const ratingClass = 'rating-' + Math.min(Math.max(ratingNum, 1), 5);
        let gauChips = '';
        gaus.forEach(g => {
          const title = gauTitles[g] || '';
          const aRate = allowanceMap[g];
          gauChips += '<span class="tip-tag tip-tag-primary">' + escHtml(g) + (title ? ' — ' + escHtml(title) : '') + '</span>';
          if (aRate != null) {
            gauChips += '<span class="tip-tag ' + (aRate >= 70 ? 'tip-tag-success' : aRate >= 40 ? 'tip-tag-warning' : 'tip-tag-error') + '">' + aRate + '% allowance</span>';
          }
        });
        resultsHtml += '<div class="predictor-result-item">' +
          '<div class="rating-badge ' + ratingClass + '">' + ratingNum + '</div>' +
          '<div><div style="font-weight:600;margin-bottom:4px;">Confidence Rating: ' + ratingNum + '/5</div>' +
          '<div class="gau-chips">' + gauChips + '</div></div></div>';
      });
    }

    document.getElementById('predictor-results').innerHTML = `
      <div class="tip-card">
        <h3 style="margin:0 0 12px;">Predicted Group Art Units</h3>
        ${resultsHtml}
      </div>`;
  } catch (err) {
    showError('predictor-results', err.message);
    diagData.output = 'Error: ' + err.message;
  }
  updateDiagnostics();
}

// ==================== INIT ====================
updateDiagnostics();
</script>
</body>
</html>"""
    return HttpResponse(html, content_type="text/html")
