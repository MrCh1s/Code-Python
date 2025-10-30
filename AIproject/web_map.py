import streamlit as st
import osmnx as ox
import networkx as nx
import folium
from streamlit_folium import st_folium

st.set_page_config(page_title="Tìm đường Đống Đa", layout="wide")

st.title("🚗 Tìm đường đi trong phường Đống Đa, Hà Nội")

# Nhập địa chỉ
col1, col2 = st.columns(2)
with col1:
    start_place = st.text_input("📍 Nhập điểm đi:", "Đại học Công Đoàn, Đống Đa, Hà Nội")
with col2:
    end_place = st.text_input("🏁 Nhập điểm đến:", "Văn Miếu Quốc Tử Giám, Đống Đa, Hà Nội")

if st.button("Tìm đường đi 🚀"):
    try:
        st.info("🔍 Đang tải bản đồ...")

        # Tải bản đồ
        G = ox.graph_from_place("Dong Da, Hanoi, Vietnam", network_type="drive")

        # Lấy tọa độ
        A = ox.geocode(start_place)
        B = ox.geocode(end_place)

        # Tìm node gần nhất
        orig = ox.distance.nearest_nodes(G, X=A[1], Y=A[0])
        dest = ox.distance.nearest_nodes(G, X=B[1], Y=B[0])

        # Tìm đường đi ngắn nhất
        route = nx.shortest_path(G, orig, dest, weight="length")

        # Tạo bản đồ Folium
        route_coords = [(G.nodes[n]['y'], G.nodes[n]['x']) for n in route]
        m = folium.Map(location=A, zoom_start=15)
        folium.PolyLine(route_coords, color="blue", weight=5, opacity=0.8).add_to(m)
        folium.Marker(A, tooltip="Điểm đi", icon=folium.Icon(color="green")).add_to(m)
        folium.Marker(B, tooltip="Điểm đến", icon=folium.Icon(color="red")).add_to(m)

        st.success("✅ Đã tìm thấy tuyến đường!")
        st_folium(m, width=1000, height=600)

    except Exception as e:
        st.error(f"❌ Lỗi: {e}")
