from flask import Flask, request, render_template
import pandas as pd

app = Flask(__name__)


def read_excel_with_auto_header(file_path):
    # Đọc file tạm không có header
    df_temp = pd.read_excel(file_path, header=None)

    # Tìm hàng nào chứa chữ "Môn"
    header_row_index = None
    for i, row in df_temp.iterrows():
        if row.astype(str).str.strip().str.lower().eq("môn").any():
            header_row_index = i
            break

    if header_row_index is None:
        raise ValueError("Không tìm thấy cột 'Môn' trong file Excel")

    # Đọc lại file với header ở đúng dòng tìm được
    df = pd.read_excel(file_path, header=header_row_index)
    df.columns = df.columns.str.strip()  # Xoá khoảng trắng

    return df


# Đọc file Excel mẫu khi khởi động app
df = read_excel_with_auto_header("sample.xlsx")
mon_hoc_list = sorted(df["Môn"].dropna().unique())


@app.route("/", methods=["GET", "POST"])
def index():
    selected_mon = None
    ket_qua = None

    if request.method == "POST":
        selected_mon = request.form.get("mon")
        if selected_mon:
            ket_qua = df[df["Môn"] == selected_mon]

    return render_template(
        "index.html",
        mon_hoc_list=mon_hoc_list,
        selected_mon=selected_mon,
        ket_qua=ket_qua
    )


if __name__ == "__main__":
    app.run(debug=True)
