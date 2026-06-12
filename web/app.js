const form = document.querySelector("#detectorForm");
const evidenceGrid = document.querySelector("#evidenceGrid");
const reportVerdict = document.querySelector("#reportVerdict");
const reportSummary = document.querySelector("#reportSummary");
const scoreValue = document.querySelector("#scoreValue");
const scoreRing = document.querySelector("#scoreRing");
const copyReport = document.querySelector("#copyReport");
const saveMonitor = document.querySelector("#saveMonitor");

let currentReportId = "demo-report";

const demoChecks = [
  {
    name: "Thinking signature",
    category: "authenticity",
    score: 94,
    status: "pass",
    evidence: "signature field present in demo evidence",
  },
  {
    name: "Tool calling",
    category: "capability",
    score: 90,
    status: "pass",
    evidence: "tool call structure returned expected IDs",
  },
  {
    name: "Usage accounting",
    category: "protocol",
    score: 88,
    status: "pass",
    evidence: "usage fields were present and plausible",
  },
  {
    name: "Latency stability",
    category: "reliability",
    score: 83,
    status: "warn",
    evidence: "p95 latency is acceptable but should be monitored",
  },
];

function stableSeed(value) {
  let hash = 0;
  for (let index = 0; index < value.length; index += 1) {
    hash = (hash * 31 + value.charCodeAt(index)) >>> 0;
  }
  return hash % 100;
}

function buildDemoReport(data) {
  const seed = stableSeed(`${data.protocol}|${data.base_url}|${data.model}|${data.mode}`);
  const protocolChecks = {
    anthropic: ["Thinking signature", "PDF extraction"],
    openai: ["Backend fingerprint", "Structured output"],
    gemini: ["Thinking metadata", "Structured output"],
  };
  const checks = [
    ...(protocolChecks[data.protocol] || protocolChecks.openai).map((name, index) =>
      makeCheck(name, index + 7, seed)
    ),
    makeCheck("Model consistency", 1, seed),
    makeCheck("Streaming shape", 2, seed),
    makeCheck("Usage accounting", 3, seed),
    makeCheck("Tool calling", 4, seed),
    makeCheck("Latency stability", 5, seed),
  ];
  const score = Math.round(checks.reduce((sum, check) => sum + check.score, 0) / checks.length);
  const verdict = score >= 85 ? "Verified" : score >= 70 ? "Watch" : score >= 50 ? "Marginal" : "Failed";
  return {
    id: `rt-${seed}-${Date.now().toString(36).slice(-5)}`,
    score,
    verdict,
    summary: `${data.base_url} demo report for ${data.model}. Evidence score: ${score}/100.`,
    checks,
  };
}

function makeCheck(name, offset, seed) {
  const bucket = (seed + offset * 19) % 100;
  const category = categoryFor(name);
  if (bucket > 24) {
    return {
      name,
      category,
      score: 88 + (bucket % 8),
      status: "pass",
      evidence: `${name} matched the demo baseline.`,
    };
  }
  if (bucket > 9) {
    return {
      name,
      category,
      score: 64 + (bucket % 8),
      status: "warn",
      evidence: `${name} showed minor drift and should be monitored.`,
    };
  }
  return {
    name,
    category,
    score: 32 + bucket,
    status: "fail",
    evidence: `${name} failed the demo baseline comparison.`,
  };
}

function categoryFor(name) {
  if (["Thinking signature", "Backend fingerprint", "Thinking metadata", "Model consistency"].includes(name)) {
    return "authenticity";
  }
  if (["Tool calling", "PDF extraction", "Structured output"].includes(name)) {
    return "capability";
  }
  if (["Streaming shape", "Usage accounting"].includes(name)) {
    return "protocol";
  }
  return "reliability";
}

function renderReport(report) {
  currentReportId = report.id;
  reportVerdict.textContent = report.verdict;
  reportSummary.textContent = report.summary;
  scoreValue.textContent = report.score;
  scoreRing.style.borderColor = colorForScore(report.score);
  evidenceGrid.innerHTML = "";

  report.checks.forEach((check) => {
    const item = document.createElement("article");
    item.className = "evidence-item";
    item.innerHTML = `
      <div class="evidence-meta">
        <span>${check.category}</span>
        <strong>${check.score}</strong>
      </div>
      <h4>${check.name}</h4>
      <p>${check.evidence}</p>
    `;
    evidenceGrid.appendChild(item);
  });
}

function colorForScore(score) {
  if (score >= 85) return "#12824c";
  if (score >= 70) return "#9a6a05";
  return "#bb2e2e";
}

form.addEventListener("submit", (event) => {
  event.preventDefault();
  const formData = new FormData(form);
  const data = Object.fromEntries(formData.entries());
  reportVerdict.textContent = "Running";
  reportSummary.textContent = "Collecting demo evidence across authenticity, capability, protocol, and reliability.";

  window.setTimeout(() => {
    renderReport(buildDemoReport(data));
  }, 450);
});

copyReport.addEventListener("click", async () => {
  try {
    await navigator.clipboard.writeText(currentReportId);
    copyReport.textContent = "Copied";
  } catch (error) {
    copyReport.textContent = currentReportId;
  }
  window.setTimeout(() => {
    copyReport.textContent = "Copy report ID";
  }, 1400);
});

saveMonitor.addEventListener("click", () => {
  saveMonitor.textContent = "Saved concept";
  window.setTimeout(() => {
    saveMonitor.textContent = "Save for monitoring";
  }, 1400);
});

renderReport({
  id: "rt-demo",
  score: 92,
  verdict: "Verified",
  summary: "Demo report for a healthy Claude relay. Run the form to generate another deterministic concept report.",
  checks: demoChecks,
});
