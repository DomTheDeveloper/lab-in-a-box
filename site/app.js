/* NU AI Foundry — static-first dashboard. No third-party scripts or network models. */
(() => {
  "use strict";
  const $ = (id) => document.getElementById(id);
  const state = {data: null, pods: [], runs: [], selected: "", metric: "", csrfToken: null, loading: false};
  const catalog = [
    {id:"llm-evaluation",title:"LLM evaluation",question:"How do we measure whether an answer is grounded?",description:"Compare scripted answer baselines on a fictional-campus question set. Inspect correctness, abstention, and unsupported claims.",symbol:"Aa"},
    {id:"retrieval",title:"Information retrieval",question:"Which evidence should an AI system find first?",description:"Compare token overlap and BM25 against known relevant documents. Measure ranking quality before adding a language model.",symbol:"↗"},
    {id:"multimodal",title:"Multimodal classification",question:"When does combining signals improve a prediction?",description:"Explore text and simulated visual features with separate training and evaluation examples. Test the contribution of each modality.",symbol:"◈"},
    {id:"hci",title:"Human–computer interaction",question:"What makes a research tool easier to use?",description:"Analyze synthetic paired usability tasks. Compare completion, time, and errors while keeping individual differences visible.",symbol:"⌘"},
    {id:"data-curation",title:"Data curation",question:"What changes when we improve the data?",description:"Clean a deliberately imperfect synthetic dataset. Track duplicates, missing values, validation, and the decisions behind every edit.",symbol:"▦"},
    {id:"engagement",title:"Virtual engagement",question:"How can an online lab support participation?",description:"Explore synthetic participation and pre/post survey data. Practice descriptive reporting without making causal claims.",symbol:"◎"}
  ];
  const element = (tag, className, text) => {const el = document.createElement(tag); if (className) el.className = className; if (text !== undefined) el.textContent = text; return el;};
  const finiteNumber = (value) => typeof value === "number" && Number.isFinite(value);
  const niceLabel = (key) => String(key).replace(/[_-]+/g, " ").replace(/\b(mrr|bm25|f1|api|usd|sha)\b/gi, (x) => x.toUpperCase()).replace(/^./, (x) => x.toUpperCase());
  const metricLabel = (key) => niceLabel(key).replace(/ at (\d+)/g, " @$1");
  const formatNumber = (value) => value === null || value === undefined ? "Not available" : finiteNumber(value) ? new Intl.NumberFormat("en-US", {maximumFractionDigits: 4}).format(value) : String(value);
  const formatMetric = (key, value) => {
    if (!finiteNumber(value)) return formatNumber(value);
    if (/(?:accuracy|precision|recall|_rate|_fraction|coverage|groundedness|completeness)$/.test(key) && value >= 0 && value <= 1) return new Intl.NumberFormat("en-US", {style:"percent",maximumFractionDigits:1}).format(value);
    return formatNumber(value);
  };
  const defaultMetrics = {"llm-evaluation":"accuracy", retrieval:"mrr", multimodal:"accuracy", hci:"completion_rate", "data-curation":"valid_fraction", engagement:"active_participation_rate"};
  const currentRun = () => state.runs.filter((r) => r.pod_id === state.selected).sort((a,b) => (Date.parse(b.created_at) || 0) - (Date.parse(a.created_at) || 0))[0] || null;
  function setStatus(message, error = false) {$("data-status").textContent = message; $("data-status").classList.toggle("error-text", error);}
  function renderPods() {
    const query = $("pod-search").value.trim().toLowerCase();
    const pods = state.pods.length ? state.pods : catalog;
    const filtered = pods.filter((p) => [p.title,p.question,p.description,p.id].join(" ").toLowerCase().includes(query));
    const grid = $("pod-grid"); grid.replaceChildren();
    $("pod-count").textContent = `${filtered.length} of ${pods.length} reference pods`;
    if (!filtered.length) {grid.append(element("p", "empty-state", "No pods match that search. Try a topic such as retrieval, data, or participation.")); return;}
    filtered.forEach((pod) => {
      const reference = catalog.find((p) => p.id === pod.id) || {};
      const index = pods.indexOf(pod) + 1;
      const card = element("article", "pod-card"); card.dataset.id = pod.id;
      const top = element("div", "pod-card-top");
      const icon = element("span", "pod-symbol", reference.symbol || "◇"); icon.setAttribute("aria-hidden", "true");
      top.append(icon, element("span", "pod-number", `POD ${String(index).padStart(2,"0")}`));
      const title = element("h3", "", pod.title || reference.title || niceLabel(pod.id));
      const description = element("p", "", pod.description || reference.description || pod.question);
      const footer = element("div", "pod-card-footer");
      const inspect = element("button", "text-link", "Explore experiment ↗"); inspect.type = "button";
      inspect.setAttribute("aria-label", `Explore ${pod.title || pod.id} experiment`);
      inspect.addEventListener("click", () => {selectPod(pod.id); $("experiments").scrollIntoView({behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth"}); $("pod-select").focus({preventScroll:true});});
      const starter = element("a", "", "View starter"); starter.href = `https://github.com/DomTheDeveloper/lab-in-a-box/tree/main/pods/${encodeURIComponent(pod.id)}`;
      starter.setAttribute("aria-label", `View ${pod.title || pod.id} starter on GitHub`);
      footer.append(inspect, starter); card.append(top,title,description,footer); grid.append(card);
    });
  }
  function renderSelects() {
    const pods = state.pods.length ? state.pods : catalog;
    const select = $("pod-select"); select.replaceChildren();
    pods.forEach((p) => {const option = element("option", "", p.title); option.value = p.id; select.append(option);});
    if (!pods.some((p) => p.id === state.selected)) state.selected = pods[0]?.id || "";
    select.value = state.selected;
    renderMetricSelect();
  }
  function renderMetricSelect() {
    const run = currentRun();
    const models = Array.isArray(run?.models) ? run.models : [];
    const keys = [...new Set(models.flatMap((m) => Object.entries(m.metrics || {}).filter(([,v]) => finiteNumber(v)).map(([k]) => k)))];
    const select = $("metric-select"); select.replaceChildren();
    if (!keys.length) {const option = element("option", "", "No recorded metrics"); option.value = ""; select.append(option); state.metric = ""; select.disabled = true;}
    else {select.disabled = false; keys.forEach((key) => {const option = element("option", "", metricLabel(key)); option.value = key; select.append(option);}); if (!keys.includes(state.metric)) state.metric = keys.includes(defaultMetrics[state.selected]) ? defaultMetrics[state.selected] : keys[0]; select.value = state.metric;}
    renderResults();
  }
  function selectPod(id) {if (id !== state.selected) state.metric = ""; state.selected = id; $("pod-select").value = id; renderMetricSelect();}
  function renderResults() {
    const run = currentRun();
    const pod = (state.pods.length ? state.pods : catalog).find((p) => p.id === state.selected);
    const chart = $("comparison-chart"); chart.replaceChildren();
    const table = $("metrics-table").querySelector("tbody"); table.replaceChildren();
    $("comparison-title").textContent = state.metric ? metricLabel(state.metric) : "Model comparison";
    $("comparison-question").textContent = pod?.question || run?.question || "Run the local demo to generate a comparison.";
    $("run-title").textContent = pod?.title || "A traceable result.";
    $("run-details").disabled = !run;
    $("comparison-status").textContent = run ? `${pod?.title || run.title}: comparing ${metricLabel(state.metric)}. Full values are in the results table.` : `No recorded run for ${pod?.title || "this pod"}.`;
    if (!run) {
      chart.append(element("p", "meta", "No recorded run for this pod. Run the demo locally to create its metrics and reproducibility record."));
      const row = element("tr"); const cell = element("td", "", "No recorded results for this pod."); cell.colSpan = 3; row.append(cell); table.append(row);
      for (const id of ["run-seed","run-samples","run-runtime"]) $(id).textContent = "—";
      $("run-hash").textContent = "Awaiting a recorded run"; return;
    }
    const models = Array.isArray(run.models) ? run.models : [];
    const chartModels = models.filter((m) => finiteNumber(m.metrics?.[state.metric]));
    const max = Math.max(...chartModels.map((m) => Math.abs(m.metrics[state.metric])), 0);
    if (!chartModels.length) chart.append(element("p", "meta", "This metric has no numeric values in the selected run."));
    chartModels.forEach((model) => {
      const value = model.metrics[state.metric];
      const row = element("div", "chart-row");
      const label = element("div", "chart-label");
      label.append(element("span", "", model.label || model.id), element("strong", "", formatMetric(state.metric, value)));
      const track = element("div", "chart-track"); track.setAttribute("aria-hidden", "true");
      const bar = element("div", "chart-bar"); bar.style.width = `${max ? Math.abs(value) / max * 100 : 0}%`; track.append(bar); row.append(label, track); chart.append(row);
    });
    $("chart-note").textContent = chartModels.some((m) => m.metrics[state.metric] < 0) ? "Bar lengths show absolute magnitudes; signed values are shown above. Metric direction determines which result is preferable." : "Bar lengths are relative to this comparison. Values use the metric's own units; larger is not always better.";
    let count = 0;
    models.forEach((model) => Object.entries(model.metrics || {}).forEach(([key,value]) => {
      if (typeof value === "object" && value !== null) return;
      const row = element("tr"); row.append(element("td", "", model.label || model.id), element("td", "", metricLabel(key)), element("td", "", formatMetric(key, value))); table.append(row); count++;
    }));
    if (!count) {const row = element("tr"); const cell = element("td", "", "No scalar metrics were recorded."); cell.colSpan = 3; row.append(cell); table.append(row);}
    $("run-seed").textContent = formatNumber(run.seed);
    $("run-samples").textContent = formatNumber(run.sample_size);
    $("run-runtime").textContent = finiteNumber(run.runtime_ms) ? `${formatNumber(run.runtime_ms)} ms` : "Not recorded";
    $("run-hash").textContent = run.dataset_digest || "Not recorded";
  }
  function showDetails() {
    const run = currentRun(); if (!run) return;
    $("dialog-title").textContent = run.title || (state.pods.find((p) => p.id === run.pod_id)?.title) || niceLabel(run.pod_id);
    const content = $("dialog-content"); content.replaceChildren();
    content.append(element("p", "", "Synthetic demonstration. These results validate local reference algorithms and analysis. They do not report live model evaluation or a completed human-participant study."));
    if (run.question) content.append(element("h3", "", "Research question"), element("p", "", run.question));
    if (run.method) content.append(element("h3", "", "Method"), element("p", "", run.method));
    content.append(element("h3", "", "Limitations"));
    const list = element("ul");
    const limits = Array.isArray(run.limitations) && run.limitations.length ? run.limitations : ["The dataset is synthetic. Results should not be generalized to real users, real AI systems, or operational decisions."];
    limits.forEach((item) => list.append(element("li", "", item))); content.append(list);
    content.append(element("h3", "", "Run identifier"), element("code", "", run.run_id || "Not recorded"));
    content.append(element("h3", "", "Dataset fingerprint (SHA-256)"), element("code", "", run.dataset_digest || "Not recorded"));
    if (run.created_at) content.append(element("h3", "", "Recorded at"), element("p", "", run.created_at));
    $("details-dialog").showModal();
  }
  function renderStudy(data) {
    const study = data.study;
    const panel = $("study-demo-panel");
    if (!study || !finiteNumber(study.baseline_n)) {panel.hidden = true; return;}
    panel.hidden = false;
    const stats = $("study-demo-stats"); stats.replaceChildren();
    const entries = [["Baseline records",study.baseline_n],["Paired records",study.paired_n],["Missing follow-up",study.missing_followup_n],["Simulated pods",study.pod_count]];
    entries.forEach(([label,value]) => {const item = element("div"); item.append(element("dt","",label),element("dd","",formatNumber(value))); stats.append(item);});
    const rows = $("study-outcome-rows"); rows.replaceChildren();
    Object.entries(study.outcomes || {}).forEach(([name,outcome]) => {
      const row = element("tr"); row.append(element("td","",niceLabel(name)));
      if (outcome.suppressed) {const cell = element("td","","Suppressed: insufficient reporting group size"); cell.colSpan = 4; row.append(cell);}
      else {
        for (const field of ["pre_mean","post_mean","mean_change"]) row.append(element("td","",formatNumber(outcome[field])));
        const ci = outcome.ci95_pod_bootstrap;
        row.append(element("td","",Array.isArray(ci) && ci.length === 2 ? `${formatNumber(ci[0])} to ${formatNumber(ci[1])}` : "Not available"));
      }
      rows.append(row);
    });
    const budget = data.budget;
    if (budget && finiteNumber(budget.planned_usd)) {
      const dollars = (value) => new Intl.NumberFormat("en-US",{style:"currency",currency:"USD",maximumFractionDigits:0}).format(value);
      $("study-budget-note").textContent = `Planning scenario: ${dollars(budget.planned_usd)} allocated against a ${dollars(budget.award_ceiling_usd || 5000)} ceiling. This demonstration is not a grant balance or expenditure approval. See the budgeting guide before spending.`;
    } else $("study-budget-note").textContent = "The study and budgeting templates are preparation aids; confirm institutional requirements before collecting participant data or incurring expenses.";
  }
  function populate(data) {
    if (!data || !Array.isArray(data.runs)) throw new Error("The data file does not contain a runs array.");
    state.data = data;
    state.pods = Array.isArray(data.pods) ? data.pods.filter((p) => p && typeof p.id === "string") : [];
    state.runs = data.runs.filter((r) => r && typeof r.pod_id === "string");
    $("stat-pods").textContent = String(state.pods.length || catalog.length);
    $("stat-runs").textContent = String(state.runs.length);
    $("project-version").textContent = data.project?.version || "1.0.0";
    const spend = state.runs.reduce((sum,run) => sum + (finiteNumber(run.cost_usd) ? run.cost_usd : (Array.isArray(run.models) ? run.models : []).reduce((total,model) => total + (finiteNumber(model.metrics?.api_cost_usd) ? model.metrics.api_cost_usd : 0), 0)), 0);
    $("stat-cost").textContent = spend.toFixed(2);
    $("download-results").disabled = false;
    renderPods(); renderSelects(); renderStudy(data);
    let when = "";
    if (data.generated_at) {const date = new Date(data.generated_at); if (!Number.isNaN(date.valueOf())) when = ` · updated ${new Intl.DateTimeFormat("en-US",{month:"short",day:"numeric",year:"numeric",timeZone:"UTC"}).format(date)} UTC`;}
    setStatus(`${state.runs.length} recorded synthetic example ${state.runs.length === 1 ? "run" : "runs"}${when}`);
  }
  async function loadData() {
    try {const response = await fetch("data.json", {cache:"no-store",credentials:"same-origin"}); if (!response.ok) throw new Error(`HTTP ${response.status}`); populate(await response.json());}
    catch (error) {state.data = null; state.runs = []; $("stat-runs").textContent = "—"; $("download-results").disabled = true; $("study-demo-panel").hidden = true; renderPods(); renderSelects(); setStatus("No generated results are available yet. Run the demo from the quick start, then reload this page.", true); if (location.protocol === "file:") setStatus("Serve this folder over HTTP to load results. Use python -m labbox serve --workspace workspace.", true);}
  }
  async function detectLocal() {
    if (!["localhost","127.0.0.1","::1","[::1]"].includes(location.hostname)) return;
    try {
      const response = await fetch("api/status", {credentials:"same-origin",cache:"no-store"}); if (!response.ok) return;
      const status = await response.json();
      if (status.local === true && typeof status.csrf_token === "string" && status.csrf_token.length) {state.csrfToken = status.csrf_token; $("run-demo").hidden = false; $("runtime-mode").textContent = "Local lab connected · run all six demos here";}
    } catch (_) { /* A static HTTP server is a supported deployment. */ }
  }
  $("pod-search").addEventListener("input", renderPods);
  $("pod-select").addEventListener("change", (event) => selectPod(event.target.value));
  $("metric-select").addEventListener("change", (event) => {state.metric = event.target.value; renderResults();});
  $("run-details").addEventListener("click", showDetails);
  document.querySelectorAll(".dialog-close").forEach((button) => button.addEventListener("click", () => $("details-dialog").close()));
  $("details-dialog").addEventListener("click", (event) => {if (event.target === $("details-dialog")) {const rect = event.target.getBoundingClientRect(); if (event.clientX < rect.left || event.clientX > rect.right || event.clientY < rect.top || event.clientY > rect.bottom) event.target.close();}});
  $("download-results").addEventListener("click", () => {if (!state.data) return; const url = URL.createObjectURL(new Blob([JSON.stringify(state.data,null,2)+"\n"], {type:"application/json"})); const anchor = element("a"); anchor.href = url; anchor.download = "nu-ai-foundry-synthetic-results.json"; document.body.append(anchor); anchor.click(); anchor.remove(); setTimeout(() => URL.revokeObjectURL(url),1000);});
  $("copy-command").addEventListener("click", async () => {
    const text = $("setup-command").textContent;
    try {
      if (navigator.clipboard?.writeText) await navigator.clipboard.writeText(text);
      else {const range = document.createRange(); range.selectNodeContents($("setup-command")); const selection = window.getSelection(); selection.removeAllRanges(); selection.addRange(range); if (!document.execCommand("copy")) throw new Error("copy unavailable"); selection.removeAllRanges();}
      $("copy-command").textContent = "Copied!"; $("copy-status").textContent = "Quick start commands copied to clipboard."; setTimeout(() => {$("copy-command").textContent = "Copy commands";},2200);
    } catch (_) {$("copy-status").textContent = "Automatic copying is unavailable. Select the commands and copy them manually."; $("copy-command").textContent = "Select commands below";}
  });
  $("run-demo").addEventListener("click", async () => {
    if (state.loading || !state.csrfToken) return;
    state.loading = true; $("run-demo").disabled = true; $("run-demo").textContent = "Running demos…"; setStatus("Running six offline experiments. This may take a moment.");
    try {
      const response = await fetch("api/demo", {method:"POST",credentials:"same-origin",headers:{"Content-Type":"application/json","X-CSRF-Token":state.csrfToken},body:JSON.stringify({seed:42})});
      if (!response.ok) {let detail = ""; try {const payload = await response.json(); detail = payload.error || "";} catch (_) {} throw new Error(detail || `HTTP ${response.status}`);}
      const result = await response.json();
      if (result.ok !== true) throw new Error(result.error || "The server did not confirm a completed run");
      await loadData();
    } catch (error) {setStatus(`The local run did not finish: ${error.message}. You can also run the CLI command below.`,true);}
    finally {state.loading = false; $("run-demo").disabled = false; $("run-demo").textContent = "Run all demos ↻";}
  });
  const toggle = document.querySelector(".menu-toggle");
  toggle.addEventListener("click", () => {const open = toggle.getAttribute("aria-expanded") !== "true"; toggle.setAttribute("aria-expanded",String(open)); $("main-nav").classList.toggle("is-open",open);});
  $("main-nav").querySelectorAll("a").forEach((link) => link.addEventListener("click", () => {toggle.setAttribute("aria-expanded","false"); $("main-nav").classList.remove("is-open");}));
  document.addEventListener("keydown", (event) => {if (event.key === "Escape" && toggle.getAttribute("aria-expanded") === "true") {toggle.setAttribute("aria-expanded","false"); $("main-nav").classList.remove("is-open"); toggle.focus();}});
  renderPods(); renderSelects(); loadData(); detectLocal();
})();
