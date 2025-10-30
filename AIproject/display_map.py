import osmnx as ox
import folium
import webbrowser

# Tên địa điểm bạn muốn khoanh vùng
place_name = "Dong Da, Hanoi, Vietnam"

print(f"🔍 Đang tải ranh giới (đa giác) của '{place_name}'...")

# 1. Lấy GeoDataFrame chứa đa giác ranh giới
# Đây là thay đổi chính: dùng geocode_to_gdf
try:
    gdf = ox.geocode_to_gdf(place_name)
    print("✅ Đã tải xong ranh giới.")
except Exception as e:
    print(f"❌ Lỗi: Không thể tìm thấy ranh giới cho '{place_name}'. Lỗi: {e}")
    exit()

# 2. Tạo bản đồ Folium
# Lấy tâm của đa giác để căn giữa bản đồ
center_lat = gdf.geometry.unary_union.centroid.y
center_lon = gdf.geometry.unary_union.centroid.x

m = folium.Map(location=[center_lat, center_lon], zoom_start=13) # Zoom 13 để thấy rõ toàn quận

# 3. Vẽ đa giác ranh giới lên bản đồ
folium.GeoJson(
    gdf,
    style_function=lambda x: {
        'fillColor': 'blue',    # Màu tô bên trong
        'color': 'blue',        # Màu đường viền
        'weight': 3,            # Độ dày đường viền
        'fillOpacity': 0.1,     # Độ mờ của màu tô
    },
    tooltip=gdf['display_name'] # Hiển thị tên khi di chuột qua
).add_to(m)

# 4. Lưu và mở file HTML
output_file = "dongda_boundary.html"
m.save(output_file)
print(f"💾 Đã lưu bản đồ thành công → {output_file}")

# Mở tự động trên trình duyệt
webbrowser.open(output_file)
print("🌐 Đang mở bản đồ trên trình duyệt...")
