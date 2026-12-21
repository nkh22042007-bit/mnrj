"""Phần 2 (AI-1): điều phối hai hàng chờ (ưu tiên, thường) của một trạm sạc."""
from collections import deque
from ctdl import LinkedQueue

NGUONG_UU_TIEN = 20             # pin dưới mức này (%) vào hàng ưu tiên
TOI_DA_UU_TIEN_LIEN_TIEP = 3    # sau 3 xe ưu tiên liên tiếp phải gọi 1 xe thường (nếu có)
SO_XE_GAN_DAY = 5


def chuan_hoa_bien_so(text):
    """Có sẵn. Bỏ khoảng trắng hai đầu, viết hoa. Hợp lệ khi có dạng 2 chữ số, 1 chữ cái, dấu -,
    3 chữ số, dấu ., 2 chữ số (ví dụ 51K-123.45). Sai báo ValueError("Biển số không hợp lệ")."""
    bs = text.strip().upper()
    ok = (len(bs) == 10 and bs[:2].isdigit() and bs[2].isalpha() and bs[2].isascii() and bs[3] == "-"
          and bs[4:7].isdigit() and bs[7] == "." and bs[8:].isdigit())
    if not ok:
        raise ValueError("Biển số không hợp lệ")
    return bs


class TramSac:
    def __init__(self):
        self.hang_uu_tien = LinkedQueue()
        self.hang_thuong = LinkedQueue()
        self._lien_tiep = 0                          # số xe ưu tiên vừa gọi liên tiếp
        self.gan_day = deque(maxlen=SO_XE_GAN_DAY)   # các xe vừa gọi, mới nhất ở cuối

    def xe_den(self, bien_so_text, pin_text):
        """Xếp xe vào hàng ưu tiên hoặc hàng thường."""

        # Chuẩn hóa biển số, nếu sai sẽ phát sinh ValueError
        bien_so = chuan_hoa_bien_so(bien_so_text)

        # Kiểm tra và chuyển phần trăm pin thành số nguyên
        try:
            pin = int(pin_text)
        except (ValueError, TypeError):
            raise ValueError("Pin phải là số nguyên từ 0 đến 100")

        # Không chấp nhận số thực dạng chuỗi như 20.5
        if str(pin_text).strip() != str(pin) or not 0 <= pin <= 100:
            raise ValueError("Pin phải là số nguyên từ 0 đến 100")

        # Kiểm tra xe đã tồn tại trong hai hàng chưa
        if (self.hang_uu_tien.roi_hang(bien_so)
                or self.hang_thuong.roi_hang(bien_so)):
            # Không được xóa xe khi kiểm tra trùng
            raise ValueError("Xe đã có trong hàng chờ")

        # Xếp xe vào hàng tương ứng
        if pin < NGUONG_UU_TIEN:
            self.hang_uu_tien.enqueue(bien_so)
            return ("uu_tien", bien_so)

        self.hang_thuong.enqueue(bien_so)
        return ("thuong", bien_so)

    def goi_xe(self):
        """Gọi xe theo quy tắc ưu tiên 3:1."""

        # Kiểm tra hai hàng đều rỗng
        if self.hang_uu_tien.is_empty() and self.hang_thuong.is_empty():
            return None

        # Đã gọi đủ 3 xe ưu tiên liên tiếp và còn xe thường
        if (self._lien_tiep >= TOI_DA_UU_TIEN_LIEN_TIEP
                and not self.hang_thuong.is_empty()):

            bien_so = self.hang_thuong.dequeue()
            self._lien_tiep = 0

        # Nếu còn xe ưu tiên thì gọi xe ưu tiên
        elif not self.hang_uu_tien.is_empty():

            bien_so = self.hang_uu_tien.dequeue()
            self._lien_tiep += 1

        # Không còn xe ưu tiên thì gọi xe thường
        else:
            bien_so = self.hang_thuong.dequeue()
            self._lien_tiep = 0

        # Lưu xe vừa gọi vào danh sách gần đây
        self.gan_day.append(bien_so)

        return bien_so

    def roi_hang(self, bien_so_text):
        """Xe rời hàng chờ, ưu tiên tìm trong hàng ưu tiên trước."""

        # Chuẩn hóa biển số
        bien_so = chuan_hoa_bien_so(bien_so_text)

        # Tìm và xóa ở hàng ưu tiên trước
        if self.hang_uu_tien.roi_hang(bien_so):
            return True

        # Nếu không có thì tìm ở hàng thường
        if self.hang_thuong.roi_hang(bien_so):
            return True

        return False

    def so_xe_cho(self):
        """Trả về số xe hàng ưu tiên và hàng thường."""

        return (
            self.hang_uu_tien.size(),
            self.hang_thuong.size()
        )

