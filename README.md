# 🎤 Azure AI Speech Pronunciation Assessment API

FastAPI backend để đánh giá phát âm tiếng Anh từ file âm thanh sử dụng Azure AI Speech Service.

## ✨ Tính năng chính

- 🚀 **FastAPI Backend**: REST API để tích hợp dễ dàng
- 📊 **Đánh giá phát âm**: Phân tích chi tiết độ chính xác, phát âm, hoàn thiện và lưu loát
- 🔍 **Phân tích phoneme**: Đánh giá từng âm tiết trong từ
- 📝 **So sánh với mẫu**: Đánh giá so với câu văn bản tham chiếu
- 📋 **Structured Response**: JSON response với Pydantic models

## 🚀 Cài đặt

### 1. Cài đặt dependencies

```bash
pip install -r requirements.txt
```

### 2. Cấu hình Azure Speech Service

Chỉnh sửa file `.env`:

```env
AZURE_SPEECH_KEY=your_speech_key_here
AZURE_SPEECH_REGION=eastus
```

> **Lưu ý**: Thay thế `your_speech_key_here` bằng key thực tế từ Azure Portal.

## 🎯 Sử dụng

### Chạy API server

```bash
python main.py
```

API sẽ chạy tại: http://localhost:8000

### API Documentation

Truy cập Swagger UI: http://localhost:8000/docs

## React Frontend

Nếu bạn muốn dùng frontend React, thư mục nằm ở `frontend/`.

Chạy frontend bằng:

```bash
cd frontend
npm install
npm start
```

Frontend sẽ gửi yêu cầu tới endpoint `/assess`.

### Endpoint chính

#### POST `/assess`

Đánh giá phát âm từ file âm thanh.

**Request:**
- `file`: File âm thanh (WAV/MP3/OGG)
- `reference_text`: Văn bản tham chiếu

**Response:**
```json
{
  "success": true,
  "recognized_text": "Hello world, how are you?",
  "reference_text": "Hello world, how are you?",
  "pronunciation_result": {
    "accuracy_score": 95.2,
    "pronunciation_score": 92.8,
    "completeness_score": 98.5,
    "fluency_score": 88.3,
    "words": [
      {
        "word": "Hello",
        "accuracy_score": 96.5,
        "phonemes": [
          {"phoneme": "h", "accuracy_score": 98.2},
          {"phoneme": "ɛ", "accuracy_score": 95.8}
        ]
      }
    ]
  }
}
```

### Test API với curl

```bash
curl -X POST "http://localhost:8000/assess" \
  -F "file=@audio.wav" \
  -F "reference_text=Hello world, this is a test"
```

## 🧪 Test cấu hình

Trước khi sử dụng, hãy test cấu hình Azure:

```bash
python test_config.py
```

Nếu thấy "🎉 Cấu hình Azure thành công!" thì bạn đã sẵn sàng sử dụng API.

### Test API

Sau khi khởi động server, test API:

```bash
python test_api.py
```

## 📋 Yêu cầu hệ thống

- **Python**: 3.7+
- **Internet**: Kết nối ổn định để gọi Azure API
- **Azure Account**: Có tài khoản Azure với Speech Service

## 🔧 Cấu hình Azure Speech Service

1. Truy cập [Azure Portal](https://portal.azure.com)
2. Tạo resource **Speech** hoặc **Cognitive Services**
3. Sao chép **Key** và **Region** vào file `.env`

## 🐛 Xử lý sự cố

### Lỗi API Response
- Kiểm tra file âm thanh có đúng định dạng không (WAV/MP3/OGG)
- Đảm bảo văn bản tham chiếu không rỗng
- Kiểm tra kết nối internet

### Lỗi Azure Authentication
- Kiểm tra AZURE_SPEECH_KEY và AZURE_SPEECH_REGION trong .env
- Đảm bảo Azure resource còn active và có quota

### Lỗi "Không thể nhận dạng giọng nói"
- File âm thanh có thể không rõ ràng
- Có thể không phải tiếng Anh
- Kiểm tra format file (16kHz mono recommended)

## 📊 Giải thích điểm số

- **Độ chính xác (Accuracy)**: Độ chính xác của từ so với mẫu
- **Phát âm (Pronunciation)**: Chất lượng phát âm âm tiết
- **Hoàn thiện (Completeness)**: Tỷ lệ từ được phát âm đầy đủ
- **Lưu loát (Fluency)**: Độ mượt mà và nhịp điệu

## 🤝 Đóng góp

Mọi đóng góp đều được chào đón! Vui lòng tạo issue hoặc pull request.

## 📄 License

MIT License
3. **Chuẩn bị**: Ứng dụng sẽ đếm ngược 3 giây
4. **Ghi âm**: Nói rõ ràng câu mẫu vào micro
5. **Đánh giá**: Nhận kết quả chi tiết về phát âm

### Ví dụ đầu ra

```
🎤 AZURE AI SPEECH - ĐÁNH GIÁ PHÁT ÂM
============================================================

📝 NHẬP CÂU MẪU
------------------------------
Nhập câu mẫu (Enter để dùng mặc định): Hello world, how are you?

🎯 Câu mẫu: 'Hello world, how are you?'
⏱️  Thời gian ghi âm: 5 giây
============================================================

🎙️ Chuẩn bị ghi âm 5 giây...
📝 Hãy đọc rõ ràng: 3...2...1...🎤 Bắt đầu ghi âm!
✅ Ghi âm hoàn thành!
🔍 Đang phân tích phát âm...

✅ NHẬN DẠNG THÀNH CÔNG!
📝 Văn bản nhận dạng: 'Hello world, how are you?'
🎯 Văn bản tham chiếu: 'Hello world, how are you?'

==================================================
📊 ĐIỂM SỐ TỔNG THỂ
==================================================
  🎯 Độ chính xác: 95.2/100
  🗣️  Phát âm:     92.8/100
  📝 Hoàn thiện:   98.5/100
  ⚡ Lưu loát:     88.3/100

==================================================
🔍 CHI TIẾT TỪNG TỪ
==================================================

📝 Từ: 'Hello' (Độ chính xác: 96.5)
   Phonemes:
     ✅ h: 98.2
     ✅ ɛ: 95.8
     ✅ l: 97.1
     ✅ o: 94.3
     ✅ ʊ: 96.7
```

## 📋 Yêu cầu hệ thống

- **Python**: 3.7+
- **Micro**: Có micro hoạt động
- **Internet**: Kết nối ổn định để gọi Azure API
- **Azure Account**: Có tài khoản Azure với Speech Service

## 🔧 Cấu hình Azure Speech Service

1. Truy cập [Azure Portal](https://portal.azure.com)
2. Tạo resource **Speech** hoặc **Cognitive Services**
3. Sao chép **Key** và **Region** vào file `.env`

## 🐛 Xử lý sự cố

### Lỗi "Không thể nhận dạng giọng nói"
- Kiểm tra micro có hoạt động không
- Đảm bảo nói tiếng Anh rõ ràng
- Kiểm tra kết nối internet

### Lỗi Azure Authentication
- Kiểm tra AZURE_SPEECH_KEY và AZURE_SPEECH_REGION trong .env
- Đảm bảo Azure resource còn active và có quota

### Lỗi ghi âm
- Cài đặt lại sounddevice: `pip install sounddevice --upgrade`
- Kiểm tra quyền truy cập micro

## 📊 Giải thích điểm số

- **Độ chính xác (Accuracy)**: Độ chính xác của từ so với mẫu
- **Phát âm (Pronunciation)**: Chất lượng phát âm âm tiết
- **Hoàn thiện (Completeness)**: Tỷ lệ từ được phát âm đầy đủ
- **Lưu loát (Fluency)**: Độ mượt mà và nhịp điệu

## 🤝 Đóng góp

Mọi đóng góp đều được chào đón! Vui lòng tạo issue hoặc pull request.

## 📄 License

MIT License

```bash
streamlit run streamlit_app.py
```

Sau đó mở trình duyệt đến địa chỉ hiển thị (thường là http://localhost:8501)

## Giao diện Web

Giao diện Streamlit cho phép:

- Upload tệp âm thanh WAV
- Nhập văn bản tham chiếu tùy chỉnh
- Hiển thị điểm số tổng thể
- Xem chi tiết phát âm từng từ và phoneme

## Kết quả giao

- `technical_note.md`: Phân tích ưu và nhược điểm
- `cost_estimation.md`: Dự báo chi phí cho 1.000-10.000 đánh giá/tháng
- `main.py`: Mã proof of concept
- `streamlit_app.py`: Giao diện web để test dễ dàng

## Cách Test

### Phương thức 1: Giao diện Web (Khuyến nghị ⭐)

```bash
streamlit run streamlit_app.py
```

Mở trình duyệt đến http://localhost:8501

**Tính năng:**

- ✅ Upload tệp WAV
- ✅ Ghi âm trực tiếp từ Mic (WebRTC)
- ✅ Nhập văn bản tham chiếu tùy chỉnh
- ✅ Hiển thị kết quả trực quan với biểu đồ

### Phương thức 2: Command Line

```bash
python main.py
```

**Menu:**

1. Nhập file WAV hoặc ghi âm từ Mic
2. Nhập văn bản tham chiếu
3. Xem kết quả chi tiết

### Chuẩn bị Audio Input

**Để có tệp WAV:**

- Dùng phần mềm ghi âm (Audacity, GarageBand, v.v.)
- Hoặc ghi âm từ Mic trực tiếp qua ứng dụng

**Để ghi âm từ Mic:**

- Nếu dùng CLI: Chương trình sẽ tự động ghi âm
- Nếu dùng Web: Click "Start" để bắt đầu, sau đó "Stop & Đánh giá"
