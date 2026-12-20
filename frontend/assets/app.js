(function () {
  "use strict";

  let universe = null;
  let activeTicker = "CAT";
  let activeSec = "debt";
  let diffMode = "inline";

  function renderPills() {
    const wrap = document.getElementById("issuer-pills");
    wrap.innerHTML = "";
    universe.issuers.forEach((is) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "issuer-btn" + (is.ticker === activeTicker ? " active" : "");
      btn.setAttribute("role", "option");
      btn.setAttribute("aria-selected", String(is.ticker === activeTicker));
      btn.innerHTML = `<span class="sev-dot sev-${is.severity}"></span><span class="mono">${is.ticker}</span><span>${is.name.split(" ")[0]}</span>`;
      btn.addEventListener("click", () => {
        activeTicker = is.ticker;
        renderAll();
      });
      wrap.appendChild(btn);
    });
  }

  function renderTrace(issuer) {
    document.getElementById("trace-steps").innerHTML = issuer.trace
      .map(
        (t) => `
        <div class="trace-step">
          <span class="trace-step-l"><span class="step-ok">&#10003;</span> ${t.step}</span>
          <span class="step-ms">${t.latency_ms}ms</span>
        </div>
      `
      )
      .join("");
  }

  function renderMatrix() {
    const tbody = document.getElementById("matrix-tbody");
    tbody.innerHTML = "";
    universe.issuers.forEach((is) => {
      const tr = document.createElement("tr");
      tr.className = "clickable" + (is.ticker === activeTicker ? " active-row" : "");
      const shifts = is.extraction_schema.redline_summary.material_shifts;
      const debtStr = is.xbrl_long_term_debt_b !== null ? `$${is.xbrl_long_term_debt_b.toFixed(1)}B` : "N/A";
      const cashStr = is.xbrl_cash_b !== null ? `$${is.xbrl_cash_b.toFixed(1)}B` : "N/A";
      const sevLbl = is.severity === "high" ? "High" : is.severity === "med" ? "Watch" : "Stable";
      const sevCls = is.severity === "high" ? "tag-high" : is.severity === "med" ? "tag-med" : "tag-good";

      tr.innerHTML = `
        <td><strong class="mono">${is.ticker}</strong> ${is.name}</td>
        <td>${is.sector}</td>
        <td><span class="tag-risk ${sevCls}">${sevLbl}</span></td>
        <td class="mono">${is.filing_date}</td>
        <td class="mono">${is.accession}</td>
        <td class="num mono">${debtStr}</td>
        <td class="num mono">${cashStr}</td>
        <td class="num mono">${shifts}</td>
      `;
      tr.addEventListener("click", () => {
        activeTicker = is.ticker;
        renderAll();
      });
      tbody.appendChild(tr);
    });
  }

  function renderAll() {
    if (!universe) return;
    const is = universe.issuers.find((x) => x.ticker === activeTicker) || universe.issuers[0];

    renderPills();
    renderTrace(is);

    document.getElementById("doc-title").textContent = `${is.name} (${is.ticker}) · ${is.filings_label}`;
    const blocks = is.sections[activeSec] || [];
    document.getElementById("doc-sub").textContent =
      `Accession: ${is.accession} · Filed ${is.filing_date} · ${blocks.length} material shift${blocks.length === 1 ? "" : "s"}`;
    document.getElementById("edgar-link").href = is.edgar_url;

    const xbrlParts = [];
    if (is.xbrl_long_term_debt_b !== null) xbrlParts.push(`EDGAR LT Debt $${is.xbrl_long_term_debt_b.toFixed(1)}B`);
    if (is.xbrl_cash_b !== null) xbrlParts.push(`Cash $${is.xbrl_cash_b.toFixed(1)}B`);
    document.getElementById("xbrl-sub").textContent =
      xbrlParts.length ? xbrlParts.join(" · ") : "Verified against SEC EDGAR footnote spans";

    const body = document.getElementById("redline-body");
    body.innerHTML = blocks
      .map((b, idx) => {
        const content =
          diffMode === "inline"
            ? `<div class="diff-text">${b.inline_html}</div>`
            : `<div class="split-grid">
                 <div class="split-col"><span class="split-lbl">Prior Filing</span>${b.prior}</div>
                 <div class="split-col"><span class="split-lbl">Current Filing</span>${b.curr}</div>
               </div>`;
        return `
          <div class="diff-block">
            <div class="diff-block-head">
              <strong style="color:#0F172A;">${b.label}</strong>
              <div style="display:flex;align-items:center;gap:6px;">
                <span class="tag-risk tag-${b.risk}">${b.risk_label}</span>
                <button type="button" class="cite-pill mono" data-cite-idx="${idx}">${b.cite}</button>
              </div>
            </div>
            ${content}
            <div class="analyst-takeaway"><strong style="color:#0F172A;">Agent Takeaway:</strong> ${b.takeaway} <span class="mono" style="color:#64748B;margin-left:6px;">(+${b.added_words}/-${b.removed_words} words)</span></div>
          </div>
        `;
      })
      .join("");

    body.querySelectorAll(".cite-pill").forEach((pill) => {
      pill.addEventListener("click", () => {
        const b = blocks[Number(pill.dataset.citeIdx)];
        document.getElementById("grounding-box").innerHTML = `
          <strong class="mono" style="display:block;margin-bottom:4px;">Verified Source Span &middot; ${b.cite}</strong>
          <div class="mono" style="font-size:0.71rem;margin-bottom:6px;">Accession ${is.accession} &middot; SHA-256 ${b.checksum} &middot; 100% Match</div>
          <div>"${b.curr}"</div>
        `;
      });
    });

    document.getElementById("kv-list").innerHTML = is.metrics
      .map(
        (m) => `
        <div class="kv-row">
          <div>
            <span class="kv-k">${m.k}</span>
            <span class="kv-sub">${m.sub}</span>
          </div>
          <div class="kv-v mono">
            ${m.v}
            <span class="kv-delta" style="color:var(--${m.cls});">${m.delta}</span>
          </div>
        </div>
      `
      )
      .join("");

    document.getElementById("json-block").textContent = JSON.stringify(is.extraction_schema, null, 2);
    renderMatrix();
  }

  function wireControls() {
    document.querySelectorAll(".sec-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        activeSec = btn.dataset.sec;
        document.querySelectorAll(".sec-btn").forEach((b) => {
          b.classList.remove("active");
          b.setAttribute("aria-selected", "false");
        });
        btn.classList.add("active");
        btn.setAttribute("aria-selected", "true");
        renderAll();
      });
    });

    document.querySelectorAll(".diff-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        diffMode = btn.dataset.mode;
        document.querySelectorAll(".diff-btn").forEach((b) => b.classList.remove("active"));
        btn.classList.add("active");
        renderAll();
      });
    });

    document.querySelectorAll(".wb-tab").forEach((tab) => {
      tab.addEventListener("click", () => {
        document.querySelectorAll(".wb-tab").forEach((t) => {
          t.classList.remove("active");
          t.setAttribute("aria-selected", "false");
        });
        document.querySelectorAll(".wb-panel").forEach((p) => p.classList.remove("active"));
        tab.classList.add("active");
        tab.setAttribute("aria-selected", "true");
        document.getElementById(`wb-${tab.dataset.wb}`).classList.add("active");
      });
    });

    document.querySelectorAll(".chip-btn").forEach((chip) => {
      chip.addEventListener("click", () => {
        document.getElementById("qa-question").value = chip.dataset.q;
        document.getElementById("qa-question").focus();
      });
    });

    document.getElementById("copy-json").addEventListener("click", () => {
      const txt = document.getElementById("json-block").textContent;
      navigator.clipboard?.writeText(txt);
      const btn = document.getElementById("copy-json");
      btn.textContent = "Copied";
      setTimeout(() => {
        btn.textContent = "Copy JSON";
      }, 1400);
    });

    document.getElementById("qa-form").addEventListener("submit", async (e) => {
      e.preventDefault();
      const q = document.getElementById("qa-question").value.trim();
      const code = document.getElementById("qa-code").value.trim();
      const status = document.getElementById("qa-status");
      const out = document.getElementById("qa-answer");
      if (!q || !code) return;

      status.textContent = "Running citation-grounded query...";
      out.classList.add("hidden");
      try {
        const res = await fetch("/api/qa", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ ticker: activeTicker, question: q, access_code: code }),
        });
        const data = await res.json();
        if (!res.ok) {
          status.textContent = data.detail || "Unable to complete query.";
          return;
        }
        out.textContent = data.answer;
        out.classList.remove("hidden");
        const rem = data.quota ? data.quota.user_remaining : 0;
        status.textContent = `Grounded answer generated (${rem} queries remaining for this visitor).`;
      } catch (_err) {
        status.textContent =
          "Live filing Q&A requires the local API service. Static snapshot mode displays all redline diffs, provenance checksums, and JSON schemas.";
      }
    });
  }

  async function init() {
    wireControls();
    try {
      const resp = await fetch("data/universe.json");
      if (!resp.ok) throw new Error("Static snapshot missing");
      universe = await resp.json();
    } catch (_e) {
      const resp = await fetch("/api/universe");
      universe = await resp.json();
    }
    renderAll();
  }

  init();
})();
