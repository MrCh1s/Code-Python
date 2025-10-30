import streamlit as st
import osmnx as ox
import networkx as nx
import folium
from streamlit_folium import st_folium # Dùng để hiển thị bản đồ

# --- Cấu hình trang ---
st.set_page_config(page_title="Tìm đường Đống Đa", layout="wide")
st.title("🗺️ Ứng dụng Tìm đường Quận Đống Đa")

# --- Tải dữ liệu bản đồ (với cache) ---
@st.cache_resource
def load_graph(place_name):
    st.info(f"Đang tải bản đồ đường đi của '{place_name}'... (Chỉ tải 1 lần)")
    G = ox.graph_from_place(place_name, network_type="drive")
    st.success(f"Đã tải xong bản đồ '{place_name}'!")
    return G

G = load_graph("Dong Da, Hanoi, Vietnam")

# --- 1. Tạo 2 ô nhập liệu ---
st.subheader("Nhập địa điểm A và B:")

col1, col2 = st.columns(2)
with col1:
    address_a = st.text_input(
        "📍 Điểm A (Xuất phát):", 
        "Đại học Công Đoàn, Đống Đa, Hà Nội"
    )
with col2:
    address_b = st.text_input(
        "🏁 Điểm B (Đích đến):", 
        "Văn Miếu Quốc Tử Giám, Đống Đa, Hà Nội"
    )

# --- THAY ĐỔI 1: Khởi tạo session state ---
# Khởi tạo các biến "bộ nhớ" nếu chúng chưa tồn tại
if 'map_data' not in st.session_state:
    st.session_state.map_data = None
if 'error_msg' not in st.session_state:
    st.session_state.error_msg = None

# --- 2. Nút bấm để chạy (CHỈ XỬ LÝ VÀ LƯU STATE) ---
if st.button("Tìm đường đi ngắn nhất", type="primary"):
    
    with st.spinner("Đang xử lý..."):
        try:
            # --- 3. Geocode ---
            A_coords = ox.geocode(address_a)
            B_coords = ox.geocode(address_b)
            A_latlon = (A_coords[0], A_coords[1])
            B_latlon = (B_coords[0], B_coords[1])

            # --- 4. Tìm các nút gần nhất ---
            orig_node = ox.distance.nearest_nodes(G, X=A_latlon[1], Y=A_latlon[0])
            dest_node = ox.distance.nearest_nodes(G, X=B_latlon[1], Y=B_latlon[0])

            # --- 5. Tính toán đường đi ---
            route = nx.shortest_path(G, orig_node, dest_node, weight="length")
            # Dùng hàm của networkx để lấy độ dài (ổn định hơn)
            route_length = nx.shortest_path_length(G, orig_node, dest_node, weight="length")
            route_coords = [(G.nodes[n]['y'], G.nodes[n]['x']) for n in route]

            # --- THAY ĐỔI 2: Lưu kết quả vào state, không vẽ map ở đây ---
            st.session_state.map_data = {
                "A_latlon": A_latlon,
                "B_latlon": B_latlon,
                "address_a": address_a,
                "address_b": address_b,
                "route_coords": route_coords,
                "route_length": route_length
            }
            st.session_state.error_msg = None # Xóa lỗi cũ nếu có

        except Exception as e:
            # --- THAY ĐỔI 3: Lưu lỗi vào state ---
            st.session_state.map_data = None # Xóa map cũ
            st.session_state.error_msg = f"Lỗi: Không thể tìm thấy địa chỉ hoặc đường đi. Vui lòng kiểm tra lại. (Chi tiết: {e})"

# --- THAY ĐỔI 4: Block hiển thị (LUÔN CHẠY) ---
# Block này nằm NGOÀI `if st.button`, nó kiểm tra state và vẽ
# 1. Hiển thị map nếu có dữ liệu trong state
if st.session_state.map_data:
    data = st.session_state.map_data
    st.success(f"✅ Tìm thấy tuyến đường! Dài khoảng: {data['route_length']:.0f} mét.")

    # Tạo bản đồ Folium từ dữ liệu trong state
    m = folium.Map(location=data['A_latlon'], zoom_start=15)

    folium.PolyLine(
        data['route_coords'],
        color="blue",
        weight=5,
        opacity=0.8,
        tooltip="Tuyến đường ngắn nhất"
    ).add_to(m)

    folium.Marker(
        data['A_latlon'], tooltip=f"Điểm A: {data['address_a']}", 
        icon=folium.Icon(color="green", icon="play")
    ).add_to(m)
    
    folium.Marker(
        data['B_latlon'], tooltip=f"Điểm B: {data['address_b']}", 
        icon=folium.Icon(color="red", icon="stop")
    ).add_to(m)

    # Hiển thị bản đồ (Thêm key để Streamlit nhận diện ổn định)
    st_folium(m, width=725, height=500, key="result_map")

# 2. Hiển thị lỗi nếu có lỗi trong state
elif st.session_state.error_msg:
    st.error(st.session_state.error_msg)

# 3. Hiển thị thông báo ban đầu (nếu chưa tìm kiếm)
else:
    st.info("Nhập 2 địa điểm và nhấn nút 'Tìm đường' để xem kết quả.")