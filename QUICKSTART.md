# 🚀 Hướng dẫn Nhanh - Đánh giá Phát âm Azure AI Speech

## 📋 Yêu cầu

1. **Tài khoản Azure** với Speech Service resource
2. **Python 3.8+** đã được cài đặt
3. **Micro** (cho tính năng ghi âm)

## ⚙️ Cấu hình Ban Đầu

### Bước 1: Cập nhật `.env`

```bash
AZURE_SPEECH_KEY=your_subscription_key_here
AZURE_SPEECH_REGION=your_region_here
```

Lấy thông tin từ:

- [Azure Portal](https://portal.azure.com) → Speech Resource → Keys and Endpoint

### Bước 2: Cài đặt Dependencies

```bash
pip install -r requirements.txt
```

## 🎯 Cách Sử Dụng

### ✅ Cách 1: Giao diện Web (Dễ nhất)

```bash
streamlit run streamlit_app.py
```

- Mở: http://localhost:8501
- **Upload File WAV** hoặc **Ghi âm từ Mic**
- Nhập văn bản tham chiếu tùy chỉnh
- Xem kết quả ngay lập tức

### ✅ Cách 2: Command Line

```bash
python main.py
```

- Chọn upload file hoặc ghi âm
- Nhập văn bản tham chiếu
- Xem chi tiết từng phoneme

## 🎙️ Ghi Âm từ Mic

### CLI Mode (main.py)

- Chương trình sẽ tự động ghi âm
- Nói nội dung theo đúng văn bản tham chiếu
- Bấm Ctrl+C để dừng (nếu cần)

### Web Mode (streamlit_app.py)

1. Click "Start" trên tab "Ghi âm từ Mic"
2. Nói nội dung theo đúng văn bản
3. Click "Stop & Đánh giá"
4. Xem kết quả chi tiết

## 📊 Hiểu Kết Quả

### Điểm Số (0-100)

- **Độ chính xác**: Phát âm chính xác các âm
- **Phát âm**: Chất lượng tổng thể
- **Hoàn thiện**: Có nói hết toàn bộ câu hay không
- **Lưu loát**: Tốc độ và nhịp điệu

### Chi Tiết Phoneme

- Từng âm được đánh giá riêng
- Xem những âm nào cần cải thiện

## 🔧 Troubleshooting

### "Không thể nhận dạng giọng nói"

- ✓ Kiểm tra micro có hoạt động không
- ✓ Nói to và rõ ràng hơn
- ✓ Kiểm tra VAT bằng câu đơn hơn

### "Error: Azure Speech Key"

- ✓ Kiểm tra `.env` có đúng định dạng
- ✓ Kiểm tra key có hợp lệ không
- ✓ Kiểm tra region có chính xác (vd: "eastasia", "southeastasia")

### Ghi âm Mic không hoạt động

- ✓ Kiểm tra browser có yêu cầu cấp quyền mic
- ✓ Bật micro trong Settings
- ✓ Thử dùng Chrome/Chromium cho tốt nhất

## 📝 Ví Dụ Câu Tham Chiếu

- "Hello world, this is a test."
- "The quick brown fox jumps over the lazy dog."
- "Azure AI Speech services are amazing."
- Hoặc bất kỳ câu tiếng Anh nào bạn muốn

## 💡 Mẹo Sử Dụng

1. **Câu ngắn, rõ ràng** → Độ chính xác cao hơn
2. **Nói bình thường** → Không cần nói quá chậm
3. **Thử nhiều lần** → Để xem tiến bộ
4. **Kiểm tra phoneme** → Để phát hiện lỗi cụ thể

## 📞 Hỗ Trợ

- [Azure Speech Documentation](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/)
- [Streamlit Docs](https://docs.streamlit.io/)
- Kiểm tra logs để xem lỗi chi tiết
