# Ước tính Chi phí: Đánh giá Phát âm Azure AI Speech

## Giả định

- **Mô hình định giá**: Trả theo mức sử dụng (đánh giá phát âm thời gian thực)
- **Chi phí cơ bản**: Speech to Text Standard - $1.00 mỗi giờ âm thanh
- **Chi phí bổ sung**: Pronunciation Assessment - $0.30 mỗi giờ âm thanh
- **Tổng chi phí mỗi giờ**: $1.30
- **Thời lượng đánh giá trung bình**: 30 giây (0.00833 giờ)
- **Chi phí mỗi đánh giá**: $0.01083
- **Kỳ thanh toán**: Hàng tháng
- **Đơn vị tiền tệ**: USD

## Phân tích Chi phí

| Đánh giá/Tháng | Tổng Giờ Âm thanh | Ước tính Chi phí/Tháng |
| --------------- | ----------------- | ---------------------- |
| 1,000           | 8.33              | $10.83                 |
| 2,000           | 16.67             | $21.66                 |
| 3,000           | 25.00             | $32.50                 |
| 4,000           | 33.33             | $43.33                 |
| 5,000           | 41.67             | $54.17                 |
| 6,000           | 50.00             | $65.00                 |
| 7,000           | 58.33             | $75.83                 |
| 8,000           | 66.67             | $86.67                 |
| 9,000           | 75.00             | $97.50                 |
| 10,000          | 83.33             | $108.33                |

## Xem xét Bổ sung

### Mức Miễn phí

- 5 giờ âm thanh miễn phí mỗi tháng cho Speech to Text (Standard)
- Pronunciation Assessment bổ sung có thể không đủ điều kiện miễn phí
- Đối với mức sử dụng thấp (lên đến ~600 đánh giá), chi phí có thể giảm hoặc bằng không

### Các Mức Cam kết (Định giá Giảm giá)

Đối với khối lượng cao hơn, các mức cam kết cung cấp tiết kiệm đáng kể:

| Mức          | Giờ/Tháng | Chi phí/Giờ | Tiết kiệm |
| ------------ | --------- | ----------- | --------- |
| 2,000 giờ    | 2,000     | $0.80       | 38%       |
| 10,000 giờ   | 10,000    | $0.65       | 50%       |
| 50,000 giờ   | 50,000    | $0.50       | 62%       |

_Lưu ý: Chi phí bổ sung cũng được giảm giá tỷ lệ thuận_

### Chi phí Khác

- **Quản lý Tài nguyên Azure**: Chi phí bổ sung tối thiểu
- **Chuyển dữ liệu**: Thường được bao gồm trong định giá Azure
- **Lưu trữ**: Nếu tệp âm thanh được lưu trữ trong Azure Blob Storage

### Chiến lược Tối ưu hóa Chi phí

1. Sử dụng xử lý hàng loạt cho đánh giá không thời gian thực (không có chi phí bổ sung)
2. Triển khai các mức cam kết cho mức sử dụng dự đoán được
3. Tối ưu hóa thời lượng âm thanh (đánh giá ngắn hơn giảm chi phí)
4. Lưu trữ kết quả khi có thể để tránh xử lý lặp lại

### Lưu ý về Định giá

- Giá là ước tính dựa trên định giá Azure hiện tại (tính đến 2024)
- Chi phí thực tế có thể thay đổi dựa trên vùng, cấu hình cụ thể và thỏa thuận Azure
- Pronunciation Assessment yêu cầu dịch vụ Speech to Text
- Xử lý thời gian thực phát sinh chi phí cao hơn xử lý hàng loạt
