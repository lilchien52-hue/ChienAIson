# CHIẾN AI — Robot Devil

## Có gì trong bản khởi đầu
- Giao diện web responsive, ưu tiên điện thoại.
- Chọn Lua / Python / JavaScript / HTML-CSS.
- Chế độ viết code, debug, giải thích và review.
- Ghi nhớ quy tắc code trong localStorage của trình duyệt.
- Backend Python gọi OpenAI Responses API; API key chỉ nằm ở máy chủ.
- Không tự động thực thi code người dùng.

## Chạy trên máy tính
1. Cài Python 3.10+.
2. Mở terminal trong thư mục này:
   `pip install -r requirements.txt`
3. Đặt API key trong biến môi trường (không dán vào file HTML):
   macOS/Linux: `export OPENAI_API_KEY="YOUR_KEY"`
   Windows PowerShell: `$env:OPENAI_API_KEY="YOUR_KEY"`
4. Khởi động:
   `python server.py`
5. Mở `http://127.0.0.1:8000`

## Lưu ý
- Cần có quyền truy cập OpenAI API; API có thể tính phí riêng theo mức sử dụng.
- Không đưa API key vào trình duyệt, ảnh chụp màn hình hoặc kho mã công khai.
- Để dùng trên điện thoại qua internet, cần triển khai backend lên dịch vụ hosting có HTTPS và biến môi trường bí mật.
- Quy tắc cá nhân hiện được lưu trong trình duyệt trên thiết bị hiện tại; chưa đồng bộ giữa nhiều thiết bị.
- Bản này phân tích code, không chạy code Lua/Python/JS do người dùng gửi.
