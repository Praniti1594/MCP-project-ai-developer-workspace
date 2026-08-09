const output = document.getElementById("output");

const BASE_URL = "http://127.0.0.1:9000";


// =========================
// FILES
// =========================

document.getElementById("files").onclick = async () => {

    const res = await fetch(`${BASE_URL}/files`);
    const data = await res.json();

    output.innerHTML = `
        <h2>📁 Project Files</h2>

        <div class="file-list">
            ${
                data.files.map(file => `
                    <div class="file-item">
                        <span>${file}</span>

                        <button
                            class="delete-btn"
                            onclick="deleteFile('${file}')"
                        >
                            🗑 Delete
                        </button>
                    </div>
                `).join("")
            }
        </div>
    `;
};


// =========================
// GIT STATUS
// =========================

document.getElementById("git").onclick = async () => {

    const res = await fetch(`${BASE_URL}/git-status`);
    const data = await res.json();

    output.innerHTML = `
        <h2>🟢 Modified Files</h2>

        ${
            data.modified_files.length
                ? data.modified_files
                    .map(f => `<div class="file-item">${f}</div>`)
                    .join("")
                : "No modified files."
        }
    `;
};


// =========================
// COMMITS
// =========================

document.getElementById("commits").onclick = async () => {

    const res = await fetch(`${BASE_URL}/recent-commits`);
    const data = await res.json();

    let html = `
        <h2>📝 Recent Commits</h2>
    `;

    data.commits.forEach(commit => {

        html += `
            <div class="file-item">
                ${commit.message}
            </div>
        `;

    });

    output.innerHTML = html;
};


// =========================
// SUMMARY
// =========================

document.getElementById("summary").onclick = async () => {

    const res = await fetch(`${BASE_URL}/summary`);
    const data = await res.json();

    output.innerHTML = `
        <h2>📄 Project Summary</h2>

        <pre>${data.summary}</pre>
    `;
};


// =========================
// SEARCH
// =========================

async function searchFiles() {

    const keyword =
        document.getElementById("searchKeyword").value;

    const res = await fetch(
        `${BASE_URL}/search?keyword=${encodeURIComponent(keyword)}`
    );

    const data = await res.json();

    output.innerHTML = `
        <h2>🔍 Search Results</h2>

        ${
            data.results.length
                ? data.results
                    .map(
                        file => `
                            <div class="file-item">
                                ${file}
                            </div>
                        `
                    )
                    .join("")
                : "No matching files found."
        }
    `;
}


// delete files
async function deleteFile(path) {

    const ok = confirm(`Delete ${path}?`);

    if (!ok) return;

    const res = await fetch(`${BASE_URL}/delete-file`, {
        method: "DELETE",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            path: path
        })
    });

    const data = await res.json();

    alert(data.result);

    // Refresh file list
    document.getElementById("files").click();
}
loadFiles();


// =========================
// READ FILE
// =========================

async function readProjectFile() {

    const path =
        document.getElementById("filename").value;

    const res = await fetch(
        `${BASE_URL}/read-file?path=${encodeURIComponent(path)}`
    );

    const data = await res.json();

    output.innerHTML = `
        <h2>📄 ${path}</h2>

        <pre>${data.content}</pre>
    `;
}


// =========================
// AI AGENT
// =========================

document.getElementById("ask-ai").onclick = async () => {

    const prompt =
        document.getElementById("prompt").value;

    if (!prompt.trim()) {

        alert("Please enter a prompt.");

        return;
    }

    output.innerHTML = `
        <h2>🤖 Mini DevPilot</h2>
        <p>Thinking...</p>
    `;

    try {

       const res = await fetch(
    `${BASE_URL}/agent`,
    {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            prompt: prompt
        })
    }
);

if (!res.ok) {

    const text = await res.text();

    throw new Error(text);

}

const data = await res.json();

        output.innerHTML = `
            <h2>🤖 AI Response</h2>

            <pre>${
                typeof data.result === "string"
                    ? data.result
                    : JSON.stringify(data.result, null, 2)
            }</pre>
        `;

    }

catch (err) {

    console.error(err);

    output.innerHTML = `
        <h2>❌ Error</h2>

        <pre>${err.message}</pre>
    `;

}

};