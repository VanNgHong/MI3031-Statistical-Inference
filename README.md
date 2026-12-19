# Phân tích thống kê bộ dữ liệu Auto MPG

Bài tập cuối kỳ môn **Suy luận thống kê (MI3031)**, lớp 174388, Đại học Bách khoa Hà Nội.

[Xem notebook](SLTK-CK.ipynb) · [Mở trên Google Colab](https://colab.research.google.com/github/VanNgHong/MI3031-Statistical-Inference/blob/main/SLTK-CK.ipynb) · [Mã nguồn LaTeX](report/main.tex)

## Câu hỏi nghiên cứu

Khối lượng, công suất và dung tích động cơ liên hệ thế nào với số dặm ô tô đi được trên một gallon nhiên liệu (mpg)? Khi đã biết khối lượng xe, công suất động cơ giúp giải thích thêm bao nhiêu biến thiên của mpg?

Dữ liệu [Auto MPG của UCI](https://archive.ics.uci.edu/dataset/9/auto+mpg) gồm 398 quan sát về các mẫu xe đời 1970–1982. Sau khi loại 6 quan sát thiếu công suất, cả bốn mô hình cùng sử dụng 392 quan sát.

## Phương pháp và kết quả

Báo cáo sử dụng kiểm định phân phối Pearson, ước lượng khoảng tin cậy, kiểm định trung bình, phân tích tương quan và hồi quy tuyến tính. Phần hồi quy bội kiểm tra đa cộng tuyến trước khi ước lượng, sau đó phân tích phần dư và kiểm định các hệ số.

| Biến giải thích | R² | R² hiệu chỉnh | MSE (mpg²) |
|---|---:|---:|---:|
| Dung tích động cơ | 0,6482 | 0,6473 | 21,4842 |
| Công suất động cơ | 0,6059 | 0,6049 | 24,0665 |
| Khối lượng xe | 0,6926 | 0,6918 | 18,7724 |
| Khối lượng và công suất | 0,7064 | 0,7049 | 17,9790 |

Khối lượng xe có liên hệ tuyến tính mạnh nhất với mpg trong ba thông số khảo sát. Khi bổ sung công suất, tỷ lệ biến thiên được giải thích tăng khoảng **1,37 điểm phần trăm** theo số liệu chưa làm tròn. Kết quả phản ánh độ phù hợp trên mẫu nghiên cứu. Độ chính xác với xe ngoài mẫu chưa được kiểm chứng.

![Mối liên hệ giữa mpg và ba thông số kỹ thuật](report/images/scatter.png)

## Chạy notebook

1. Mở [SLTK-CK.ipynb trên Colab](https://colab.research.google.com/github/VanNgHong/MI3031-Statistical-Inference/blob/main/SLTK-CK.ipynb).
2. Chọn **Thời gian chạy → Chạy tất cả**. Ô đầu tự tải dữ liệu từ UCI nếu chưa có tệp `uci.zip` trong thư mục làm việc.
3. Xem phần lý thuyết, phép tính và kết quả theo từng chương. Các biểu đồ được lưu trong thư mục `images/` của môi trường chạy.

Để chạy trên máy cá nhân, cài Jupyter, NumPy, pandas, SciPy và Matplotlib trong môi trường Python, rồi mở notebook từ thư mục gốc của repo.

## Biên dịch báo cáo

Thư mục [report](report/) chứa tệp chính, cấu hình, các chương, trang bìa, tài liệu tham khảo và hình minh họa. Với TeX Live hoặc MiKTeX có hỗ trợ tiếng Việt, chạy từ thư mục gốc của repo.

~~~sh
cd report
xelatex main.tex
xelatex main.tex
~~~

Tệp đầu ra là `report/main.pdf`. Nếu LaTeX yêu cầu cập nhật tham chiếu, chạy thêm một lần. Trên Overleaf, nhập nội dung thư mục `report/` và chọn trình biên dịch XeLaTeX.

## Thành viên

- Ngô Thị Thùy Duyên
- Nguyễn Hồng Vân

**Giảng viên hướng dẫn** · PGS. TS. Nguyễn Thị Thu Thủy
