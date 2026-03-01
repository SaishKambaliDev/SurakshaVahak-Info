async function loadRisks() {
    const response = await fetch('http://localhost:8000/analyze');
    const data = await response.json();
    const container = document.getElementById('dashboard');
    container.innerHTML = '';

    data.forEach(item => {
        const div = document.createElement('div');
        div.className = `card ${item.risk_score > 50 ? 'high-risk' : ''}`;
        div.innerHTML = `
            <h3>${item.location} (${item.type})</h3>
            <p class="score">Risk Score: ${item.risk_score}/100</p>
            <ul>${item.warnings.map(w => `<li>⚠️ ${w}</li>`).join('')}</ul>
        `;
        container.appendChild(div);
    });
}
loadRisks();