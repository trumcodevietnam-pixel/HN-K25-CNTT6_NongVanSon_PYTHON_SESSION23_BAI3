HỆ THỐNG QUẢN LÝ LỊCH TRÌNH BAY — RIKKEI AVIATION

THÔNG TIN CHUNG

Dự án: Rikkei Aviation Flight Schedule Management

Môi trường phát triển: Python 3.8+

Kiến trúc áp dụng: Package & Module (Phân rã đơn nhiệm)

1. SƠ ĐỒ CẤU TRÚC CÂY THƯ MỤC (FOLDER TREE)

Hệ thống được tổ chức phân lớp rõ ràng nhằm giải phóng tình trạng dồn cục mã nguồn (Spaghetti Code) ban đầu:

    rikkei_aviation/
    ├── main.py                    # Luồng điều phối chính (Vòng lặp Menu chính)
    │
    ├── core/                      # PACKAGE: Quản lý nghiệp vụ cốt lõi
    │   ├── __init__.py            # Khai báo Package 'core'
    │   ├── logistics.py           # Module: Hiển thị lịch trình và thống kê hậu cần
    │   └── manager.py             # Module: Tiếp nhận, bẫy lỗi và thêm chuyến bay mới
    │
    └── utils/                     # PACKAGE: Tiện ích mở rộng và hỗ trợ hệ thống
        ├── __init__.py            # Khai báo Package 'utils'
        ├── time_helper.py         # Module: Tính toán thời gian hạ cánh dự kiến (ETA)
        └── file_helper.py         # Module: Tự động khởi tạo thư mục lưu trữ nhật ký bay (Log)


2. TẠI SAO NÊN TRÁNH SỬ DỤNG from math import *?

Trong lập trình Python thực tế, việc sử dụng cú pháp Wildcard Import (from math import *) được xem là một phản mẫu nguy hiểm vì các lý do sau:

a. Ô nhiễm không gian tên (Namespace Pollution)

Khi sử dụng dấu *, tất cả các hàm và hằng số của thư viện math (như sin, cos, tan, log, pow, pi, e,...) được tự động tải trực tiếp vào file của bạn. Điều này khiến bộ nhớ phải nạp hàng tá định danh không cần thiết, làm mất đi tính tường minh của mã nguồn.

b. Xung đột tên hàm (Name Collision)

Giả sử dự án của bạn có viết một hàm tính toán riêng tên là ceil() hoặc floor(). Khi bạn gọi dòng lệnh from math import * nằm ở phía dưới, lớp thư viện toán học hệ thống sẽ ghi đè hoàn toàn hàm tự viết của bạn mà không hề đưa ra cảnh báo. Điều này cực kỳ nguy hiểm và gây khó khăn lớn khi gỡ lỗi (debug).

c. Công thức tính toán hậu cần dự phòng trong dự án:

Dự án áp dụng quy tắc cứ $10$ hành khách thì cần thêm $1$ thùng nước khoáng dự phòng. Số lượng nước khoáng dự phòng ($S$) cho mỗi chuyến bay có lượng hành khách ($N$) được xác định bởi công thức toán học sau:

# S = N / 10

Việc sử dụng import math và gọi hàm tường minh bằng math.ceil(N / 10) giúp mã nguồn giữ được tính trong sáng, người bảo trì hiểu rõ nguồn gốc hàm toán học đang được dùng.