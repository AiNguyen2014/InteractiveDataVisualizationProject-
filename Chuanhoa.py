import json
import pandas as pd


def normalize_hpg_json(
    input_json="HPG_history.json",
    output_csv="HPG_CafeF_CLEAN.csv"
):
    """
    Chuẩn hóa dữ liệu lịch sử giá HPG
    Từ file JSON (CafeF API) -> CSV sạch để trực quan hóa
    """

    # ================== 1. ĐỌC JSON ==================
    with open(input_json, encoding="utf-8") as f:
        data = json.load(f)

    df = pd.DataFrame(data)
    print(f"Đã đọc {len(df)} dòng từ {input_json}")

    # ================== 2. CHUẨN HÓA NGÀY ==================
    # CafeF trả ngày dạng dd/mm/yyyy
    df["Ngay"] = pd.to_datetime(df["Ngay"], dayfirst=True)

    # ================== 3. CHUẨN HÓA KIỂU SỐ ==================
    numeric_cols = [
        "GiaMoCua",
        "GiaCaoNhat",
        "GiaThapNhat",
        "GiaDongCua",
        "GiaDieuChinh",
        "ThayDoi",
        "KhoiLuongKhopLenh",
        "GiaTriKhopLenh",
        "KLThoaThuan",
        "GtThoaThuan"
    ]

    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # ================== 4. LÀM SẠCH DỮ LIỆU ==================
    # Sắp xếp theo thời gian
    df = df.sort_values("Ngay")

    # ================== 5. TẠO CỘT PHỤC VỤ TRỰC QUAN ==================
    # % thay đổi giá
    df["PhanTramThayDoi"] = (
        df["ThayDoi"] / df["GiaDieuChinh"].shift(1) * 100
    )

    # Giá trị giao dịch (tỷ VNĐ)
    df["GiaTriKhopLenh_Ty"] = df["GiaTriKhopLenh"] / 1_000_000_000

    # Khối lượng giao dịch (triệu CP)
    df["KhoiLuongKhopLenh_Trieu"] = df["KhoiLuongKhopLenh"] / 1_000_000

    # ================== 6. LƯU CSV ==================
    df.to_csv(
        output_csv,
        index=False,
        encoding="utf-8-sig"
    )

    print("HOÀN THÀNH")
    print(f"File CSV: {output_csv}")
    print(f"Số dòng cuối cùng: {len(df)}")
    print("Các cột:")
    print(df.columns.tolist())


if __name__ == "__main__":
    normalize_hpg_json()
