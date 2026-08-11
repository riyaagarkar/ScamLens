const jobInput = document.getElementById("jobInput");
const charCount = document.getElementById("charCount");
const analyzeBtn = document.getElementById("analyzeBtn");


// =====================================================
// CHARACTER COUNTER
// =====================================================

if (jobInput && charCount) {

    jobInput.addEventListener("input", function () {

        charCount.textContent =
            `${jobInput.value.length} / 5000 characters`;

    });

}


// =====================================================
// ANALYZE BUTTON
// =====================================================

if (analyzeBtn) {

    analyzeBtn.addEventListener(
        "click",
        analyzeJob
    );

}


// =====================================================
// MAIN ANALYSIS FUNCTION
// =====================================================

async function analyzeJob() {

    const text =
        jobInput.value.trim();


    if (!text) {

        alert(
            "Please paste a job posting, recruiter message or URL."
        );

        return;

    }


    if (text.length > 5000) {

        alert(
            "Please keep the input below 5000 characters."
        );

        return;

    }


    analyzeBtn.disabled = true;

    analyzeBtn.textContent =
        "🔍 Analyzing...";


    try {

        const response =
            await fetch(
                "/analyze",
                {

                    method: "POST",

                    headers: {
                        "Content-Type":
                            "application/json"
                    },

                    body: JSON.stringify({

                        job_text: text

                    })

                }
            );


        const result =
            await response.json();


        if (!response.ok ||
            !result.success) {

            alert(
                result.message ||
                "Analysis failed."
            );

            return;

        }


        // Show all results

        updateRiskAssessment(
            result
        );

        updateSafetyAdvice(
            result
        );

        updateAIAnalysis(
            result
        );

        updateURLAnalysis(
            text
        );

        updateCompanyVerification(
            result.company_verification
        );


        // Refresh dashboard

        loadDashboard();


        // Scroll to results

        const results =
            document.getElementById(
                "analysisResults"
            );


        if (results) {

            results.scrollIntoView({
                behavior: "smooth"
            });

        }


    }

    catch (error) {

        console.error(
            "Analysis error:",
            error
        );


        alert(
            "Something went wrong. Check the Flask terminal."
        );

    }

    finally {

        analyzeBtn.disabled =
            false;

        analyzeBtn.textContent =
            "🔍 Analyze Job";

    }

}


// =====================================================
// RISK ASSESSMENT
// =====================================================

function updateRiskAssessment(result) {

    const riskScore =
        document.getElementById(
            "riskScore"
        );


    const riskLevel =
        document.getElementById(
            "riskLevel"
        );


    const riskIcon =
        document.getElementById(
            "riskIcon"
        );


    const scamPattern =
        document.getElementById(
            "scamPattern"
        );


    const redFlags =
        document.getElementById(
            "redFlags"
        );


    // Score

    if (riskScore) {

        riskScore.textContent =
            `${result.risk_score} / 100`;

    }


    // Risk level

    if (riskLevel) {

        riskLevel.textContent =
            result.risk_level;

        riskLevel.className =
            `risk-${result.risk_level.toLowerCase()}`;

    }


    // Icon

    if (riskIcon) {

        if (
            result.risk_level === "HIGH"
        ) {

            riskIcon.textContent =
                "🔴";

        }

        else if (
            result.risk_level === "MEDIUM"
        ) {

            riskIcon.textContent =
                "🟡";

        }

        else {

            riskIcon.textContent =
                "🟢";

        }

    }


    // Scam pattern

    if (scamPattern) {

        scamPattern.textContent =
            result.scam_pattern;

    }


    // Red flags

    if (redFlags) {

        redFlags.innerHTML = "";


        if (
            !result.red_flags ||
            result.red_flags.length === 0
        ) {

            redFlags.innerHTML = `

                <li class="safe-flag">

                    <span>✅</span>

                    No major scam indicators detected.

                </li>

            `;

        }

        else {

            result.red_flags.forEach(
                function (flag) {

                    const li =
                        document.createElement(
                            "li"
                        );


                    li.innerHTML = `

                        <span>🚩</span>

                        ${escapeHTML(flag)}

                    `;


                    redFlags.appendChild(
                        li
                    );

                }
            );

        }

    }

}


// =====================================================
// SAFETY ADVICE
// =====================================================

function updateSafetyAdvice(result) {

    const safetyAdvice =
        document.getElementById(
            "safetyAdvice"
        );


    if (!safetyAdvice) {

        return;

    }


    safetyAdvice.innerHTML = "";


    const advice =
        result.safety_advice || [];


    advice.forEach(
        function (item) {

            const li =
                document.createElement(
                    "li"
                );


            li.innerHTML = `

                <span>🛡️</span>

                ${escapeHTML(item)}

            `;


            safetyAdvice.appendChild(
                li
            );

        }
    );

}


// =====================================================
// AI ANALYSIS
// =====================================================

function updateAIAnalysis(result) {

    const ai =
        result.ai;


    const assessment =
        document.getElementById(
            "aiAssessment"
        );


    const explanation =
        document.getElementById(
            "aiExplanation"
        );


    const recommendation =
        document.getElementById(
            "aiRecommendation"
        );


    const confidence =
        document.getElementById(
            "aiConfidence"
        );


    if (!ai) {

        return;

    }


    if (assessment) {

        assessment.textContent =
            ai.assessment ||
            "AI unavailable";

    }


    if (explanation) {

        explanation.textContent =
            ai.explanation ||
            "AI analysis unavailable.";

    }


    if (recommendation) {

        recommendation.textContent =
            ai.recommendation ||
            "Verify the employer independently.";

    }


    if (confidence) {

        confidence.textContent =
            ai.confidence ||
            "Unavailable";

    }

}


// =====================================================
// URL SAFETY ANALYSIS
// =====================================================

function updateURLAnalysis(text) {

    const urlSafety =
        document.getElementById(
            "urlSafety"
        );


    if (!urlSafety) {

        return;

    }


    const urlRegex =
        /https?:\/\/[^\s]+/gi;


    const urls =
        text.match(urlRegex);


    if (!urls) {

        urlSafety.innerHTML = `

            <div class="url-safe">

                ℹ️

                <p>
                    No URL detected in the submitted content.
                </p>

            </div>

        `;

        return;

    }


    let output = "";


    urls.forEach(
        function (rawUrl) {

            const url =
                rawUrl.replace(
                    /[.,)\]]+$/,
                    ""
                );


            const lower =
                url.toLowerCase();


            const suspiciousExtensions = [

                ".xyz",
                ".top",
                ".click",
                ".buzz",
                ".tk",
                ".ml",
                ".ga",
                ".cf"

            ];


            const suspiciousKeywords = [

                "payment",
                "registration",
                "selection",
                "verify",
                "claim",
                "reward",
                "urgent"

            ];


            const badExtension =
                suspiciousExtensions.some(
                    function (extension) {

                        return lower.includes(
                            extension
                        );

                    }
                );


            const badKeyword =
                suspiciousKeywords.some(
                    function (keyword) {

                        return lower.includes(
                            keyword
                        );

                    }
                );


            if (
                badExtension ||
                badKeyword
            ) {

                output += `

                    <div class="url-danger">

                        <h4>
                            ⚠️ Potentially suspicious URL detected
                        </h4>

                        <p>
                            ${escapeHTML(url)}
                        </p>

                        <small>
                            This URL contains signals
                            that require additional verification.
                        </small>

                    </div>

                `;

            }

            else {

                output += `

                    <div class="url-safe">

                        <h4>
                            🟢 No obvious URL red flags detected
                        </h4>

                        <p>
                            ${escapeHTML(url)}
                        </p>

                        <small>
                            Always verify the employer
                            independently.
                        </small>

                    </div>

                `;

            }

        }
    );


    urlSafety.innerHTML =
        output;

}


// =====================================================
// COMPANY VERIFICATION
// =====================================================

function updateCompanyVerification(data) {

    const section =
        document.getElementById(
            "companyVerification"
        );


    const content =
        document.getElementById(
            "companyVerificationContent"
        );


    if (!section ||
        !content ||
        !data) {

        return;

    }


    let icon = "⚠️";


    if (
        data.status_class === "danger"
    ) {

        icon = "🚨";

    }


    let checks = "";


    if (
        data.checks &&
        data.checks.length
    ) {

        data.checks.forEach(
            function (check) {

                checks += `

                    <li>

                        <span>✓</span>

                        ${escapeHTML(check)}

                    </li>

                `;

            }
        );

    }


    content.innerHTML = `

        <div class="verification-status">

            <span>
                ${icon}
            </span>

            <strong>
                ${escapeHTML(data.status)}
            </strong>

        </div>


        <div class="verification-info">

            <p>

                🏢

                <strong>
                    Company / Domain:
                </strong>

                ${escapeHTML(data.company)}

            </p>


            <p>

                🌐

                <strong>
                    Submitted Website:
                </strong>

                ${escapeHTML(data.website)}

            </p>

        </div>


        <p class="verification-message">

            ${escapeHTML(data.message)}

        </p>


        <h4>
            🔎 Verification Checklist
        </h4>


        <ul class="verification-checks">

            ${checks}

        </ul>


        <div class="verification-warning">

            🛡️

            <strong>
                Safety Reminder:
            </strong>

            A website alone does not prove that
            a recruitment opportunity is legitimate.
            Always verify the company independently.

        </div>

    `;

}


// =====================================================
// DASHBOARD
// =====================================================

async function loadDashboard() {

    try {

        const response =
            await fetch(
                "/history"
            );


        if (!response.ok) {

            return;

        }


        const data =
            await response.json();


        if (data.success) {

            updateDashboard(
                data.analyses
            );

        }

    }

    catch (error) {

        console.error(
            "Dashboard error:",
            error
        );

    }

}


// =====================================================
// UPDATE DASHBOARD
// =====================================================

function updateDashboard(analyses) {

    analyses =
        analyses || [];


    let high = 0;

    let medium = 0;

    let low = 0;


    analyses.forEach(
        function (item) {

            if (
                item.risk_level === "HIGH"
            ) {

                high++;

            }

            else if (
                item.risk_level === "MEDIUM"
            ) {

                medium++;

            }

            else {

                low++;

            }

        }
    );


    setText(
        "totalAnalyses",
        analyses.length
    );


    setText(
        "highRisk",
        high
    );


    setText(
        "mediumRisk",
        medium
    );


    setText(
        "lowRisk",
        low
    );


    setText(
        "distributionHigh",
        high
    );


    setText(
        "distributionMedium",
        medium
    );


    setText(
        "distributionLow",
        low
    );


    displayHistory(
        analyses
    );

}


// =====================================================
// HISTORY
// =====================================================

function displayHistory(analyses) {

    const historyList =
        document.getElementById(
            "historyList"
        );


    if (!historyList) {

        return;

    }


    if (
        !analyses ||
        analyses.length === 0
    ) {

        historyList.innerHTML = `

            <div class="history-empty">

                No analysis history yet.

            </div>

        `;

        return;

    }


    historyList.innerHTML = "";


    analyses
        .slice(0, 10)
        .forEach(
            function (item) {

                let icon = "🟢";


                if (
                    item.risk_level === "HIGH"
                ) {

                    icon = "🔴";

                }

                else if (
                    item.risk_level === "MEDIUM"
                ) {

                    icon = "🟡";

                }


                const div =
                    document.createElement(
                        "div"
                    );


                div.className =
                    "history-item";


                div.innerHTML = `

                    <div class="history-risk">

                        ${icon}

                        <strong>
                            ${escapeHTML(
                                item.risk_level
                            )}
                        </strong>

                    </div>


                    <div class="history-details">

                        <strong>

                            ${escapeHTML(
                                item.scam_pattern
                            )}

                        </strong>

                        <small>

                            ${escapeHTML(
                                item.created_at
                            )}

                        </small>

                    </div>


                    <div class="history-score">

                        ${item.risk_score}/100

                    </div>


                    <button
                        class="delete-analysis"
                        onclick="deleteAnalysis(${item.id})"
                    >

                        🗑️

                    </button>

                `;


                historyList.appendChild(
                    div
                );

            }
        );

}


// =====================================================
// DELETE SINGLE ANALYSIS
// =====================================================

async function deleteAnalysis(id) {

    const confirmed =
        confirm(
            "Delete this analysis?"
        );


    if (!confirmed) {

        return;

    }


    try {

        const response =
            await fetch(
                `/delete-analysis/${id}`,
                {
                    method: "DELETE"
                }
            );


        const result =
            await response.json();


        if (result.success) {

            loadDashboard();

        }

        else {

            alert(
                result.message ||
                "Unable to delete analysis."
            );

        }

    }

    catch (error) {

        console.error(
            error
        );

        alert(
            "Unable to delete analysis."
        );

    }

}


// =====================================================
// CLEAR ALL HISTORY
// =====================================================

const clearHistoryBtn =
    document.getElementById(
        "clearHistoryBtn"
    );


if (clearHistoryBtn) {

    clearHistoryBtn.addEventListener(
        "click",
        async function () {

            const confirmed =
                confirm(
                    "Are you sure you want to clear all analysis history?"
                );


            if (!confirmed) {

                return;

            }


            try {

                const response =
                    await fetch(
                        "/clear-history",
                        {
                            method: "DELETE"
                        }
                    );


                const result =
                    await response.json();


                if (result.success) {

                    loadDashboard();

                    alert(
                        "Analysis history cleared."
                    );

                }

                else {

                    alert(
                        "Unable to clear history."
                    );

                }

            }

            catch (error) {

                console.error(
                    error
                );

                alert(
                    "Unable to clear history."
                );

            }

        }
    );

}


// =====================================================
// VIEW FULL HISTORY
// =====================================================

const viewHistoryBtn =
    document.getElementById(
        "viewHistoryBtn"
    );


if (viewHistoryBtn) {

    viewHistoryBtn.addEventListener(
        "click",
        function () {

            const history =
                document.getElementById(
                    "historyList"
                );


            if (history) {

                history.scrollIntoView({
                    behavior: "smooth"
                });

            }

        }
    );

}


// =====================================================
// HELPER
// =====================================================

function setText(
    id,
    value
) {

    const element =
        document.getElementById(
            id
        );


    if (element) {

        element.textContent =
            value;

    }

}


// =====================================================
// SECURITY: ESCAPE HTML
// =====================================================

function escapeHTML(value) {

    if (
        value === null ||
        value === undefined
    ) {

        return "";

    }


    return String(value)

        .replace(
            /&/g,
            "&amp;"
        )

        .replace(
            /</g,
            "&lt;"
        )

        .replace(
            />/g,
            "&gt;"
        )

        .replace(
            /"/g,
            "&quot;"
        )

        .replace(
            /'/g,
            "&#039;"
        );

}


// =====================================================
// INITIAL LOAD
// =====================================================

document.addEventListener(
    "DOMContentLoaded",
    function () {

        loadDashboard();

    }
);