from flask import Flask, render_template_string, request, jsonify
import osmnx as ox
import networkx as nx
import folium

# Tải sẵn bản đồ Đống Đa
print("🔍 Đang tải dữ liệu bản đồ Đống Đa...")
G = ox.graph_from_place("Dong Da, Hanoi, Vietnam", network_type="drive")
print("✅ Bản đồ đã sẵn sàng!")

# --- Cấu hình Flask ---
app = Flask(__name__)

# HTML template (giao diện web)
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8"/>
    <title>Bản đồ tìm đường - Đống Đa</title>
    <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css"/>
    <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
    <style>
        #map { height: 100vh; width: 100vw; }
    </style>
</head>
<body>
<div id="map"></div>
<script>
    var map = L.map('map').setView([21.021, 105.83], 15);
    L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
        attribution: '© OpenStreetMap contributors'
    }).addTo(map);

    var startMarker = null;
    var endMarker = null;
    var routeLine = null;

    function onMapClick(e) {
        if (!startMarker) {
            startMarker = L.marker(e.latlng, {icon: L.icon({iconUrl:'https://maps.google.com/mapfiles/ms/icons/green-dot.png'})}).addTo(map)
                .bindPopup("Điểm bắt đầu").openPopup();
        } else if (!endMarker) {
            endMarker = L.marker(e.latlng, {icon: L.icon({iconUrl:'https://maps.google.com/mapfiles/ms/icons/red-dot.png'})}).addTo(map)
                .bindPopup("Điểm đến").openPopup();

            fetch('/route', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    start: startMarker.getLatLng(),
                    end: endMarker.getLatLng()
                })
            })
            .then(r => r.json())
            .then(data => {
                if (data.error) {
                    alert(data.error);
                } else {
                    if (routeLine) map.removeLayer(routeLine);
                    routeLine = L.polyline(data.route, {color: 'blue', weight: 5}).addTo(map);
                    map.fitBounds(routeLine.getBounds());
                }
            });
        } else {
            // Reset nếu click lần 3
            map.removeLayer(startMarker);
            map.removeLayer(endMarker);
            if (routeLine) map.removeLayer(routeLine);
            startMarker = null;
            endMarker = null;
        }
    }

    map.on('click', onMapClick);
</script>
</body>
</html>
"""

# --- Trang chính ---
@app.route("/")
def index():
    return render_template_string(HTML_TEMPLATE)

# --- Xử lý tính toán đường đi ---
@app.route("/route", methods=["POST"])
def route():
    data = request.get_json()
    start = data["start"]
    end = data["end"]

    try:
        orig = ox.distance.nearest_nodes(G, start["lng"], start["lat"])
        dest = ox.distance.nearest_nodes(G, end["lng"], end["lat"])
        path = nx.shortest_path(G, orig, dest, weight="length")

        route_coords = [(G.nodes[n]['y'], G.nodes[n]['x']) for n in path]
        return jsonify({"route": route_coords})
    except Exception as e:
        return jsonify({"error": str(e)})

if __name__ == "__main__":
    print("🌐 Mở trình duyệt tại: http://127.0.0.1:5000")
    app.run(debug=False)
