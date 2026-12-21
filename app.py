import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 1. Cấu hình trang web
st.set_page_config(
    page_title="Quản lý điểm sinh viên",
    page_icon="📚",
    layout="wide"
)

st.title("QUẢN LÝ ĐIỂM SINH VIÊN-")
st.write("Hệ thống quản lý kết quả học tập sinh viên")

# 2. Tạo dữ liệu
data = {
    "Ho_va_ten": [
       "Lâm Minh Khôi",
        "Hoàng Nhất Bảo",
        "Phạm Chúc Hạ",
        "Phan Ôn Ánh Nguyệt",
        "Từ Nguyễn Ái Như",
        "Đặng Quỳnh Kim Ái",
        "Trần Ngọc Minh",
        "Lê Đoàn Khánh Hưng",
        "Phan Thanh Minh Tuệ",
        "Phạm Bảo Yến",
    ],
    "Chuyen_can": [9, 8, 7, 10, 8, 6, 9, 7, 8, 9],
    "Giua_ky": [8, 7, 6, 9, 8, 5, 7, 8, 6, 9],
    "Cuoi_ky": [9, 8, 7, 9, 8, 6, 8, 7, 7, 10]
}

df = pd.DataFrame(data)

# 3. Tính điểm tổng kết
df["Tong_ket"] = (
    df["Chuyen_can"] * 0.2 +
    df["Giua_ky"] * 0.3 +
    df["Cuoi_ky"] * 0.5
).round(2)

# 4. Xếp loại sinh viên
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7:
        return "Khá"
    elif diem >= 5:
        return "Trung bình"
    else:
        return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# 5. Hiển thị bảng điểm
st.header("1. BẢNG ĐIỂM SINH VIÊN")

bang_diem = df.rename(columns={
    "Ho_va_ten": "Họ tên",
    "Chuyen_can": "Chuyên cần",
    "Giua_ky": "Giữa kỳ",
    "Cuoi_ky": "Cuối kỳ",
    "Tong_ket": "Tổng kết",
    "Xep_loai": "Xếp loại"
})

st.dataframe(bang_diem, use_container_width=True)

# 6. Thống kê
st.header("2. THỐNG KÊ KẾT QUẢ")

diem_tb = df["Tong_ket"].mean()
sv_max = df.loc[df["Tong_ket"].idxmax()]
sv_min = df.loc[df["Tong_ket"].idxmin()]
so_sv_dat = (df["Tong_ket"] >= 5).sum()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Điểm trung bình", round(diem_tb, 2))
col2.metric("Điểm cao nhất", sv_max["Tong_ket"])
col3.metric("Điểm thấp nhất", sv_min["Tong_ket"])
col4.metric("Số sinh viên đạt", int(so_sv_dat))

st.write("Sinh viên cao nhất:", sv_max["Ho_va_ten"])
st.write("Sinh viên thấp nhất:", sv_min["Ho_va_ten"])

# 7. Chọn sinh viên
st.header("3. TRA CỨU SINH VIÊN")

ten_sv = st.selectbox(
    "Chọn sinh viên:",
    df["Ho_va_ten"].tolist()
)

sv = df[df["Ho_va_ten"] == ten_sv].iloc[0]

st.subheader("Kết quả học tập")

st.write("Họ tên:", sv["Ho_va_ten"])
st.write("Điểm chuyên cần:", sv["Chuyen_can"])
st.write("Điểm giữa kỳ:", sv["Giua_ky"])
st.write("Điểm cuối kỳ:", sv["Cuoi_ky"])
st.write("Điểm tổng kết:", sv["Tong_ket"])
st.write("Xếp loại:", sv["Xep_loai"])

# 8. Biểu đồ cột
st.header("4. BIỂU ĐỒ ĐIỂM TỔNG KẾT")

fig, ax = plt.subplots(figsize=(12, 6))

ax.bar(
    df["Ho_va_ten"],
    df["Tong_ket"],
    color="skyblue"
)

ax.set_title("BIỂU ĐỒ ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")
ax.set_xlabel("Họ và tên sinh viên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10)

ax.tick_params(axis="x", rotation=45)
ax.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()
st.pyplot(fig)
plt.close(fig)

# 9. Thông tin người tạo
st.markdown("---")

st.markdown(
    """
    <div style="text-align:center; color:gray; font-size:12px;">
        Người thực hiện: Trần Thúy Hiền<br>
        MSSV: 051308008487
    </div>
    """,
    unsafe_allow_html=True
)