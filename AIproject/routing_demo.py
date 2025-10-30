import osmnx as ox
import networkx as nx
import folium

# Cấu hình hiển thị
ox.settings.log_console = True

print("🔍 Đang tải bản đồ phường Đống Đa, Hà Nội...")

# Tải dữ liệu đường ô tô
G = ox.graph_from_place("Dong Da, Hanoi, Vietnam", network_type="drive")

print("✅ Đã tải xong bản đồ!")
print("Số nút:", len(G.nodes), "| Số cạnh:", len(G.edges))



# Tạo 2 điểm bất kỳ trong Đống Đa (lat, lon)
A = (21.0181, 105.8295)  # Gần ĐH Công Đoàn
B = (21.0243, 105.8329)  # Gần Văn Miếu

print("🧭 Đang tìm đường đi ngắn nhất...")

# Lấy node gần nhất với A và B
orig = ox.distance.nearest_nodes(G, X=A[1], Y=A[0])
dest = ox.distance.nearest_nodes(G, X=B[1], Y=B[0])

# Tìm đường ngắn nhất theo chiều dài (m)
route = nx.shortest_path(G, orig, dest, weight="length")

print(f"✅ Đã tìm thấy tuyến đường gồm {len(route)} đoạn.")



# Lấy tọa độ của từng node trong tuyến đường
route_coords = [(G.nodes[n]["y"], G.nodes[n]["x"]) for n in route]

# Tạo bản đồ Folium tại trung tâm điểm A
m = folium.Map(location=A, zoom_start=15)

# Vẽ đường đi
folium.PolyLine(
    route_coords,
    color="blue",
    weight=5,
    opacity=0.8,
    tooltip="Tuyến đường ngắn nhất"
).add_to(m)

# Đánh dấu điểm đầu và cuối
folium.Marker(A, tooltip="Điểm A", icon=folium.Icon(color="green")).add_to(m)
folium.Marker(B, tooltip="Điểm B", icon=folium.Icon(color="red")).add_to(m)

# Lưu bản đồ ra file HTML
m.save("dongda_route.html")

print("💾 Đã lưu bản đồ thành công! Mở file dongda_route.html để xem.")

