async function updateStats() {
    try {
        let response = await fetch("/api/stats");
        let data = await response.json();

        document.getElementById("cpu").textContent = data.cpu;
        document.getElementById("ram").textContent = data.ram.percent;
        document.getElementById("uptime").textContent = data.uptime;

    } catch (err) {
        console.log("API error:", err);
    }
}

setInterval(updateStats, 1000);
updateStats();
