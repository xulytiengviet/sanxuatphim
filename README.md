# KHUNG · Xưởng phim ngắn

Dashboard tiếng Việt chạy cục bộ cho phim dọc 9:16. Bản thử nghiệm 0.1 lấy cảm hứng từ [OpenMontage](https://github.com/OpenMontageInc/OpenMontage), dùng bộ điều phối Python riêng. Không kèm bộ kỹ năng của OpenMontage.

## Chạy trên Windows 10/11

1. Cài Python 3.12 và FFmpeg có ffprobe, libx264, libass. Có thể chạy hai lệnh bên dưới nếu máy có winget.
2. Tải [ZIP nhánh main](https://github.com/xulytiengviet/sanxuatphim/archive/refs/heads/main.zip), giải nén và nhấp đúp **KhoiDong.cmd**. Lần đầu cần Internet để cài Pillow. Giữ cửa sổ lệnh mở.
3. Truy cập [phòng sản xuất](http://127.0.0.1:8765). Bấm **Bắt đầu sản xuất** để dựng truyện mẫu ngoại tuyến. Mở dự án cũ bằng danh sách phía trên bên phải.

```powershell
winget install Python.Python.3.12
winget install Gyan.FFmpeg
```

Trên hệ khác có Python 3.10+ và FFmpeg, chạy `python -m pip install Pillow` rồi `python studio.py`. Trang HTML phụ thuộc máy chủ Python.

## Làm phim từ ý tưởng

Chọn OpenAI hoặc DeepSeek ở mục Biên kịch trước khi nhập đề bài. Ví dụ “Làm phim 30 giây về chuyến phà cuối ngày ở Bến Tre, mở bằng tiếng còi phà, kết bằng một lời hẹn”. Chọn thời lượng tương ứng trên giao diện. Phim 15 giây có 3 cảnh, phim 30 hoặc 60 giây có 6 cảnh.

- **Cấu hình API** nhận khóa trong phiên trang hiện tại. Có thể đặt OPENAI_API_KEY và DEEPSEEK_API_KEY trước khi khởi động. Không ghi khóa vào mã nguồn hay projects. Chỉ dùng trên máy tin cậy, không mở cổng ra mạng.
- **DeepSeek** đảm nhiệm kịch bản. Tắt cả ba tùy chọn OpenAI để chạy chỉ với DeepSeek. Khi đó phim dùng tranh núi mẫu và âm thanh im lặng. Muốn hình theo đề bài, bật tạo ảnh và cung cấp khóa OpenAI. Giọng Coral là giọng tổng hợp AI, cần thông báo cho người xem.
- **Tự động** chạy đến MP4. **Duyệt** cho sửa thoại và mô tả ảnh trước khi tạo tư liệu, sau đó xem và nghe từng cảnh trước khi dựng. Nhấn Áp dụng rồi Duyệt và tiếp tục để gửi bản sửa. Mô tả ảnh chỉ tác động khi bật tạo ảnh.
- Dịch vụ đám mây nhận dữ liệu cần thiết và có thể tính phí. Mỗi phim có tối đa một yêu cầu nghiên cứu, hai lần viết nếu sai cấu trúc và một ảnh, một lượt đọc mỗi cảnh trong lần chạy bình thường. Chạy lại có thể phát sinh phí. Kiểm tra nguồn, phát âm và quyền sử dụng trước khi đăng.

## Vận hành

| Bước | Xử lý |
|---|---|
| Nghiên cứu tùy chọn | OpenAI Responses web_search, lưu ghi chú và URL nguồn |
| Kịch bản | Chat Completions JSON, kiểm tra số cảnh và độ dài |
| Tư liệu | OpenAI Images và Speech hoặc tranh lập trình ngoại tuyến |
| Dựng | FFmpeg phóng chậm ảnh tĩnh, căn tốc độ thoại, đóng phụ đề theo cảnh |
| Kiểm tra | FFprobe kiểm tra codec H.264/AAC và thời lượng, xuất MP4 720 × 1280, 25 fps cùng SRT |

Các biến OPENAI_MODEL, DEEPSEEK_MODEL, IMAGE_MODEL, TTS_MODEL mặc định lần lượt là gpt-5-mini, deepseek-flash, gpt-image-2, gpt-4o-mini-tts. Tùy quyền tài khoản, có thể cần đổi sang mô hình tương thích.

Một phim chạy mỗi lần. Tạm dừng có hiệu lực ở lần kiểm tra kế tiếp, không hủy yêu cầu đã gửi. Dự án lưu tại projects/<id>/ với state.json, ảnh, WAV nếu có, film.srt và film.mp4. Khởi động lại và chọn dự án để tiếp tục. Tệp đã tạo xong được dùng lại. Nếu lời đọc quá dài, tạo bản mới với thoại ngắn hơn ở chế độ duyệt.

Chạy `python -m unittest -v` để kiểm tra hai cổng duyệt, kết xuất thật và phản hồi DeepSeek giả lập. Bản này chưa có video sinh chuyển động Kling/Veo, chấm điểm thẩm mỹ tự động hoặc đăng TikTok.
