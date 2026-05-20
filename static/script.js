// --- Attack Counts by Port Chart ---
const ctxAttack = document.getElementById("attackChart").getContext("2d");
new Chart(ctxAttack, {
    type: "bar",
    data: {
        labels: ports,
        datasets: [{
            label: "Attack Counts",
            data: counts,
            backgroundColor: "rgba(255, 99, 132, 0.6)"
        }]
    },
    options: {
        responsive: true,
        plugins: {
            legend: { display: false },
            tooltip: {
                callbacks: {
                    label: function(context) {
                        return `Port ${context.label}: ${context.raw} attacks`;
                    }
                }
            }
        }
    }
});

// --- Unique IP Distribution Chart ---
const ctxIP = document.getElementById("ipChart").getContext("2d");
const ipCounts = {};
ips.forEach(ip => { ipCounts[ip] = (ipCounts[ip] || 0) + 1; });
new Chart(ctxIP, {
    type: "pie",
    data: {
        labels: Object.keys(ipCounts),
        datasets: [{
            data: Object.values(ipCounts),
            backgroundColor: ["#ff6384","#36a2eb","#cc65fe","#ffce56"]
        }]
    }
});

// --- Attack Trend Chart ---
const ctxTrend = document.getElementById("trendChart").getContext("2d");
new Chart(ctxTrend, {
    type: "line",
    data: {
        labels: ["Day 1","Day 2","Day 3","Day 4","Day 5"],
        datasets: [{
            label: "Attack Trend",
            data: [12,19,3,5,2],
            borderColor: "rgba(75,192,192,1)",
            fill: false
        }]
    }
});

// --- Severity Levels ---
function getSeverity(type) {
    if (type.includes("Port Scan")) return "🟠 Medium";
    if (type.includes("Suspicious")) return "🟠 Medium";
    if (type.includes("Foreign")) return "🟢 Low";
    if (type.includes("High Volume")) return "🔴 Critical";
    if (type.includes("ML")) return "🔴 Critical";
    return "🟢 Low";
}

// --- Color helper for text ---
function getAttackColor(type) {
    if (type.includes("Port Scan")) return "red";
    if (type.includes("Suspicious")) return "orange";
    if (type.includes("Foreign")) return "blue";
    if (type.includes("High Volume")) return "violet";
    if (type.includes("ML")) return "green";
    return "black";
}

// --- Live Attack Feed ---
function addToFeed(ip, place, type) {
    const feedList = document.getElementById("feedList");
    const li = document.createElement("li");
    li.textContent = `Attack from ${ip} (${place}) → ${type} [${getSeverity(type)}]`;
    li.style.color = getAttackColor(type);
    feedList.prepend(li);
}

// --- Attack Timeline ---
function addToTimeline(ip, type) {
    const timeline = document.getElementById("timeline");
    const li = document.createElement("li");
    const now = new Date();
    const timeStr = now.toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'});
    li.textContent = `${timeStr} → ${ip} (${type})`;
    timeline.prepend(li);
    if (timeline.children.length > 20) {
        timeline.removeChild(timeline.lastChild);
    }
}

// --- Leaflet Map + Heatmap (Light Style) ---
const map = L.map("map").setView([26.8467, 80.9462], 5); // Default India view
L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
    attribution: "© OpenStreetMap contributors"
}).addTo(map);

let currentMarker = null;
const heat = L.heatLayer([], {radius: 25}).addTo(map);

// --- Legend Control ---
const legend = L.control({ position: "bottomright" });
legend.onAdd = function (map) {
    const div = L.DomUtil.create("div", "info legend");
    div.innerHTML = `
      <h4>Attack Types</h4>
      <i style="background:red; width:15px; height:15px; display:inline-block;"></i> Port Scan<br>
      <i style="background:orange; width:15px; height:15px; display:inline-block;"></i> Suspicious IP<br>
      <i style="background:blue; width:15px; height:15px; display:inline-block;"></i> Foreign Region<br>
      <i style="background:violet; width:15px; height:15px; display:inline-block;"></i> High Volume<br>
      <i style="background:green; width:15px; height:15px; display:inline-block;"></i> ML Flagged
    `;
    return div;
};
legend.addTo(map);

// --- Real-time Alerts & Recommendations Polling ---
async function fetchAlerts() {
    try {
        const response = await fetch("/alerts");
        const data = await response.json();

        // Alerts
        const alertsPanel = document.getElementById("alertsPanel");
        alertsPanel.innerHTML = "";
        if (data.alerts.length > 0) {
            const ul = document.createElement("ul");
            data.alerts.forEach(alert => {
                const li = document.createElement("li");
                li.className = "alert-item";
                li.textContent = alert;
                ul.appendChild(li);
            });
            alertsPanel.appendChild(ul);
        } else {
            alertsPanel.innerHTML = "<p class='no-alerts'>No active alerts</p>";
        }

        // Recommendations
        const recList = document.getElementById("recommendations");
        recList.innerHTML = "";
        if (data.recommendations.length > 0) {
            data.recommendations.forEach(rec => {
                const li = document.createElement("li");
                li.textContent = rec;
                recList.appendChild(li);
            });
        } else {
            recList.innerHTML = "<p class='no-alerts'>No recommendations</p>";
        }

        // ✅ Update Feed, Timeline, Map
        if (data.attack_location) {
            const type = data.attack_location.type;

            // Remove old marker
            if (currentMarker) {
                map.removeLayer(currentMarker);
            }

            // Add new marker
            currentMarker = L.marker(
                [data.attack_location.lat, data.attack_location.lon]
            ).addTo(map)
             .bindPopup(
                `<span style="color:${getAttackColor(type)}; font-weight:bold;">
                 Attack from ${data.attack_location.ip}<br>
                 Location: ${data.attack_location.place}<br>
                 Type: ${type} [${getSeverity(type)}]
                 </span>`
             ).openPopup();

            // Add heatmap point
            heat.addLatLng([data.attack_location.lat, data.attack_location.lon]);

            // Add to live feed + timeline
            addToFeed(data.attack_location.ip, data.attack_location.place, type);
            addToTimeline(data.attack_location.ip, type);

            // Auto zoom to attack region
            map.setView([data.attack_location.lat, data.attack_location.lon], 4);
        }
    } catch (err) {
        console.error("Error fetching alerts:", err);
    }
}

fetchAlerts();
setInterval(fetchAlerts, 5000);









