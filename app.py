import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Cấu hình trang web
st.set_page_config(page_title="Quản lý điểm sinh viên", layout="wide")

# Tiêu đề Web App
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
st.divider()

# 1. Tạo dữ liệu và xử lý
data = {
    'Ho_ten': [
        'Nguyễn Văn An', 'Trần Thị Bình', 'Lê Hoàng Cường', 'Phạm Minh Dung',
        'Hoàng Gia Em', 'Vũ Thị Phương', 'Đặng Quang Huy', 'Bùi Thu Hà',
        'Đỗ Đức Khang', 'Ngô Mai Lan'
    ],
    'Chuyen_can': [9.0, 8.0, 10.0, 7.0, 6.0, 9.5, 5.0, 8.5, 4.0, 10.0],
    'Giua_ky':    [8.5, 7.0, 9.0, 6.0, 4.5, 8.0, 5.5, 7.5, 3.5, 9.5],
    'Cuoi_ky':    [9.0, 6.5, 8.5, 5.5, 4.0, 8.5, 5.0, 8.0, 4.0, 9.0]
}
df = pd.DataFrame(data)
df['Tong_ket'] = (0.2 * df['Chuyen_can'] + 0.3 * df['Giua_ky'] + 0.5 * df['Cuoi_ky']).round(2)

def xep_loai(diem):
    if diem >= 8.5:
        return 'Giỏi'
    elif diem >= 7.0:
        return 'Khá'
    elif diem >= 5.0:
        return 'Trung bình'
    else:
        return 'Yếu'

df['Xep_loai'] = df['Tong_ket'].apply(xep_loai)

# Đổi tên cột để hiển thị trên bảng cho đẹp
df_display = df.rename(columns={
    'Ho_ten': 'Họ tên',
    'Chuyen_can': 'Chuyên cần',
    'Giua_ky': 'Giữa kỳ',
    'Cuoi_ky': 'Cuối kỳ',
    'Tong_ket': 'Tổng kết',
    'Xep_loai': 'Xếp loại'
})

# 2. Hiển thị bảng điểm
st.subheader("1. Bảng điểm sinh viên")
st.dataframe(df_display, use_container_width=True, hide_index=True)

# 3. Thống kê tổng quan
st.subheader("2. Thống kê lớp học")
diem_tb = df['Tong_ket'].mean()
sv_max = df.loc[df['Tong_ket'].idxmax()]
sv_min = df.loc[df['Tong_ket'].idxmin()]
so_sv_dat = (df['Tong_ket'] >= 5.0).sum()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Điểm TB lớp", f"{diem_tb:.2f}")
col2.metric("Điểm cao nhất", f"{sv_max['Tong_ket']}", sv_max['Ho_ten'])
col3.metric("Điểm thấp nhất", f"{sv_min['Tong_ket']}", sv_min['Ho_ten'])
col4.metric("Số SV đạt (>= 5)", f"{so_sv_dat} / {len(df)}")

st.divider()

# 4. Tra cứu từng sinh viên bằng Selectbox
st.subheader("3. Tra cứu chi tiết sinh viên")
ten_chon = st.selectbox("Chọn sinh viên để xem điểm:", df['Ho_ten'])
sv_chon = df[df['Ho_ten'] == ten_chon].iloc[0]

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Chuyên cần", sv_chon['Chuyen_can'])
c2.metric("Giữa kỳ", sv_chon['Giua_ky'])
c3.metric("Cuối kỳ", sv_chon['Cuoi_ky'])
c4.metric("Tổng kết", sv_chon['Tong_ket'])
c5.metric("Xếp loại", sv_chon['Xep_loai'])

st.divider()

# 5. Biểu đồ cột
st.subheader("4. Biểu đồ điểm tổng kết của 10 sinh viên")
fig, ax = plt.subplots(figsize=(10, 4.5))
bars = ax.bar(df['Ho_ten'], df['Tong_ket'], color='#2196F3', edgecolor='black')
ax.set_title('ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN', fontweight='bold')
ax.set_xlabel('Tên sinh viên')
ax.set_ylabel('Điểm tổng kết')
ax.set_ylim(0, 10.5)
plt.xticks(rotation=30, ha='right')
ax.grid(axis='y', linestyle='--', alpha=0.6)

for bar in bars:
    yval = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2, yval + 0.15, f"{yval:.2f}", ha='center', fontsize=9)

plt.tight_layout()
st.pyplot(fig)

# 6. Thông tin người tạo ở cuối trang (chữ nhỏ)
st.divider()
st.caption("Người thực hiện: Đào Lê Hà Phương | MSSV: 049308008749") # 
