"""Phần 2 (AI-1): chương trình menu VoltGo. Chạy: python main.py"""
from tram_sac import TramSac, chuan_hoa_bien_so
from lich_sac import LichSac
from tien_sac import tien_sac, dinh_dang_tien
from do_hieu_nang import do_goi_het

MENU = """===== VOLTGO - QUẢN LÝ TRẠM SẠC =====
1. Xe đến trạm
2. Gọi xe vào trụ sạc
3. Xe rời hàng chờ
4. Xem hàng chờ
5. Đặt lịch sạc
6. Huỷ lịch sạc
7. Hoàn tác lịch
8. Làm lại lịch
9. Tính tiền sạc
10. Đo hiệu năng hàng đợi
0. Thoát"""


def noi(ds):
    """Nối list biển số thành chuỗi, rỗng thì "trống"."""
    return ", ".join(ds) if ds else "trống"


def _lay_hang(hang):
    """Lấy danh sách biển số từ LinkedQueue mà không làm thay đổi hàng chờ."""
    ket_qua = []
    node = hang.head
    while node is not None:
        ket_qua.append(node.value)
        node = node.next
    return ket_qua


def main():
    """Vòng lặp menu: in MENU một lần, sau đó mỗi lượt hỏi "Chọn chức năng (0-10): ",
    làm chức năng tương ứng, in một dòng trống. Thông báo đúng từng chữ như mục 3.2 của tài liệu SRS.
    Không dừng vì lỗi ở bất kỳ thao tác nào."""
    tram = TramSac()
    lich = LichSac()

    print(MENU)

    while True:
        try:
            lua_chon = input("Chọn chức năng (0-10): ").strip()

            try:
                chuc_nang = int(lua_chon)
            except ValueError:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")
                print()
                continue

            if chuc_nang < 0 or chuc_nang > 10:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")

            elif chuc_nang == 0:
                print("Tạm biệt!")
                print()
                break

            elif chuc_nang == 1:
                bien_so = input("Nhập biển số xe: ")
                pin = input("Nhập mức pin (%): ")
                loai_hang, bien_so_chuan = tram.xe_den(bien_so, pin)
                if loai_hang == "uu_tien":
                    print(f"Đã xếp {bien_so_chuan} vào hàng ưu tiên.")
                else:
                    print(f"Đã xếp {bien_so_chuan} vào hàng thường.")

            elif chuc_nang == 2:
                bien_so = tram.goi_xe()
                if bien_so is None:
                    print("Không có xe trong hàng chờ.")
                else:
                    print(f"Mời xe {bien_so} vào trụ sạc.")

            elif chuc_nang == 3:
                bien_so = input("Nhập biển số xe cần rời hàng: ")
                if tram.roi_hang(bien_so):
                    print(f"Đã cho xe {chuan_hoa_bien_so(bien_so)} rời hàng chờ.")
                else:
                    print("Không tìm thấy xe trong hàng chờ.")

            elif chuc_nang == 4:
                uu_tien = _lay_hang(tram.hang_uu_tien)
                thuong = _lay_hang(tram.hang_thuong)
                print(f"Ưu tiên ({len(uu_tien)}): {noi(uu_tien)}")
                print(f"Thường ({len(thuong)}): {noi(thuong)}")
                print(f"Số xe đang chờ: {tram.so_xe_cho()}")
                print(f"Xe gần đây: {noi(list(tram.gan_day))}")

            elif chuc_nang == 5:
                bien_so = chuan_hoa_bien_so(input("Nhập biển số xe cần đặt lịch: "))
                lich.dat_lich(bien_so)
                print(f"Đã đặt lịch cho {bien_so}.")

            elif chuc_nang == 6:
                bien_so = chuan_hoa_bien_so(input("Nhập biển số xe cần hủy lịch: "))
                if lich.huy_lich(bien_so):
                    print(f"Đã hủy lịch cho {bien_so}.")
                else:
                    print(f"Không tìm thấy lịch cho {bien_so}.")

            elif chuc_nang == 7:
                bien_so = lich.hoan_tac()
                if bien_so is None:
                    print("Không có thao tác để hoàn tác.")
                else:
                    print(f"Đã hoàn tác thao tác của {bien_so}.")
                    if not lich.ds_lich:
                        print("Lịch sạc: trống")

            elif chuc_nang == 8:
                bien_so = lich.lam_lai()
                if bien_so is None:
                    print("Không có thao tác để làm lại.")
                else:
                    print(f"Đã làm lại thao tác của {bien_so}.")

            elif chuc_nang == 9:
                kwh = float(input("Nhập số kWh đã sạc: ").strip())
                tong_tien = tien_sac(kwh)
                so_kwh = int(kwh) if kwh.is_integer() else kwh
                so_tien = int(tong_tien) if float(tong_tien).is_integer() else tong_tien
                print(f"Tiền sạc {so_kwh} kWh: {dinh_dang_tien(so_tien)}")

            elif chuc_nang == 10:
                ket_qua = do_goi_het([100, 1000, 5000])
                print("Kết quả đo hiệu năng:")
                print("n | List (ms) | LinkedQueue (ms) | Deque (ms)")
                for dong in ket_qua:
                    n, ms_list, ms_linked, ms_deque = dong
                    print(f"{n} | {ms_list} | {ms_linked} | {ms_deque}")

        except (ValueError, IndexError) as loi:
            print(f"Lỗi: {loi}")

        except Exception as loi:
            print(f"Lỗi: {loi}")

        print()


if __name__ == "__main__":
    main()