"""Phần 2 (AI-1): đo thời gian lấy hết n phần tử bằng ba cách cài hàng đợi."""
import timeit
from collections import deque
from ctdl import LinkedQueue


def do_goi_het(cac_n):
    """Với từng n: dựng sẵn (không tính giờ) list, LinkedQueue, deque có n phần tử; đo (ms) việc lấy hết
    từ đầu bằng pop(0), dequeue(), popleft() (mỗi cách đo 1 lần bằng timeit, number=1).
    Trả về list bộ (n, ms_list, ms_linked, ms_deque), mỗi số làm tròn 1 chữ số thập phân."""
    ket_qua = []

    for n in cac_n:
        # Tạo sẵn dữ liệu trước khi đo thời gian
        ds = list(range(n))

        hang_lien_ket = LinkedQueue()
        for i in range(n):
            hang_lien_ket.enqueue(i)

        hang_deque = deque(range(n))

        # Hàm lấy hết phần tử trong list
        def lay_het_list():
            for _ in range(n):
                ds.pop(0)

        # Hàm lấy hết phần tử trong LinkedQueue
        def lay_het_linked():
            for _ in range(n):
                hang_lien_ket.dequeue()

        # Hàm lấy hết phần tử trong deque
        def lay_het_deque():
            for _ in range(n):
                hang_deque.popleft()

        # Đo thời gian, number=1 nghĩa là chạy một lần
        ms_list = timeit.timeit(
            lay_het_list, number=1
        ) * 1000

        ms_linked = timeit.timeit(
            lay_het_linked, number=1
        ) * 1000

        ms_deque = timeit.timeit(
            lay_het_deque, number=1
        ) * 1000

        ket_qua.append((
            n,
            round(ms_list, 1),
            round(ms_linked, 1),
            round(ms_deque, 1)
        ))

    return ket_qua
