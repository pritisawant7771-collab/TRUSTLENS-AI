from __future__ import annotations

import re
from datetime import datetime, timezone
from typing import Any
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field

app = FastAPI(title="TRUSTLENS AI", version="1.0.0",
              description="Evidence-first opportunity review prototype")

PAGE = r"""
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>TRUSTLENS AI</title>
<style>
:root{--bg:#0b1220;--panel:#121d30;--line:#263750;--txt:#eaf1fb;--muted:#a9b8cc;--blue:#66aaff}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--txt);font:15px/1.55 system-ui,Arial}
main{max-width:1000px;margin:36px auto;padding:0 18px}.hero{padding:28px;border:1px solid var(--line);border-radius:18px;background:linear-gradient(135deg,#142844,#111a2b)}
h1{margin:0 0 8px;font-size:34px}.muted{color:var(--muted)}.grid{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:18px}
.card{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:20px;margin-top:16px}
label{display:block;font-weight:650;margin:12px 0 6px}textarea,input{width:100%;padding:12px;border:1px solid var(--line);border-radius:9px;background:#0b1424;color:var(--txt)}
textarea{min-height:150px;resize:vertical}button{margin-top:14px;background:var(--blue);color:#071323;border:0;border-radius:9px;padding:12px 18px;font-weight:750;cursor:pointer}
.metric{font-size:24px;font-weight:800}.tag{display:inline-block;padding:4px 9px;border:1px solid var(--line);border-radius:99px;color:#b9d7ff}
ul{padding-left:20px}.source{overflow-wrap:anywhere;color:#b9d7ff}pre{white-space:pre-wrap;overflow-wrap:anywhere}
@media(max-width:700px){.grid{grid-template-columns:1fr}h1{font-size:27px}}
</style></head>
<body><main>
<section class="hero"><span class="tag">Evidence-first AI prototype</span>
<h1>TRUSTLENS AI</h1><div class="muted">Review an opportunity using transparent checks, evidence and uncertainty.</div>
<p class="muted">A review assistant — not a definitive fraud detector or legal service.</p></section>
<div class="grid">
<section class="card"><h2>Review an opportunity</h2>
<label>Opportunity URL (optional)</label><input id="url" placeholder="https://example.com/opportunity">
<label>Paste opportunity text</label><textarea id="content" placeholder="Paste the job, internship, scholarship or competition offer details here..."></textarea>
<label>Evidence/source URLs (one per line, optional)</label><textarea id="sources" style="min-height:80px" placeholder="https://official-company-site.example&#10;https://official-careers-page.example"></textarea>
<button onclick="review()">Analyze opportunity</button><p id="status" class="muted"></p></section>
<section class="card"><h2>What this prototype checks</h2><ul>
<li>Missing organization, role, deadline and contact details</li>
<li>Pressure language and requests for advance payment</li>
<li>Whether evidence URLs were supplied for human review</li>
<li>Clear separation of supported, conflicting and unknown information</li></ul>
<p class="muted">No source is treated as verified merely because a URL was pasted. This prototype does not crawl websites.</p></section>
</div><section id="result" class="card" style="display:none"></section>
<script>
async function review(){
 const status=document.getElementById('status'); status.textContent='Reviewing...';
 const payload={url:document.getElementById('url').value,content:document.getElementById('content').value,
 sources:document.getElementById('sources').value.split('\\n').map(x=>x.trim()).filter(Boolean)};
 try{
 const r=await fetch('/api/review',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(payload)});
 const d=await r.json(); if(!r.ok) throw new Error(d.detail||'Request failed');
 const el=document.getElementById('result');el.style.display='block';
 el.innerHTML=`<h2>Review report</h2><div class="metric">${d.review_priority}</div><p class="muted">Review priority only — not a fraud probability or verdict.</p>
 <p><b>Extracted organization:</b> ${esc(d.extracted.organization||'Not found')}<br>
 <b>Role/opportunity:</b> ${esc(d.extracted.role||'Not found')}<br><b>Deadline:</b> ${esc(d.extracted.deadline||'Not found')}</p>
 <h3>Signals</h3><ul>${d.signals.map(x=>'<li>'+esc(x)+'</li>').join('')}</ul>
 <h3>Evidence ledger</h3><ul>${d.evidence_ledger.map(x=>'<li><b>'+esc(x.status)+'</b>: '+esc(x.claim)+' — '+esc(x.note)+'</li>').join('')}</ul>
 <h3>Suggested next steps</h3><ul>${d.next_steps.map(x=>'<li>'+esc(x)+'</li>').join('')}</ul>
 <p class="muted">Generated: ${esc(d.generated_at)} · ${esc(d.disclaimer)}</p>`;
 status.textContent='Review complete.';
 }catch(e){status.textContent='Error: '+e.message}
}
function esc(s){return String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));}
</script></main></body></html>
"""

class ReviewRequest(BaseModel):
    url: str = Field(default="", max_length=2000)
    content: str = Field(default="", max_length=30000)
    sources: list[str] = Field(default_factory=list, max_length=20)

def extract_fields(content: str) -> dict[str, str | None]:
    patterns = {
        "organization": r"(?im)^\s*(?:company|organization|employer)\s*[:\-]\s*(.+)$",
        "role": r"(?im)^\s*(?:role|position|opportunity)\s*[:\-]\s*(.+)$",
        "deadline": r"(?im)^\s*(?:deadline|last date|apply by)\s*[:\-]\s*(.+)$",
        "contact": r"(?im)^\s*(?:contact|email)\s*[:\-]\s*(.+)$",
    }
    out: dict[str, str | None] = {}
    for key, pattern in patterns.items():
        m = re.search(pattern, content)
        out[key] = m.group(1).strip()[:250] if m else None
    return out

def analyze(req: ReviewRequest) -> dict[str, Any]:
    text = req.content.strip()
    lower = text.lower()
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
    if re.search(r"\b(pay|payment|fee|deposit|registration charge)\b", lower):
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
    if req.sources:
        for s in req.sources[:20]:
            ledger.append({"claim": "User-supplied reference: " + s, "status": "UNVERIFIED",
                           "note": "URL supplied by user; not fetched or authenticated by this prototype."})
    else:
        ledger.append({"claim": "Independent supporting sources", "status": "UNKNOWN",
                       "note": "No reference URLs supplied."})

    points = sum([
        1 if not fields["organization"] else 0,
        1 if not fields["role"] else 0,
        1 if not fields["deadline"] else 0,
        1 if not fields["contact"] else 0,
        2 if re.search(r"\b(pay|payment|fee|deposit|registration charge)\b", lower) else 0,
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

@app.post("/api/review")
def review(req: ReviewRequest):
    if not req.content.strip() and not req.url.strip():
        from fastapi import HTTPException
        raise HTTPException(status_code=400, detail="Enter an opportunity URL or paste its text.")
    return analyze(req)

@app.get("/health")
def health():
    return {"status": "ok", "service": "TRUSTLENS AI"}
