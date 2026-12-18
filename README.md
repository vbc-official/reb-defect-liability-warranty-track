# Theo dõi thời hạn bảo hành công trình và giải tỏa tiền giữ lại (Retention)

> **Nhóm chuyên môn:** Bất động sản, Xây dựng & Đấu thầu | **Kho độc lập:** `vbc-official/reb-defect-liability-warranty-track` | **Giấy phép:** MIT

Quản lý giai đoạn bảo hành công trình (Defect Liability Period - DLP), quy trình tiếp nhận và xử lý sự cố bảo hành, nghiệm thu hết hạn bảo hành và thủ tục giải tỏa tiền giữ lại (Retention Money) hoặc Bảo lãnh bảo hành.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Theo dõi thời hạn bảo hành công trình và giải tỏa tiền giữ lại (Retention)** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Khi công trình vừa hoàn thành nghiệm thu bàn giao đưa vào sử dụng và bước vào thời hạn bảo hành (12-24 tháng).
- Khi phát sinh hư hỏng, thấm dột, lỗi thiết bị trong thời gian bảo hành và cần điều phối nhà thầu khắc phục kịp thời.
- Khi kết thúc thời hạn bảo hành và nhà thầu lập hồ sơ đề nghị giải tỏa 5% tiền giữ lại (hoặc hủy Bảo lãnh bảo hành).

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `reb-defect-liability-warranty-track` để thực hiện: Theo dõi thời hạn bảo hành công trình và giải tỏa tiền giữ lại (Retention)."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Theo dõi thời hạn bảo hành công trình và giải tỏa tiền giữ lại (Retention)."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Theo dõi thời hạn bảo hành công trình và giải tỏa tiền giữ lại (Retention)."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Nghị định 06/2021/NĐ-CP (Điều 28, 29, 30 về Bảo hành công trình xây dựng).
- Nghị định 37/2015/NĐ-CP về mức tiền bảo hành công trình và điều kiện hoàn trả tiền giữ lại.
- Thông lệ hợp đồng xây dựng FIDIC (Điều 11 về Defects Liability và Performance Certificate).

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Biên bản nghiệm thu bàn giao công trình** | Ngày nghiệm thu đưa công trình vào sử dụng (TOC) làm mốc bắt đầu tính thời hạn bảo hành. |
| **Quy định bảo hành trong hợp đồng** | Thời hạn bảo hành (12 hay 24 tháng), mức tiền giữ lại (3%-5% giá trị quyết toán) và thời hạn phản hồi sự cố. |
| **Sổ theo dõi lỗi bảo hành (Defect Log)** | Danh sách các thông báo lỗi phát sinh trong kỳ DLP, thời gian phản hồi, biên bản khắc phục xong. |
| **Hồ sơ bảo lãnh bảo hành (nếu có)** | Thư bảo lãnh bảo hành ngân hàng thay thế tiền mặt giữ lại và ngày hết hạn bảo lãnh. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Biên bản nghiệm thu bàn giao công trình": "<Ngày nghiệm thu đưa công trình vào sử dụng (TOC)>",
  "Quy định bảo hành trong hợp đồng": "<Thời hạn bảo hành (12 hay 24 tháng), mức tiền gi>",
  "Sổ theo dõi lỗi bảo hành (Defect Log)": "<Danh sách các thông báo lỗi phát sinh trong kỳ D>",
  "Hồ sơ bảo lãnh bảo hành (nếu có)": "<Thư bảo lãnh bảo hành ngân hàng thay thế tiền mặ>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Xác lập mốc bắt đầu và kết thúc thời hạn bảo hành (DLP)
  - Ghi nhận ngày ký Biên bản nghiệm thu bàn giao hoàn thành công trình (TOC) làm ngày bắt đầu DLP.
  - Thiết lập lịch nhắc kiểm tra tổng thể định kỳ (thường 6 tháng/lần và 30 ngày trước khi kết thúc DLP).

### Bước 2: Thiết lập quy trình thông báo và xử lý lỗi bảo hành (Defect Notification)
  - Khi phát sinh lỗi (thấm dột, nứt, hỏng thiết bị MEP), Chủ đầu tư gửi Phiếu yêu cầu bảo hành kèm ảnh chụp và ấn định thời hạn khắc phục (ví dụ: 24h với sự cố khẩn, 7 ngày với lỗi thông thường).
  - Nếu nhà thầu không khắc phục đúng hạn sau khi đã nhắc nhở bằng văn bản, Chủ đầu tư có quyền thuê bên thứ ba sửa chữa và khấu trừ chi phí trực tiếp vào tiền giữ lại (Retention).

### Bước 3: Theo dõi cơ chế thay thế tiền giữ lại bằng Bảo lãnh bảo hành
  - Trường hợp nhà thầu muốn rút 5% tiền mặt giữ lại ngay sau khi bàn giao: kiểm tra hợp đồng có cho phép nộp Thư bảo lãnh bảo hành ngân hàng vô điều kiện tương đương 5% để đổi lấy tiền mặt hay không.
  - Kiểm tra hiệu lực Bảo lãnh bảo hành phải vượt quá ngày hết hạn DLP ít nhất 30 ngày.

### Bước 4: Kiểm tra nghiệm thu kết thúc thời hạn bảo hành (Final Inspection)
  - Trước ngày hết hạn DLP 15-30 ngày, tổ chức kiểm tra lại toàn bộ công trình và rà soát toàn bộ các lỗi đã thông báo trong kỳ DLP.
  - Đảm bảo 100% các lỗi bảo hành đã được khắc phục triệt để và ký Biên bản xác nhận hoàn thành nghĩa vụ bảo hành công trình.

### Bước 5: Thực hiện thủ tục giải tỏa tiền giữ lại / hoàn trả Bảo lãnh bảo hành
  - Nhà thầu nộp Hồ sơ đề nghị giải tỏa Retention gồm: Đề nghị thanh toán, Biên bản xác nhận hoàn thành bảo hành, Biên bản đối chiếu công nợ.
  - Chủ đầu tư giải ngân phần tiền giữ lại (hoặc gửi văn bản xác nhận giải tỏa Bảo lãnh bảo hành cho ngân hàng).

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Thời hạn bảo hành tối thiểu theo Nghị định 06/2021/NĐ-CP: Không ít hơn 24 tháng đối với công trình cấp đặc biệt và cấp I; không ít hơn 12 tháng đối với các công trình cấp còn lại (kể từ ngày nghiệm thu đưa vào sử dụng).
- Mức tiền bảo hành công trình sử dụng vốn nhà nước (Nghị định 06/2021): 3% giá trị hợp đồng đối với công trình có thời hạn bảo hành >= 24 tháng; 5% đối với công trình có thời hạn bảo hành 12 tháng.
- Chi phí sửa chữa bên thứ ba = Chi phí thực tế thuê đơn vị khắc phục + Chi phí quản lý (nếu hợp đồng quy định), được trừ thẳng vào Retention Money.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Không lập Biên bản xác nhận bàn giao (TOC) rõ ràng khiến các bên tranh cãi về mốc bắt đầu tính 12-24 tháng bảo hành.
- [!] Chủ đầu tư tự ý thuê bên thứ ba sửa lỗi mà không gửi thông báo yêu cầu bảo hành và ấn định thời hạn hợp lý cho nhà thầu trước, dẫn đến không thể khấu trừ tiền giữ lại.
- [!] Nhà thầu quên theo dõi ngày hết hạn DLP nên không làm thủ tục nghiệm thu kết thúc bảo hành, để tiền giữ lại bị treo nhiều năm.

### Checklist đầu ra bắt buộc
- [ ] Sổ theo dõi Thời hạn bảo hành và Danh mục lỗi bảo hành (DLP & Defect Register).
- [ ] Mẫu Phiếu yêu cầu bảo hành (Defect Notification) và Biên bản nghiệm thu khắc phục lỗi.
- [ ] Mẫu Biên bản xác nhận hoàn thành nghĩa vụ bảo hành công trình.
- [ ] Checklist hồ sơ đề nghị giải tỏa tiền giữ lại (Retention Release) hoặc hoàn trả Bảo lãnh bảo hành.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/reb-defect-liability-warranty-track.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\reb-defect-liability-warranty-track` (Windows) hoặc `~/.gemini/config/plugins/reb-defect-liability-warranty-track` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/reb-defect-liability-warranty-track/` vào `.agents/skills/reb-defect-liability-warranty-track` hoặc `.claude/skills/reb-defect-liability-warranty-track`.

### Cấu trúc tệp trong Repository
```text
reb-defect-liability-warranty-track/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/reb-defect-liability-warranty-track/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
