"""Phần 2 (AI-1): tính tiền sạc theo bậc, bằng đệ quy."""

# Mỗi bậc: (số kWh của bậc, đơn giá đồng/kWh); bậc cuối không giới hạn (None).
BANG_GIA = [(10, 3500), (20, 4000), (None, 4500)]


def tien_sac(kwh, bang_gia=BANG_GIA):
    """Tiền sạc kwh theo bảng giá bậc thang, tính bằng đệ quy."""
    if kwh <= 0 or not bang_gia:
        return 0

    gioi_han, don_gia = bang_gia[0]

    if gioi_han is None or kwh <= gioi_han:
        return kwh * don_gia

    tien_bac_hien_tai = gioi_han * don_gia
    return tien_bac_hien_tai + tien_sac(kwh - gioi_han, bang_gia[1:])


def dinh_dang_tien(so_tien):
    """Có sẵn. 137500 -> "137.500đ"."""
    return f"{so_tien:,}".replace(",", ".") + "đ"