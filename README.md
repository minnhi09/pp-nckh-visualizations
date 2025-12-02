# 📊 PHÂN TÍCH DỮ LIỆU KHẢO SÁT QUẢN LÝ FILE NHÓM
# Survey Data Analysis: Group File Management Tool

Dự án phân tích dữ liệu khảo sát nhu cầu công cụ quản lý file nhóm cho sinh viên Khoa CNTT

---

## 📁 CẤU TRÚC DỰ ÁN

```
KhaoSat/
├── data.csv                      # Dữ liệu khảo sát gốc (50 responses)
├── content.md                    # Nội dung phân tích từ báo cáo
├── form.html                     # Form Google khảo sát
├── form-meta-data/               # Metadata của form
│
├── ANALYSIS_REPORT.md            # 📄 BÁO CÁO PHÂN TÍCH TỔNG HỢP
│
├── visualize_survey.py           # 🎨 Script trực quan hóa cơ bản
├── advanced_analysis.py          # 🔬 Script phân tích nâng cao
│
├── visualizations/               # 📊 Biểu đồ cơ bản (8 files)
│   ├── fig_2_1_tool_distribution.png
│   ├── fig_2_2_satisfaction.png
│   ├── fig_2_3_search_and_lost.png
│   ├── fig_2_4_organization_methods.png
│   ├── fig_2_5_difficulty_heatmap.png
│   ├── fig_2_6_satisfaction_by_tool.png
│   ├── fig_2_7_resend_frequency.png
│   └── table_2_1_feature_ranking.png
│
└── advanced_viz/                 # 📈 Biểu đồ nâng cao (5 files)
    ├── tool_segmentation_analysis.png
    ├── correlation_matrix.png
    ├── user_segmentation.png
    ├── time_series_analysis.png
    └── summary_dashboard.png
```

---

## 🎯 MỤC TIÊU PHÂN TÍCH

1. **Hiểu thói quen sử dụng** công cụ chia sẻ file của sinh viên
2. **Đánh giá mức độ hài lòng** với công cụ hiện tại
3. **Xác định các khó khăn** trong quản lý file nhóm
4. **Ưu tiên các tính năng** mà sinh viên mong muốn
5. **Phân tích tương quan** giữa các biến

---

## 📊 CÁC BIỂU ĐỒ TRỰC QUAN HÓA

### 🎨 Cơ bản (visualizations/)

| File | Mô tả | Loại biểu đồ |
|------|-------|--------------|
| `fig_2_1_tool_distribution.png` | Phân bố công cụ chia sẻ file | Pie chart |
| `fig_2_2_satisfaction.png` | Mức độ hài lòng | Bar chart |
| `fig_2_3_search_and_lost.png` | Thời gian tìm file & tần suất mất file | Dual bar chart |
| `fig_2_4_organization_methods.png` | Phương pháp tổ chức file | Horizontal bar |
| `fig_2_5_difficulty_heatmap.png` | Xếp hạng các khó khăn | Heatmap |
| `fig_2_6_satisfaction_by_tool.png` | Hài lòng theo công cụ | Box plot |
| `fig_2_7_resend_frequency.png` | Tần suất nhờ gửi lại file | Bar chart |
| `table_2_1_feature_ranking.png` | Xếp hạng tính năng mong muốn | Horizontal bar |

### 🔬 Nâng cao (advanced_viz/)

| File | Mô tả | Phân tích |
|------|-------|-----------|
| `tool_segmentation_analysis.png` | Phân tích chi tiết theo công cụ | 4 subplots: satisfaction, search time, lost freq, organization |
| `correlation_matrix.png` | Ma trận tương quan Spearman | Heatmap 13x13 variables |
| `user_segmentation.png` | Phân nhóm người dùng | Pie + grouped bar chart |
| `time_series_analysis.png` | Phân tích theo giờ phản hồi | Time series plots |
| `summary_dashboard.png` | Dashboard tổng hợp metrics | 6 KPIs + tool distribution |

---

## 🚀 CÁCH SỬ DỤNG

### Yêu cầu hệ thống

```bash
Python 3.8+
pandas
matplotlib
seaborn
scipy
numpy
```

### Cài đặt

```bash
# Tạo virtual environment
python -m venv venv

# Kích hoạt (Windows)
.\venv\Scripts\activate

# Cài đặt thư viện
pip install pandas matplotlib seaborn scipy numpy
```

### Chạy phân tích

#### 1. Trực quan hóa cơ bản

```bash
python visualize_survey.py
```

**Output:**
- 8 biểu đồ trong thư mục `visualizations/`
- Thống kê chi tiết trên console
- Các phát hiện chính

#### 2. Phân tích nâng cao

```bash
python advanced_analysis.py
```

**Output:**
- 5 biểu đồ phân tích sâu trong `advanced_viz/`
- Correlation matrix
- User segmentation analysis
- Chi-square test results  
- Time series insights

---

## 📈 KẾT QUẢ CHÍNH

### 🔑 Phát hiện quan trọng

✅ **Công cụ hiện tại:**
- Zalo chiếm 38%, Messenger 30% → **68% dùng app nhắn tin**
- Chỉ 20% dùng Google Drive (công cụ chuyên về file)

✅ **Mức độ hài lòng:**
- Trung bình: **3.04/5.0** (SD=1.12)
- 64% trung lập hoặc không hài lòng
- Chi-square test: **p=0.0399** → Có sự khác biệt có ý nghĩa giữa các công cụ

✅ **Vấn đề lớn nhất:**
- **84%** mất >5 phút để tìm file cũ
- **32%** thường xuyên không tìm thấy file
- **70%** thường xuyên gặp tình huống mất file

✅ **Tính năng ưu tiên:**
1. 🥇 **Tìm kiếm AI** - 76%
2. 🥈 **Thông báo real-time** - 70%
3. 🥉 **Chat tích hợp** - 64%

### 🔬 Tương quan (Correlation Insights)

**Tương quan mạnh (|r| > 0.3):**
- Satisfaction ↔ Search time: **r = -1.000** 📉
- Satisfaction ↔ Time wasted: **r = 0.983** ✅
- Satisfaction ↔ Lost frequency: **r = -0.973** 📉

→ **Càng mất thời gian tìm file và mất file nhiều, càng không hài lòng**

### 👥 Phân nhóm người dùng

| Nhóm | Số lượng | % | Đặc điểm |
|------|----------|---|----------|
| **Ít vấn đề** | 38 | 76% | Hài lòng, tìm file nhanh |
| **Trung bình** | 9 | 18% | Thỉnh thoảng gặp vấn đề |
| **Nhiều vấn đề** | 3 | 6% | Rất không hài lòng, mất file thường xuyên |

---

## 💡 KHUYẾN NGHỊ

### Cho nhà phát triển:

1. **Ưu tiên tính năng AI Search**
   - 76% sinh viên cần
   - Tìm theo ngữ cảnh, không chỉ tên file
   - Gợi ý thông minh

2. **Tích hợp thông báo real-time**
   - 70% sinh viên muốn biết khi có file mới
   - Push notification cho mobile
   - Email digest cho desktop

3. **Quản lý phiên bản tự động**
   - Tự động đánh số version
   - Track changes
   - Rollback dễ dàng

4. **Chat tích hợp trong app**
   - Không cần chuyển qua Zalo/Messenger
   - Context-aware (liên kết với file đang bàn)

### Cho sinh viên:

1. Cần **quy tắc đặt tên file** rõ ràng
2. Sử dụng **folder structure** có hệ thống
3. Backup file quan trọng
4. Thử nghiệm công cụ chuyên dụng như Google Drive

---

## 📊 PHƯƠNG PHÁP PHÂN TÍCH

### Thống kê mô tả
- Frequency distribution
- Mean, Median, Standard Deviation
- Percentage analysis
- Cross-tabulation

### Thống kê suy luận
- **Spearman's Correlation** (ordinal data)
  - ρ coefficient
  - p-value testing (α = 0.01)
- **Chi-square test** (independence)
  - χ² statistic
  - p-value < 0.05

### Trực quan hóa
- Pie charts
- Bar charts (single, grouped, stacked)
- Box plots
- Heatmaps
- Time series plots
- Correlation matrices

---

## 📝 DỮ LIỆU KHẢO SÁT

### Cấu trúc dữ liệu (17 cột)

| Cột | Loại | Giá trị |
|-----|------|---------|
| `Dấu thời gian` | Datetime | 02/12/2025 08:15-19:58 |
| `Công cụ` | Categorical | Zalo, Messenger, Google Drive, Email |
| `Độ hài lòng` | Ordinal | 1-5 (Likert scale) |
| `Thời gian tìm file` | Ordinal | <1 phút, 1-5, 5-15, >15, Không tìm thấy |
| `Tần suất mất file` | Ordinal | 5 levels |
| `Phương pháp tổ chức` | Categorical | Không có, Đặt tên, Folders, Tags |
| `Số lần nhờ gửi lại` | Ordinal | 0, 1-2, 3-5, >5 lần |
| `Vấn đề lớn nhất` | Text | Open-ended |
| `Xếp hạng khó khăn [1-5]` | Ordinal | 1=quan trọng nhất, 5=ít quan trọng |
| `Mức độ đồng ý [1-5]` | Ordinal | 1=rất đồng ý, 5=rất không đồng ý |

**Tổng:** 50 phản hồi hợp lệ

---

## 🛠️ CÔNG NGHỆ SỬ DỤNG

| Library | Version | Mục đích |
|---------|---------|----------|
| **pandas** | 2.x | Data manipulation |
| **matplotlib** | 3.x | Plotting |
| **seaborn** | 0.13+ | Statistical visualization |
| **scipy** | 1.x | Statistical tests |
| **numpy** | 1.x | Numerical operations |

---

## 📄 TÀI LIỆU THAM KHẢO

- `ANALYSIS_REPORT.md` - Báo cáo chi tiết phân tích
- `content.md` - Nội dung tóm tắt từ paper

---

## 👨‍💻 AUTHOR

**Project:** Survey Data Visualization for Group File Management  
**Date:** December 2025  
**Institution:** Khoa CNTT, ĐH Đà Lạt

---

## 📧 LIÊN HỆ

Nếu có thắc mắc về phân tích hoặc cần tùy chỉnh biểu đồ, vui lòng liên hệ qua email.

---

## 📜 LICENSE

MIT License - Free to use for academic purposes

---

## 🙏 LỜI CẢM ƠN

Cảm ơn 50 sinh viên đã tham gia khảo sát và cung cấp dữ liệu quý báu!

---

**Last Updated:** 02/12/2025
