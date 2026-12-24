from __future__ import annotations

import re
from app.source_verifier import fetch_public_source
from app.agents import TrustLensOrchestrator
from datetime import datetime, timezone
from typing import Any
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field

app = FastAPI(title="TRUSTLENS AI", version="1.0.0",
              description="Evidence-first opportunity review prototype")


PAGE = r"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>TRUSTLENS AI | Dashboard</title>

<style>
:root {
    --bg: #080f1d;
    --panel: #111c2e;
    --panel2: #17253b;
    --line: #263a56;
    --text: #edf4ff;
    --muted: #91a4bf;
    --blue: #579cff;
    --cyan: #49d5e8;
    --green: #36d399;
    --red: #fb7185;
    --yellow: #fbbf24;
}

* {
    box-sizing: border-box;
}

body {
    margin: 0;
    background: var(--bg);
    color: var(--text);
    font-family: Inter, system-ui, Arial, sans-serif;
}

button, input, textarea {
    font: inherit;
}

.layout {
    display: flex;
    min-height: 100vh;
}

.sidebar {
    width: 245px;
    background: #0d1728;
    border-right: 1px solid var(--line);
    padding: 25px 17px;
    flex-shrink: 0;
}

.brand {
    font-size: 21px;
    font-weight: 850;
    letter-spacing: .5px;
    margin-bottom: 8px;
}

.brand span {
    color: var(--blue);
}

.brand-sub {
    color: var(--muted);
    font-size: 12px;
    margin-bottom: 40px;
}

.nav-label {
    color: #71849f;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 1.5px;
    margin: 25px 10px 12px;
}

.nav-item {
    display: block;
    padding: 12px;
    margin: 5px 0;
    color: var(--muted);
    text-decoration: none;
    border-radius: 9px;
    font-size: 14px;
}

.nav-item.active {
    background: #1b3150;
    color: white;
    border: 1px solid #315782;
}

.sidebar-note {
    margin-top: 45px;
    padding: 14px;
    border: 1px solid var(--line);
    border-radius: 12px;
    color: var(--muted);
    font-size: 12px;
    line-height: 1.6;
}

.main {
    flex: 1;
    min-width: 0;
    padding: 30px 38px;
    max-width: 1500px;
    margin: auto;
}

.topbar {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 15px;
    margin-bottom: 35px;
}

.topbar h1 {
    margin: 0;
    font-size: 25px;
}

.topbar p {
    margin: 5px 0 0;
    color: var(--muted);
    font-size: 13px;
}

.status-pill {
    border: 1px solid #235a49;
    background: #102d29;
    color: var(--green);
    padding: 8px 13px;
    border-radius: 30px;
    font-size: 12px;
}

.welcome {
    background: linear-gradient(120deg, #18375c, #14243b 65%, #172d48);
    border: 1px solid #31527a;
    border-radius: 17px;
    padding: 27px;
    margin-bottom: 25px;
}

.welcome-label {
    color: var(--cyan);
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 1.5px;
}

.welcome h2 {
    font-size: 27px;
    margin: 12px 0 7px;
}

.welcome p {
    color: #bdcce0;
    margin: 0;
    max-width: 650px;
    font-size: 14px;
}

.section-title {
    font-size: 18px;
    margin: 28px 0 15px;
}

.grid {
    display: grid;
    grid-template-columns: 1.4fr 1fr;
    gap: 20px;
}

.card {
    background: linear-gradient(
        145deg,
        var(--panel),
        var(--panel2)
    );
    border: 1px solid var(--line);
    border-radius: 17px;
    padding: 25px;
    margin-bottom: 22px;
    box-shadow: 0 8px 24px rgba(0, 0, 0, 0.16);
    transition: border-color 0.25s ease,
                box-shadow 0.25s ease;
}

.card:hover {
    border-color: rgba(66, 185, 233, 0.35);
}

.card h3 {
    margin: 0 0 7px;
    font-size: 17px;
}

.card-desc {
    color: var(--muted);
    font-size: 13px;
    margin-bottom: 20px;
}

label {
    display: block;
    font-size: 13px;
    font-weight: 750;
    color: #dce9f8;
    margin: 19px 0 9px;
    letter-spacing: 0.2px;
}

input, textarea {
    width: 100%;
    padding: 14px 15px;
    background: #0b1525;
    border: 1px solid var(--line);
    border-radius: 11px;
    color: white;
    font-size: 14px;
    font-family: inherit;
    outline: none;
    transition: border-color 0.2s ease,
                box-shadow 0.2s ease;
}

input:focus, textarea:focus {
    border-color: var(--cyan);
    box-shadow: 0 0 0 3px rgba(66, 185, 233, 0.12);
}

input::placeholder,
textarea::placeholder {
    color: #637791;
    font-size: 13px;
}
input:focus, textarea:focus {
    border-color: var(--blue);
}

textarea {
    min-height: 135px;
    resize: vertical;
}

textarea::placeholder, input::placeholder {
    color: #637791;
}

.primary-btn {
    width: 100%;
    padding: 15px;
    margin-top: 22px;
    border: none;
    border-radius: 11px;
    background: linear-gradient(110deg, #438cff, #42b9e9);
    color: #071323;
    font-size: 14px;
    font-weight: 850;
    letter-spacing: 0.3px;
    cursor: pointer;
    box-shadow: 0 5px 16px rgba(66, 150, 230, 0.18);
    transition: all 0.25s ease;
}

.primary-btn:hover {
    filter: brightness(1.12);
    transform: translateY(-2px);
    box-shadow: 0 8px 22px rgba(66, 150, 230, 0.28);
}

.primary-btn:active {
    transform: translateY(0);
}

.primary-btn:disabled {
    opacity: 0.6;
    cursor: wait;
    transform: none;
    box-shadow: none;
}

.feature {
    padding: 14px 0;
    border-bottom: 1px solid var(--line);
}

.feature:last-child {
    border-bottom: none;
}

.feature strong {
    display: block;
    font-size: 14px;
}

.feature span {
    color: var(--muted);
    font-size: 12px;
}

.notice {
    background: #17283d;
    border: 1px solid #2b4564;
    padding: 14px;
    border-radius: 10px;
    color: #a9c7e9;
    font-size: 12px;
    line-height: 1.6;
    margin-top: 20px;
}

#status {
    color: var(--cyan);
    font-size: 13px;
    margin-top: 12px;
}

#result {
    display: none;
    margin-top: 25px;
}

.result-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 12px;
    margin-bottom: 18px;
}

.metric-grid {
    display: grid;
    grid-template-columns: repeat(
        auto-fit,
        minmax(210px, 1fr)
    );
    gap: 18px;
    margin: 22px 0;
}
.metric-card {
    background: linear-gradient(
        145deg,
        var(--panel2),
        var(--panel)
    );
    border: 1px solid var(--line);
    padding: 22px;
    border-radius: 16px;
    min-height: 125px;
    box-shadow: 0 6px 18px rgba(0, 0, 0, 0.15);
    transition: all 0.25s ease;
}

.metric-card:hover {
    transform: translateY(-4px);
    border-color: var(--cyan);
    box-shadow: 0 10px 24px rgba(0, 0, 0, 0.22);
}

.metric-card small {
    color: var(--muted);
    display: block;
    margin-bottom: 12px;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1px;
    text-transform: uppercase;
}

.metric-card strong {
    font-size: 21px;
    font-weight: 800;
    overflow-wrap: anywhere;
}

.result-section {
    background: var(--panel);
    border: 1px solid var(--line);
    border-radius: 13px;
    padding: 20px;
    margin: 16px 0;
}

.result-section h3 {
    margin-top: 0;
}

.result-section li {
    margin: 10px 0;
    line-height: 1.6;
    overflow-wrap: anywhere;
}

.badge {
    display: inline-block;
    padding: 5px 10px;
    border-radius: 20px;
    font-size: 11px;
    font-weight: 800;
    background: #263750;
}

.supported, .details-found-unverified {
    color: var(--green);
}

.conflicting, .not-fetched {
    color: var(--red);
}

.unknown, .insufficient-evidence {
    color: var(--yellow);
}

.third-party-source, .partial-details {
    color: var(--cyan);
}

.ledger-item {
    background: #0c1728;
    padding: 13px;
    border-radius: 9px;
    margin: 10px 0;
    border: 1px solid var(--line);
}

.muted {
    color: var(--muted);
    font-size: 12px;
    line-height: 1.7;
}

.footer {
    border-top: 1px solid var(--line);
    margin-top: 35px;
    padding-top: 18px;
    color: var(--muted);
    font-size: 12px;
    text-align: center;
}

@media(max-width: 900px) {
    .sidebar {
        width: 190px;
    }

    .main {
        padding: 25px 20px;
    }

    .grid {
        grid-template-columns: 1fr;
    }
}

@media(max-width: 650px) {
    .layout {
        display: block;
    }

    .sidebar {
        width: 100%;
        padding: 15px;
        border-right: none;
        border-bottom: 1px solid var(--line);
    }

    .brand-sub, .nav-label, .sidebar-note {
        display: none;
    }

    .sidebar nav {
        display: flex;
        flex-wrap: wrap;
        gap: 5px;
    }

    .nav-item {
        padding: 8px;
        font-size: 12px;
    }

    .main {
        padding: 20px 14px;
    }

    .metric-grid {
        grid-template-columns: 1fr;
    }

    .welcome h2 {
        font-size: 22px;
    }
}
@media print {
    body * {
        visibility: hidden;
    }

    #result,
    #result * {
        visibility: visible;
    }

    #result {
        position: absolute;
        left: 0;
        top: 0;
        width: 100%;
        padding: 20px;
    }

    button {
        display: none !important;
    }

    .card {
        break-inside: avoid;
    }
}
</style>
</head>

<body>
<div class="layout">

<aside class="sidebar">
    <div class="brand">TRUSTLENS <span>AI</span></div>
    <div class="brand-sub">EVIDENCE-FIRST REVIEW PLATFORM</div>

    <div class="nav-label">WORKSPACE</div>
    <nav>
        <a href="#" class="nav-item active">▦ Dashboard</a>
        <a href="#reviewForm" class="nav-item">＋ New Review</a>
        <a href="#result" class="nav-item">◷ Review Report</a>
    </nav>

    <div class="nav-label">INFORMATION</div>
    <nav>
        <a href="#about" class="nav-item">ⓘ About TRUSTLENS</a>
    </nav>

    <div class="sidebar-note">
        <strong>Evidence over assumptions.</strong>
        <p>Missing evidence is treated as unknown, not as proof of fraud.</p>
    </div>
</aside>

<main class="main">

<header class="topbar">
    <div>
        <h1>Dashboard</h1>
        <p>Opportunity intelligence and evidence review</p>
    </div>
    <span class="status-pill">● Prototype Active</span>
</header>

<section class="welcome">
    <div class="welcome-label">EVIDENCE-FIRST AI PROTOTYPE</div>
    <h2>Make informed opportunity decisions.</h2>
    <p>
        Review job, internship, scholarship and competition opportunities
        using transparent checks, source evidence and uncertainty.
    </p>
</section>
<section class="metric-grid">

    <div class="metric-card">
        <span class="metric-label">REVIEW PRIORITY</span>
        <h2 id="dashPriority">—</h2>
        <p id="dashPoints">Priority Points: —</p>
    </div>

    <div class="metric-card">
        <span class="metric-label">EVIDENCE SOURCES</span>
        <h2 id="dashSources">—</h2>
        <p>Sources checked</p>
    </div>

    <div class="metric-card">
        <span class="metric-label">REVIEW STATUS</span>
        <h2 id="dashStatus">Not Started</h2>
        <p>Latest review</p>
    </div>

    <div class="metric-card">
    <span class="metric-label">TOTAL REVIEWS</span>
    <h2 id="dashCount">0</h2>
    <p>Reviews completed</p>
</div>

</section>
<section class="card" id="historySection">
    <h3>Recent Review History</h3>
    <button onclick="clearReviewHistory()" class="btn">
    Delete All History
</button>

    <div class="card-desc">
        Your previously analyzed opportunities
    </div>

    <div id="historyList">
        <p class="muted">No reviews yet.</p>
    </div>
</section>
<div class="grid">

<section class="card" id="reviewForm">
    <h3>New Opportunity Review</h3>
    <div class="card-desc">
        Enter the opportunity information to begin your review.
    </div>

    <label>Opportunity URL (optional)</label>
    <input id="url" placeholder="https://example.com/opportunity">

    <label>Opportunity Details</label>
    <textarea id="content"
    placeholder="Paste organization, role, deadline, stipend, contact and other opportunity details..."></textarea>

    <label>Evidence / Source URLs</label>
    <textarea id="sources" style="min-height:85px"
    placeholder="Enter one source URL per line..."></textarea>

    <label>Official Website URL (optional)</label>
    <input id="officialWebsiteUrl"
    placeholder="https://official-company-website.com">

    <button class="primary-btn" id="analyzeBtn" onclick="review()">
        Analyze Opportunity →
    </button>

    <p id="status" aria-live="polite"></p>
</section>

<section class="card" id="about">
    <h3>What TRUSTLENS checks</h3>
    <div class="card-desc">
        Transparent review indicators
    </div>

    <div class="feature">
        <strong>01 · Information Extraction</strong>
        <span>Organization, role, deadline, stipend and contact details.</span>
    </div>

    <div class="feature">
        <strong>02 · Evidence Review</strong>
        <span>Checks available public source information.</span>
    </div>

    <div class="feature">
        <strong>03 · Conflict Detection</strong>
        <span>Separates matching and conflicting information.</span>
    </div>

    <div class="feature">
        <strong>04 · Uncertainty Awareness</strong>
        <span>Missing or insufficient evidence remains unknown.</span>
    </div>

    <div class="notice">
        Important: A fetched page or matching domain does not
        independently verify an organization's identity or ownership.
        This is a review assistant, not a definitive fraud detector.
    </div>
</section>

</div>

<section id="result" class="card"></section>

<footer class="footer">
    TRUSTLENS AI · Evidence-first opportunity review prototype
    <br>
    Not a fraud verdict, legal opinion or guarantee.
</footer>

</main>
</div>

<script>
function getReviewHistory() {
    try {
        return JSON.parse(
            localStorage.getItem('trustlens_history') || '[]'
        );
    } catch {
        return [];
    }
}

function renderHistory() {
    const history = getReviewHistory();
    const list = document.getElementById('historyList');
    const count = document.getElementById('dashCount');

if (count) {
    count.textContent = history.length;
}

    if (!history.length) {
        list.innerHTML = '<p class="muted">No reviews yet.</p>';
        return;
    }

    list.innerHTML = history.map(item => `
    <div class="ledger-item"
     onclick="viewHistoryReport('${history.indexOf(item)}')"
     style="cursor:pointer;">

    <strong>${esc(item.organization)}</strong>
    <p class="muted">${esc(item.role)}</p>
    <span class="badge">${esc(item.priority)}</span>
    <p class="muted">${esc(item.date)}</p>
    <p class="muted">Click to view full report →</p>
    </div>
    `).join('');
}
function viewHistoryReport(index) {
    const history = getReviewHistory();
    const item = history[Number(index)];

    if (!item || !item.report) {
        alert('Previous report is not available.');
        return;
    }

    const d = item.report;
    const extracted = d.extracted || {};
    const ledger = d.evidence_ledger || [];
    const signals = d.signals || [];
    const steps = d.next_steps || [];
    const domains = d.official_domain_checks || [];
    const conflicts = d.conflicts || [];

    const result = document.getElementById('result');

    result.innerHTML = `
    <button onclick="window.print()" class="btn">
    Download Report as PDF
     </button>
        <h2>Previous Review Report</h2>

        <div class="card">
            <h3>Opportunity Overview</h3>
            <p><strong>Organization:</strong> ${esc(item.organization)}</p>
            <p><strong>Role:</strong> ${esc(item.role)}</p>
            <p><strong>Priority:</strong> ${esc(item.priority)}</p>
            <p><strong>Review Date:</strong> ${esc(item.date)}</p>
            <p><strong>Priority Points:</strong> ${esc(d.priority_points ?? 0)}</p>
        </div>

        <div class="card">
            <h3>Extracted Information</h3>
            ${Object.entries(extracted).map(([key, value]) => `
                <p><strong>${esc(key)}:</strong>
                ${esc(value ?? 'Not available')}</p>
            `).join('')}
        </div>

        <div class="card">
            <h3>Evidence Ledger</h3>
            ${ledger.length ? ledger.map(entry => `
                <div class="ledger-item">
                    <strong>${esc(entry.claim || 'Evidence')}</strong>
                    <p>Status: ${esc(entry.status || 'UNKNOWN')}</p>
                    <p>${esc(entry.note || '')}</p>
                </div>
            `).join('') : '<p>No evidence records available.</p>'}
        </div>

        <div class="card">
            <h3>Review Signals</h3>
            ${signals.length ? signals.map(signal => `
                <p>• ${esc(signal)}</p>
            `).join('') : '<p>No signals available.</p>'}
        </div>

        <div class="card">
            <h3>Official Domain Checks</h3>
            ${domains.length ? domains.map(check => `
                <div class="ledger-item">
                    <strong>${esc(check.status || 'UNKNOWN')}</strong>
                    <p>${esc(check.note || '')}</p>
                </div>
            `).join('') : '<p>No domain checks available.</p>'}
        </div>

        <div class="card">
            <h3>Conflicts</h3>
            ${conflicts.length ? conflicts.map(conflict => `
                <p>${esc(JSON.stringify(conflict))}</p>
            `).join('') : '<p>No conflicts detected.</p>'}
        </div>

        <div class="card">
            <h3>Recommended Next Steps</h3>
            ${steps.length ? steps.map(step => `
                <p>• ${esc(step)}</p>
            `).join('') : '<p>No next steps available.</p>'}
        </div>

        <p class="muted">
            TRUSTLENS AI · Evidence-first opportunity review prototype.
            Not a fraud verdict or guarantee.
        </p>
    `;

    result.scrollIntoView({ behavior: 'smooth' });
}
function saveReviewHistory(d) {
    const history = getReviewHistory();

    const newItem = {
        organization: d.extracted?.organization || 'Unknown',
        role: d.extracted?.role || 'Unknown',
        priority: d.review_priority || 'UNKNOWN',
        date: new Date().toLocaleString(),
        report: d,
    };

    history.unshift(newItem);

    try {
        localStorage.setItem(
            'trustlens_history',
            JSON.stringify(history.slice(0, 10))
        );
    } catch (error) {
        console.warn('Review history could not be saved.');
    }

    renderHistory();
}
function clearReviewHistory() {
    const confirmDelete = confirm(
        'Are you sure you want to delete all review history?'
    );

    if (!confirmDelete) {
        return;
    }

    localStorage.removeItem('trustlens_history');

    renderHistory();

    alert('Review history deleted successfully.');
}
async function review() {
    const status = document.getElementById('status');
    const button = document.getElementById('analyzeBtn');

    status.textContent = 'Analyzing opportunity...';
    button.disabled = true;
    button.textContent = 'Analyzing...';

    try {
        const payload = {
            url: document.getElementById('url').value,
            content: document.getElementById('content').value,
            official_website_url:
                document.getElementById('officialWebsiteUrl').value,
            sources: document.getElementById('sources').value
                .split('\n').map(x => x.trim()).filter(Boolean)
        };

        const r = await fetch('/api/agentic-review', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify(payload)
        });

        const response = await r.json();

        if (!r.ok) {
            throw new Error(response.detail || 'Request failed');
        }

        const d = response.review;
        const agentic = response.agentic_workflow;
        // Update Dashboard Summary Cards
        document.getElementById('dashPriority').textContent =
             d.review_priority || 'UNKNOWN';

        document.getElementById('dashPoints').textContent =
            'Priority Points: ' + (d.priority_points ?? 0);

        document.getElementById('dashSources').textContent =
            (d.evidence_ledger || []).filter(
                item => item.claim === 'Source Evidence Quality'
             ).length;

        document.getElementById('dashStatus').textContent =
            'Complete';

        const el = document.getElementById('result');
        el.style.display = 'block';

        const qualityItems = (d.evidence_ledger || []).filter(
            item => item.claim === 'Source Evidence Quality'
        );

        const qualityHTML = qualityItems.map(item => {
            const qClass = {
                'THIRD_PARTY_SOURCE': 'third-party-source',
                'DETAILS_FOUND_UNVERIFIED': 'details-found-unverified',
                'PARTIAL_DETAILS': 'partial-details',
                'INSUFFICIENT_EVIDENCE': 'insufficient-evidence',
                'NOT_FETCHED': 'not-fetched'
            }[item.status] || 'unknown';

            return `
                <div class="ledger-item">
                    <span class="badge ${qClass}">${esc(item.status)}</span>
                    <p>${item.source_url
                        ? 'Source: ' + esc(item.source_url) + '<br>'
                        : ''}${esc(item.note)}</p>
                </div>`;
        }).join('');

        const ledgerHTML = (d.evidence_ledger || []).map(x => {
            const statusLabel = x.status || 'UNKNOWN';

            const statusClass = {
                'SUPPORTED': 'supported',
                'CONFLICTING': 'conflicting',
                'UNKNOWN': 'unknown',
                'FETCHED_UNVERIFIED': 'unknown',
                'THIRD_PARTY_SOURCE': 'third-party-source',
                'DETAILS_FOUND_UNVERIFIED': 'details-found-unverified',
                'PARTIAL_DETAILS': 'partial-details',
                'INSUFFICIENT_EVIDENCE': 'insufficient-evidence',
                'NOT_FETCHED': 'not-fetched'
            }[statusLabel] || 'unknown';

            return `
                <div class="ledger-item">
                    <span class="badge ${statusClass}">${esc(statusLabel)}</span>
                    <p><strong>${esc(x.claim)}</strong></p>
                    <p class="muted">${esc(x.note)}</p>
                </div>`;
        }).join('');

        const conflictsHTML = (d.conflicts || []).length
            ? d.conflicts.map(x => `
                <li>
                    <b>${esc(x.status)}</b>:
                    ${esc(x.field)} mismatch —
                    Main: ${esc(x.main_value)}
                    | Source: ${esc(x.source_value)}
                </li>`).join('')
            : '<li>No conflicts detected or insufficient matching evidence.</li>';

        const domainHTML = (d.official_domain_checks || []).length
            ? d.official_domain_checks.map(x => `
                <li>
                    <b>${esc(x.status)}</b>:
                    ${esc(x.source_url)} — ${esc(x.note)}
                </li>`).join('')
            : '<li>No domain checks available.</li>';

        el.innerHTML = `
            <div class="result-header">
                <h2>Review Report</h2>
                <span class="status-pill">Review Complete</span>
            </div>

            <div class="metric-grid">
                <div class="metric-card">
                    <small>Review Priority</small>
                    <strong>${esc(d.review_priority)}</strong>
                </div>
                <div class="metric-card">
                    <small>Priority Points</small>
                    <strong>${esc(d.priority_points)}</strong>
                </div>
                <div class="metric-card">
                    <small>Evidence Sources</small>
                    <strong>${qualityItems.length}</strong>
                </div>
            </div>

            <p class="muted">
                Review priority only — not a fraud probability or verdict.
            </p>

            <section class="result-section">
                <h3>Extracted Opportunity Details</h3>
                <div class="metric-grid">
                    <div class="metric-card">
                        <small>Organization</small>
                        <strong>${esc(d.extracted.organization || 'Not found')}</strong>
                    </div>
                    <div class="metric-card">
                        <small>Role / Opportunity</small>
                        <strong>${esc(d.extracted.role || 'Not found')}</strong>
                    </div>
                    <div class="metric-card">
                        <small>Stipend</small>
                        <strong>${esc(d.extracted.stipend || 'Not found')}</strong>
                    </div>
                </div>
                <p><b>Deadline:</b> ${esc(d.extracted.deadline || 'Not found')}</p>
            </section>

            <section class="result-section">
                <h3>Source Evidence Quality</h3>
                ${qualityHTML || '<p class="muted">No source quality data available.</p>'}
            </section>

            <section class="result-section">
                <h3>Signals</h3>
                <ul>${(d.signals || []).map(x => '<li>' + esc(x) + '</li>').join('')}</ul>
            </section>

            <section class="result-section">
                <h3>Conflict Detection</h3>
                <ul>${conflictsHTML}</ul>
            </section>

            <section class="result-section">
                <h3>Evidence Ledger</h3>
                ${ledgerHTML || '<p class="muted">No evidence entries available.</p>'}
            </section>

            <section class="result-section">
                <h3>Official Domain Checks</h3>
                <ul>${domainHTML}</ul>
            </section>

            <section class="result-section">
                <h3>Suggested Next Steps</h3>
                <ul>
                    ${(d.next_steps || []).map(x => '<li>' + esc(x) + '</li>').join('')}
                </ul>
            </section>

            <p class="muted">
            <section class="result-section">
                <h3>Agentic AI Workflow</h3>

                <p>
                <div class="metric-grid">
                    <div class="metric-card">
                        <small>Evidence Items</small>
                        <strong>${esc(agentic?.evidence_summary?.evidence_count ?? 0)}</strong>
                </div>

                <div class="metric-card">
                    <small>Unknown Evidence</small>
                    <strong>${esc(agentic?.evidence_summary?.unknown_count ?? 0)}</strong>
                </div>

                <div class="metric-card">
                    <small>Detected Conflicts</small>
                    <strong>${esc(agentic?.comparison_summary?.conflict_count ?? 0)}</strong>
                </div>
            </div>
                    <b>Workflow Status:</b>
                    <span class="badge supported">
                        ${esc(agentic?.workflow || 'NOT AVAILABLE')}
                    </span>
                </p>

                <ul>
                    ${(agentic?.agents_executed || []).map(name =>
                        '<li><strong>' + esc(name) +
                        '</strong> — Completed</li>'
                    ).join('')}
                </ul>
            </section>
                Generated: ${esc(d.generated_at || 'Not available')}
                <br>${esc(d.disclaimer || '')}
            </p>
        `;
        saveReviewHistory(d);
        status.textContent = 'Review completed successfully.';
        el.scrollIntoView({behavior: 'smooth', block: 'start'});

    } catch(e) {
        status.textContent = 'Error: ' + e.message;
    } finally {
        button.disabled = false;
        button.textContent = 'Analyze Opportunity →';
    }
}
renderHistory();
function esc(s) {
    return String(s).replace(/[&<>"']/g, c => ({
        '&': '&amp;',
        '<': '&lt;',
        '>': '&gt;',
        '"': '&quot;',
        "'": '&#39;'
    }[c]));
}
</script>
</body>
</html>
"""


class ReviewRequest(BaseModel):
    url: str = Field(default="", max_length=2000)
    content: str = Field(default="", max_length=30000)
    sources: list[str] = Field(default_factory=list, max_length=20)
    official_website_url: str = Field(default="", max_length=2000)



def extract_fields(content: str) -> dict[str, str | None]:

    labels = (
        r"company|organization|employer|organized by|offered by|"
        r"role|position|opportunity|job title|internship title|"
        r"deadline|last date|apply by|application closes|closing date|"
        r"contact|email|location|duration|eligibility|skills required|"
        r"skills|qualification|responsibilities|stipend|salary|compensation"
    )

    patterns = {
        "organization": (
            rf"(?i)\b(?:company|organization|employer|organized by|offered by)"
            rf"\s*[:\-]\s*(.*?)(?=\s+(?:{labels})\s*[:\-]|$)"
        ),
        "role": (
            rf"(?i)\b(?:role|position|opportunity|job title|internship title)"
            rf"\s*[:\-]\s*(.*?)(?=\s+(?:{labels})\s*[:\-]|$)"
        ),
        "deadline": (
            rf"(?i)\b(?:deadline|last date|apply by|application closes|closing date)"
            rf"\s*[:\-]\s*(.*?)(?=\s+(?:{labels})\s*[:\-]|$)"
        ),
        "stipend": (
            rf"(?i)\b(?:stipend|salary|compensation)"
            rf"\s*[:\-]\s*(.*?)(?=\s+(?:{labels})\s*[:\-]|$)"
        ),
    }

    content = re.sub(r"\s+", " ", content).strip()

    out: dict[str, str | None] = {
        "organization": None,
        "role": None,
        "deadline": None,
        "contact": None,
        "stipend": None
        
    }

    # Avoid extracting fields from excessively large pages.
    if len(content) > 50000:
        return out

    for key, pattern in patterns.items():
        match = re.search(pattern, content)

        if match:
            value = match.group(1).strip()[:250]
            out[key] = value if value else None

    email_match = re.search(
        r"(?i)\b(?:contact|email)\s*[:\-]\s*([^\s,;]+)",
        content
    )

    if email_match:
        out["contact"] = email_match.group(1).strip()[:250]

    return out






def compare_evidence(main_fields, source_fields):
    results = []

    main_org = (main_fields.get("organization") or "").strip().lower()
    main_role = (main_fields.get("role") or "").strip().lower()

    source_org = (source_fields.get("organization") or "").strip().lower()
    source_role = (source_fields.get("role") or "").strip().lower()

    # Source must match both organization and role.
    org_matches = bool(main_org and source_org and main_org == source_org)
    role_matches = bool(main_role and source_role and main_role == source_role)

    source_relevant = org_matches and role_matches

    for key in ("organization", "role", "deadline", "stipend"):
        main_value = main_fields.get(key)
        source_value = source_fields.get(key)

        if not source_relevant:
            status = "UNKNOWN"

        elif not main_value or not source_value:
            status = "UNKNOWN"

        elif main_value.strip().lower() == source_value.strip().lower():
            status = "SUPPORTED"

        else:
            status = "CONFLICTING"

        results.append({
            "field": key,
            "main_value": main_value,
            "source_value": source_value,
            "status": status
        })

    return results




def has_unnegated_payment_wording(text: str) -> bool:

    payment_pattern = (
        r"\b(pay|payment|fee|deposit|registration charge)\b"
    )

    negation_pattern = (
        r"\bno\s+(?:application\s+)?fee|"
        r"\bno\s+payment\b|"
        r"\bno\s+deposit\b|"
        r"\bfee\s+(?:is\s+)?not\s+mentioned\b|"
        r"\bwithout\s+(?:any\s+)?(?:application\s+)?fee\b"
    )

    sentences = re.split(r"(?<=[.!?])\s+|\n+", text)

    for sentence in sentences:
        if re.search(payment_pattern, sentence, re.IGNORECASE):
            if not re.search(negation_pattern, sentence, re.IGNORECASE):
                return True

    return False


def analyze(req: ReviewRequest) -> dict[str, Any]:
    text = req.content.strip()
    lower = text.lower()
    payment_warning = has_unnegated_payment_wording(text)
    fields = extract_fields(text)
    signals: list[str] = []
    if not text:
        signals.append("No opportunity text was provided; analysis is limited.")
    if not fields["organization"]:
        signals.append("Organization name was not clearly identified.")
    if not fields["role"]:
        signals.append("Role or opportunity title was not clearly identified.")
    if not fields["deadline"]:
        signals.append("Application deadline was not clearly identified.")
    if not fields["contact"]:
        signals.append("A contact method was not clearly identified.")
    if payment_warning:
        signals.append("Payment-related wording detected; independently confirm any fee with the official organization.")
    if re.search(r"\b(urgent|immediately|within 1 hour|limited seats|act now)\b", lower):
        signals.append("Urgency or pressure wording detected; pause and verify independently.")
    if re.search(r"\b(guaranteed job|guaranteed placement|100% selection)\b", lower):
        signals.append("A guaranteed-outcome claim was detected; request written terms and independent confirmation.")
    if not signals:
        signals.append("No basic text-pattern warning was detected. This does not establish legitimacy.")

    ledger = []
    ledger.append({"claim": "Organization identity", "status": "UNKNOWN",
                   "note": "Text extraction alone cannot verify the organization."})
    ledger.append({"claim": "Opportunity details", "status": "UNKNOWN",
                   "note": "Extracted fields need comparison with an official source."})
    if not req.sources and not req.url:
        ledger.append({
            "claim": "Independent supporting sources",
            "status": "UNKNOWN",
            "note": "No reference URLs supplied."
        })
    points = sum([
        1 if not fields["organization"] else 0,
        1 if not fields["role"] else 0,
        1 if not fields["deadline"] else 0,
        1 if not fields["contact"] else 0,
        2 if payment_warning else 0,
        1 if re.search(r"\b(urgent|immediately|within 1 hour|limited seats|act now)\b", lower) else 0,
        2 if re.search(r"\b(guaranteed job|guaranteed placement|100% selection)\b", lower) else 0,
    ])
    priority = "HIGH REVIEW PRIORITY" if points >= 4 else ("MODERATE REVIEW PRIORITY" if points >= 2 else "BASIC REVIEW")
    next_steps = [
        "Find the organization’s official website independently; do not rely only on links in the message.",
        "Check whether the same opportunity appears on the official careers, scholarship or event page.",
        "Contact the organization using contact details published on its official website.",
        "Do not pay or share sensitive personal information until the opportunity is independently confirmed.",
        "Treat missing evidence as unknown, not as proof of fraud."
    ]
    return {
        "review_priority": priority,
        "priority_points": points,
        "extracted": fields,
        "signals": signals,
        "evidence_ledger": ledger,
        "next_steps": next_steps,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "disclaimer": "Prototype decision support only; not a fraud verdict, legal opinion or guarantee."
    }

@app.get("/", response_class=HTMLResponse)
def home():
    return PAGE


from urllib.parse import urlparse

def classify_source_url(source_url: str) -> str:
    try:
        parsed = urlparse(source_url)
        host = (parsed.hostname or "").lower()

        if not host:
            return "UNVERIFIED"

        third_party_domains = {
            "internshala.com",
            "linkedin.com",
            "indeed.com",
            "naukri.com",
            "unstop.com"
        }

        if any(
            host == domain or host.endswith("." + domain)
            for domain in third_party_domains
        ):
            return "THIRD_PARTY"

        return "UNVERIFIED"

    except Exception:
        return "UNVERIFIED"


def compare_official_domain(
    official_website_url: str,
    source_url: str
) -> str:

    if not official_website_url or not source_url:
        return "UNKNOWN"

    try:
        official_host = (
            urlparse(official_website_url).hostname or ""
        ).lower()

        source_host = (
            urlparse(source_url).hostname or ""
        ).lower()

        if not official_host or not source_host:
            return "UNKNOWN"

        if (
            source_host == official_host
            or source_host.endswith("." + official_host)
        ):
            return "DOMAIN_MATCH"

        return "DOMAIN_MISMATCH"

    except Exception:
        return "UNKNOWN"

def get_source_evidence_quality(source_type: str, fetch_status: str, source_fields: dict) -> dict:

    available_fields = [
        key for key in ("organization", "role", "deadline")
        if source_fields.get(key)
    ]

    if fetch_status != "FETCHED_UNVERIFIED":
        return {
            "quality": "NOT_FETCHED",
            "details_found": len(available_fields),
            "message": "Source page could not be fetched."
        }

    if source_type == "THIRD_PARTY":
        quality = "THIRD_PARTY_SOURCE"
        message = "Source belongs to a recognized third-party platform, but authenticity is not confirmed."

    elif len(available_fields) == 3:
        quality = "DETAILS_FOUND_UNVERIFIED"
        message = "Opportunity details were extracted, but source authenticity is not verified."

    elif len(available_fields) > 0:
        quality = "PARTIAL_DETAILS"
        message = "Only some opportunity details were found."

    else:
        quality = "INSUFFICIENT_EVIDENCE"
        message = "No matching opportunity details were extracted."

    return {
        "quality": quality,
        "details_found": len(available_fields),
        "message": message
    }



@app.post("/api/review")
async def review(req: ReviewRequest):

    if not req.content.strip() and not req.url.strip():
        from fastapi import HTTPException
        raise HTTPException(
            status_code=400,
            detail="Enter an opportunity URL or paste its text."
        )

    report = analyze(req)

    candidate_urls = list(dict.fromkeys(
        ([req.url.strip()] if req.url.strip() else [])
        + [s.strip() for s in req.sources if s.strip()]
    ))
    report["official_domain_checks"] = []

    for source_url in candidate_urls[:20]:

        domain_status = compare_official_domain(
            req.official_website_url,
            source_url
        )

        report["official_domain_checks"].append({
            "source_url": source_url,
            "status": domain_status,
            "note": (
                "Domain matches the user-provided website. "
                "Ownership is not independently verified."
                if domain_status == "DOMAIN_MATCH"
                else
                "Domain does not match the user-provided website."
                if domain_status == "DOMAIN_MISMATCH"
                else
                "Official website or source URL is unavailable."
            )
        })

    report["conflicts"] = []
    main_fields = report["extracted"]

    
    for source_url in candidate_urls[:20]:

        source_type = classify_source_url(source_url)

        result = await fetch_public_source(source_url)

        report["evidence_ledger"].append({
            "claim": "Fetched reference: " + source_url[:200],
            "status": result["status"],
            "note": (
                "Source type: " + source_type
                + " | " + result["note"]
            )
        })

        if result["status"] == "FETCHED_UNVERIFIED":

            source_text = result.get("text", "")
            source_fields = extract_fields(source_text)

            quality_result = get_source_evidence_quality(
                source_type,
                result["status"],
                source_fields
            )

            comparisons = compare_evidence(
                main_fields,
                source_fields
            )

        else:
            source_fields = {
                "organization": None,
                "role": None,
                "deadline": None
            }

            quality_result = get_source_evidence_quality(
                source_type,
                result["status"],
                source_fields
            )

            comparisons = []

        report["evidence_ledger"].append({
            "claim": "Source Evidence Quality",
            "source_url": source_url,
            "status": quality_result["quality"],
            "note": quality_result["message"]
        
        })
        for item in comparisons:

            if item["status"] == "UNKNOWN":
                continue

            report["evidence_ledger"].append({
                "claim": item["field"].capitalize() + " comparison",
                "status": item["status"],
                "note": (
                    "Main: " + str(item["main_value"])
                    + " | Source: " + str(item["source_value"])
                )
            })

            if item["status"] == "CONFLICTING":
                report["conflicts"].append(item)

    return report

    


@app.post("/api/agentic-review")
async def agentic_review(req: ReviewRequest):

    review_report = await review(req)

    data = {
        "url": req.url,
        "content": req.content,
        "sources": req.sources,
        "official_website_url": req.official_website_url
    }

    orchestrator = TrustLensOrchestrator(extract_fields)

    workflow = orchestrator.run_on_report(
        data,
        review_report
    )

    return {
        "review": review_report,
        "agentic_workflow": workflow
    }



    

        

@app.get("/test-evidence")
def test_evidence():
    return {
        "organization": "CodeTech Innovations",
        "role": "Python Developer Intern",
        "deadline": "25 December 2026"
    }

@app.get("/test-comparison")

def test_comparison():

    main_fields = {
        "organization": "CodeTech Innovations",
        "role": "Python Developer Intern",
        "deadline": "30 December 2026",
        "stipend": "15000 per month"
    }

    supported_source = {
        "organization": "CodeTech Innovations",
        "role": "Python Developer Intern",
        "deadline": "30 December 2026",
        "stipend": "15000 per month"
    }

    conflicting_source = {
        "organization": "CodeTech Innovations",
        "role": "Python Developer Intern",
        "deadline": "25 December 2026",
        "stipend": "10000 per month"
    }

    unknown_source = {
        "organization": None,
        "role": None,
        "deadline": None,
        "stipend": None
    }

    return {
        "SUPPORTED": compare_evidence(
            main_fields, supported_source
        ),
        "CONFLICTING": compare_evidence(
            main_fields, conflicting_source
        ),
        "UNKNOWN": compare_evidence(
            main_fields, unknown_source
        )
    }


@app.get("/health")
def health():
    return {"status": "ok", "service": "TRUSTLENS AI"}
