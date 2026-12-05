
function escapeHTML(value) {
    return String(value ?? "").replace(/[&<>"']/g, char => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#39;"
    })[char]);
}

function getSeverityClass(severity) {
    return String(severity || "").toLowerCase();
}

async function analyzeTranscript() {
    const transcript = document.getElementById("transcript").value;
    const result = document.getElementById("result");

    if (!transcript.trim()) {
        result.textContent = "Please enter a transcript first.";
        return;
    }

    result.innerHTML = "<p>Analyzing conversation...</p>";

    try {
        const response = await fetch("/api/analyze", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ transcript })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.message || "Analysis failed");
        }

        const risk = data.risk || {};
        const violations = data.violations || [];
        const score = Math.max(0, Math.min(100, Number(risk.risk_score) || 0));
        const level = escapeHTML(risk.risk_level || "UNKNOWN");

        const violationCards = violations.length
            ? violations.map(v => `
                <div class="violation-card">
                    <div>
                        <strong>${escapeHTML(
                            String(v.policy || "").replaceAll("_", " ")
                        )}</strong>
                        <p>Policy violation detected</p>
                    </div>
                    <span class="severity-badge ${getSeverityClass(v.severity)}">
                        ${escapeHTML(v.severity)}
                    </span>
                </div>
            `).join("")
            : `<p class="no-violations">No policy violations detected.</p>`;

        result.innerHTML = `
            <div class="results-heading">
                <div>
                    <span class="section-eyebrow">ANALYSIS REPORT</span>
                    <h3>Analysis Results</h3>
                </div>
                <span class="risk-badge ${getSeverityClass(level)}">
                    ${level} RISK
                </span>
            </div>

            <div class="risk-summary">
                <div class="risk-score">
                    <span class="result-label">Overall Risk Score</span>
                    <strong>${score}<small>/100</small></strong>
                    <div class="risk-progress">
                        <div style="width: ${score}%"></div>
                    </div>
                </div>

                <div class="risk-stat">
                    <span class="result-label">Risk Level</span>
                    <strong>${level}</strong>
                </div>

                <div class="risk-stat">
                    <span class="result-label">Violations Found</span>
                    <strong>${violations.length}</strong>
                </div>
            </div>

            <div class="violations-section">
                <h4>Detected Policy Violations</h4>
                ${violationCards}
            </div>

            <p class="audit-note">
                Analysis ID: ${escapeHTML(data.analysis_id || "N/A")}
                · Transcript hash stored for audit tracking
            </p>
        `;

        await loadAuditHistory();

    } catch (error) {
        result.textContent = "Error: " + error.message;
    }
}

async function loadAuditHistory() {
    const container = document.getElementById("history-result");

    if (!container) return;

    container.textContent = "Loading audit history...";

    try {
        const response = await fetch("/api/history");
        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.message || "Unable to load history");
        }

        if (!data.history || data.history.length === 0) {
            container.innerHTML = "<p>No previous analyses found.</p>";
            return;
        }

        let html = `
            <h3>Audit Records</h3>
            <p class="history-count">
                ${escapeHTML(data.total)} analysis records available
            </p>
            <div class="table-wrapper">
            <table>
                <thead>
                    <tr>
                        <th>ID</th>
                        <th>Date</th>
                        <th>Risk Score</th>
                        <th>Risk Level</th>
                        <th>Violations</th>
                        <th>Detected Policies</th>
                    </tr>
                </thead>
                <tbody>
        `;

        data.history.forEach(record => {
            const policies = (record.violations || [])
                .map(v => escapeHTML(v.policy))
                .join(", ");

            html += `
                <tr>
                    <td>${escapeHTML(record.id)}</td>
                    <td>${escapeHTML(
                        new Date(record.created_at).toLocaleString()
                    )}</td>
                    <td>${escapeHTML(record.risk_score)}/100</td>
                    <td>${escapeHTML(record.risk_level)}</td>
                    <td>${escapeHTML(record.total_violations)}</td>
                    <td>${policies || "None"}</td>
                </tr>
            `;
        });

        html += "</tbody></table></div>";
        container.innerHTML = html;

    } catch (error) {
        container.textContent = "Unable to load history: " + error.message;
    }
}
