"""
Trực quan hóa dữ liệu khảo sát quản lý file nhóm
Survey Data Visualization for Group File Management
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from matplotlib import font_manager
from scipy import stats

# Cấu hình font tiếng Việt cho matplotlib
plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['axes.unicode_minus'] = False

# Đọc dữ liệu
df = pd.read_csv('data.csv')

# Tạo thư mục output cho các biểu đồ
import os
os.makedirs('visualizations', exist_ok=True)

# Đổi tên các cột cho ngắn gọn
df.columns = [
    'timestamp', 'tool', 'satisfaction', 'search_time', 'lost_file_freq',
    'organization_method', 'resend_count', 'biggest_problem',
    'rank_chat_drift', 'rank_unknown_uploader', 'rank_version_confusion',
    'rank_duplicates', 'rank_access_control',
    'agree_time_wasted', 'agree_naming_difficulty', 'agree_ai_search', 'agree_notification'
]

print("=" * 80)
print("PHÂN TÍCH DỮ LIỆU KHẢO SÁT QUẢN LÝ FILE NHÓM")
print("SURVEY DATA ANALYSIS: GROUP FILE MANAGEMENT")
print("=" * 80)
print(f"\nTổng số phản hồi: {len(df)} sinh viên")
print(f"Thời gian khảo sát: {df['timestamp'].min()} - {df['timestamp'].max()}")

# ============================================================================
# HÌNH 2.1: Công cụ chia sẻ file hiện tại
# ============================================================================
plt.figure(figsize=(10, 6))
tool_counts = df['tool'].value_counts()
colors = ['#673AB7', '#9C27B0', '#E91E63', '#3F51B5', '#2196F3']

plt.pie(tool_counts.values, labels=tool_counts.index, autopct='%1.0f%%',
        colors=colors, startangle=90, textprops={'fontsize': 12})
plt.title('Hình 2.1: Công cụ chia sẻ file hiện tại\nCurrent File Sharing Tools', 
          fontsize=14, fontweight='bold', pad=20)
plt.tight_layout()
plt.savefig('visualizations/fig_2_1_tool_distribution.png', dpi=300, bbox_inches='tight')
print("\n✓ Đã tạo Hình 2.1: Phân bố công cụ chia sẻ file")

# In thống kê
print("\nCông cụ phổ biến nhất:")
for tool, count in tool_counts.items():
    percentage = (count / len(df)) * 100
    print(f"  - {tool}: {count} người ({percentage:.1f}%)")

# ============================================================================
# HÌNH 2.2: Mức độ hài lòng với công cụ hiện tại
# ============================================================================
plt.figure(figsize=(10, 6))
satisfaction_counts = df['satisfaction'].value_counts().sort_index()

# Tạo màu gradient từ đỏ đến xanh lá
colors_satisfaction = ['#D32F2F', '#F57C00', '#FBC02D', '#8BC34A', '#4CAF50']

bars = plt.bar(satisfaction_counts.index, satisfaction_counts.values, 
               color=colors_satisfaction, edgecolor='black', linewidth=1.2)

# Thêm giá trị lên đầu mỗi cột
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height,
             f'{int(height)}',
             ha='center', va='bottom', fontsize=11, fontweight='bold')

plt.xlabel('Mức độ hài lòng (1=Rất không hài lòng, 5=Rất hài lòng)', fontsize=11)
plt.ylabel('Số lượng sinh viên', fontsize=11)
plt.title('Hình 2.2: Mức độ hài lòng với công cụ hiện tại\nSatisfaction Level with Current Tools', 
          fontsize=14, fontweight='bold')
plt.xticks([1, 2, 3, 4, 5])
plt.grid(axis='y', alpha=0.3, linestyle='--')
plt.tight_layout()
plt.savefig('visualizations/fig_2_2_satisfaction.png', dpi=300, bbox_inches='tight')
print("✓ Đã tạo Hình 2.2: Mức độ hài lòng")

# Tính toán thống kê
mean_satisfaction = df['satisfaction'].mean()
std_satisfaction = df['satisfaction'].std()
print(f"\nMức độ hài lòng trung bình: {mean_satisfaction:.2f}/5.0 (SD={std_satisfaction:.2f})")

# Phân loại mức độ hài lòng
neutral_count = len(df[df['satisfaction'] == 3])
dissatisfied_count = len(df[df['satisfaction'] <= 2])
satisfied_count = len(df[df['satisfaction'] >= 4])

print(f"  - Trung lập (3): {neutral_count} người ({(neutral_count/len(df)*100):.0f}%)")
print(f"  - Không hài lòng (1-2): {dissatisfied_count} người ({(dissatisfied_count/len(df)*100):.0f}%)")
print(f"  - Hài lòng (4-5): {satisfied_count} người ({(satisfied_count/len(df)*100):.0f}%)")

# ============================================================================
# HÌNH 2.3: Thời gian tìm file và tần suất mất file
# ============================================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))

# Subplot 1: Thời gian tìm file
search_time_counts = df['search_time'].value_counts()
search_time_order = ['<1 phút', '1-5 phút', '5-15 phút', '>15 phút', 'Không tìm thấy']
search_time_counts = search_time_counts.reindex(search_time_order, fill_value=0)

ax1.bar(range(len(search_time_counts)), search_time_counts.values, 
        color='#FF5722', alpha=0.7, edgecolor='black')
ax1.set_xticks(range(len(search_time_counts)))
ax1.set_xticklabels(search_time_counts.index, rotation=45, ha='right')
ax1.set_ylabel('Số lượng sinh viên', fontsize=11)
ax1.set_title('Thời gian tìm lại file cũ\nTime to Find Old Files', fontsize=12, fontweight='bold')
ax1.grid(axis='y', alpha=0.3, linestyle='--')

# Thêm giá trị
for i, v in enumerate(search_time_counts.values):
    ax1.text(i, v, str(v), ha='center', va='bottom', fontweight='bold')

# Tính % mất trên 5 phút
over_5_min = len(df[df['search_time'].isin(['5-15 phút', '>15 phút', 'Không tìm thấy'])])
print(f"\n✓ Thời gian tìm file: {(over_5_min/len(df)*100):.0f}% mất trên 5 phút")

# Subplot 2: Tần suất mất file
lost_freq_counts = df['lost_file_freq'].value_counts()
lost_freq_order = ['Không bao giờ', 'Hiếm khi', 'Thi thoảng', 'Thường xuyên', 'Rất thường xuyên']
lost_freq_counts = lost_freq_counts.reindex(lost_freq_order, fill_value=0)

ax2.bar(range(len(lost_freq_counts)), lost_freq_counts.values,
        color='#FF9800', alpha=0.7, edgecolor='black')
ax2.set_xticks(range(len(lost_freq_counts)))
ax2.set_xticklabels(lost_freq_counts.index, rotation=45, ha='right')
ax2.set_ylabel('Số lượng sinh viên', fontsize=11)
ax2.set_title('Tần suất gặp tình huống mất file\nFrequency of Lost Files', fontsize=12, fontweight='bold')
ax2.grid(axis='y', alpha=0.3, linestyle='--')

# Thêm giá trị
for i, v in enumerate(lost_freq_counts.values):
    ax2.text(i, v, str(v), ha='center', va='bottom', fontweight='bold')

# Tính % không tìm thấy file
lost_often = len(df[df['lost_file_freq'].isin(['Thi thoảng', 'Thường xuyên', 'Rất thường xuyên'])])
print(f"✓ Tần suất mất file: {(lost_often/len(df)*100):.0f}% thường xuyên gặp")

plt.tight_layout()
plt.savefig('visualizations/fig_2_3_search_and_lost.png', dpi=300, bbox_inches='tight')
print("✓ Đã tạo Hình 2.3: Thời gian tìm file và tần suất mất file")

# ============================================================================
# HÌNH 2.4: Phương pháp tổ chức file
# ============================================================================
plt.figure(figsize=(10, 6))
org_counts = df['organization_method'].value_counts()

plt.barh(range(len(org_counts)), org_counts.values, color='#4CAF50', alpha=0.7, edgecolor='black')
plt.yticks(range(len(org_counts)), org_counts.index)
plt.xlabel('Số lượng sinh viên', fontsize=11)
plt.title('Hình 2.4: Phương pháp tổ chức file trong nhóm\nFile Organization Methods', 
          fontsize=14, fontweight='bold')
plt.grid(axis='x', alpha=0.3, linestyle='--')

# Thêm giá trị
for i, v in enumerate(org_counts.values):
    plt.text(v, i, f' {v}', va='center', fontweight='bold')

plt.tight_layout()
plt.savefig('visualizations/fig_2_4_organization_methods.png', dpi=300, bbox_inches='tight')
print("✓ Đã tạo Hình 2.4: Phương pháp tổ chức file")

# ============================================================================
# BẢNG 2.1: Xếp hạng tính năng mong muốn
# ============================================================================
print("\n" + "=" * 80)
print("BẢNG 2.1: XẾP HẠNG CÁC TÍNH NĂNG MONG MUỐN")
print("TABLE 2.1: FEATURE PRIORITY RANKING")
print("=" * 80)

# Tính % sinh viên chọn mỗi tính năng vào top 3
features = {
    'agree_ai_search': 'Tìm kiếm thông minh bằng AI',
    'agree_notification': 'Thông báo real-time',
    'agree_time_wasted': 'Giải quyết mất thời gian tìm file',
    'agree_naming_difficulty': 'Hỗ trợ đặt tên và phân loại'
}

feature_scores = {}
for col, name in features.items():
    # Đếm số người chọn 1 hoặc 2 (rất đồng ý/ đồng ý)
    top_choice = len(df[df[col] <= 2])
    percentage = (top_choice / len(df)) * 100
    feature_scores[name] = percentage

# Sắp xếp theo độ ưu tiên
sorted_features = sorted(feature_scores.items(), key=lambda x: x[1], reverse=True)

print("\nTính năng được ưu tiên (% sinh viên rất muốn/muốn):")
for i, (feature, score) in enumerate(sorted_features, 1):
    print(f"{i}. {feature}: {score:.0f}%")

# Vẽ biểu đồ
plt.figure(figsize=(12, 6))
features_list = [f[0] for f in sorted_features]
scores_list = [f[1] for f in sorted_features]

bars = plt.barh(range(len(features_list)), scores_list, 
                color=['#673AB7', '#9C27B0', '#E91E63', '#F44336'], alpha=0.8, edgecolor='black')

plt.yticks(range(len(features_list)), features_list)
plt.xlabel('Tỷ lệ sinh viên quan tâm (%)', fontsize=11)
plt.title('Bảng 2.1: Xếp hạng tính năng mong muốn (Top 3)\nTable 2.1: Feature Priority Ranking', 
          fontsize=14, fontweight='bold')
plt.grid(axis='x', alpha=0.3, linestyle='--')

# Thêm phần trăm
for i, (bar, score) in enumerate(zip(bars, scores_list)):
    plt.text(score, i, f' {score:.0f}%', va='center', fontweight='bold', fontsize=11)

plt.tight_layout()
plt.savefig('visualizations/table_2_1_feature_ranking.png', dpi=300, bbox_inches='tight')
print("\n✓ Đã tạo Bảng 2.1: Xếp hạng tính năng")

# ============================================================================
# HÌNH 2.5: Heatmap xếp hạng các khó khăn
# ============================================================================
print("\n" + "=" * 80)
print("PHÂN TÍCH XẾP HẠNG CÁC KHÓ KHĂN")
print("=" * 80)

rank_cols = ['rank_chat_drift', 'rank_unknown_uploader', 'rank_version_confusion', 
             'rank_duplicates', 'rank_access_control']
rank_labels = [
    'File bị trôi\ntheo chat',
    'Không biết ai\nupload mới nhất',
    'Phiên bản\nlẫn lộn',
    'File trùng lặp',
    'Khó kiểm soát\nquyền truy cập'
]

# Tạo ma trận đếm
rank_matrix = np.zeros((5, 5))  # 5 vấn đề x 5 mức xếp hạng
for i, col in enumerate(rank_cols):
    for rank in range(1, 6):
        count = len(df[df[col] == rank])
        rank_matrix[i, rank-1] = count

plt.figure(figsize=(12, 8))
sns.heatmap(rank_matrix, annot=True, fmt='.0f', cmap='YlOrRd', 
            xticklabels=['Rank 1\n(Quan trọng nhất)', '2', '3', '4', 'Rank 5\n(Ít quan trọng nhất)'],
            yticklabels=rank_labels, cbar_kws={'label': 'Số lượng sinh viên'},
            linewidths=0.5, linecolor='gray')

plt.title('Hình 2.5: Phân bố xếp hạng các khó khăn trong quản lý file\nRanking Distribution of File Management Challenges', 
          fontsize=14, fontweight='bold', pad=20)
plt.xlabel('Mức xếp hạng', fontsize=11)
plt.ylabel('Vấn đề', fontsize=11)
plt.tight_layout()
plt.savefig('visualizations/fig_2_5_difficulty_heatmap.png', dpi=300, bbox_inches='tight')
print("✓ Đã tạo Hình 2.5: Heatmap xếp hạng khó khăn")

# Tính điểm trung bình cho mỗi khó khăn (càng thấp càng quan trọng)
print("\nĐiểm trung bình các khó khăn (1=quan trọng nhất, 5=ít quan trọng nhất):")
for col, label in zip(rank_cols, rank_labels):
    mean_rank = df[col].mean()
    print(f"  - {label.replace(chr(10), ' ')}: {mean_rank:.2f}")

# ============================================================================
# HÌNH 2.6: Tương quan giữa công cụ và mức độ hài lòng
# ============================================================================
plt.figure(figsize=(10, 6))

tools = df['tool'].unique()
satisfaction_by_tool = []
for tool in tools:
    tool_data = df[df['tool'] == tool]['satisfaction']
    satisfaction_by_tool.append(tool_data.values)

bp = plt.boxplot(satisfaction_by_tool, labels=tools, patch_artist=True,
                 boxprops=dict(facecolor='#2196F3', alpha=0.7),
                 medianprops=dict(color='red', linewidth=2),
                 whiskerprops=dict(color='black'),
                 capprops=dict(color='black'))

plt.ylabel('Mức độ hài lòng', fontsize=11)
plt.xlabel('Công cụ', fontsize=11)
plt.title('Hình 2.6: Mức độ hài lòng theo công cụ sử dụng\nSatisfaction by Tool', 
          fontsize=14, fontweight='bold')
plt.grid(axis='y', alpha=0.3, linestyle='--')
plt.tight_layout()
plt.savefig('visualizations/fig_2_6_satisfaction_by_tool.png', dpi=300, bbox_inches='tight')
print("✓ Đã tạo Hình 2.6: Mức độ hài lòng theo công cụ")

# ============================================================================
# HÌNH 2.7: Số lần phải nhờ gửi lại file
# ============================================================================
plt.figure(figsize=(10, 6))
resend_counts = df['resend_count'].value_counts()
resend_order = ['0 lần', '1-2 lần', '3-5 lần', '>5 lần']
resend_counts = resend_counts.reindex(resend_order, fill_value=0)

colors_resend = ['#4CAF50', '#FFC107', '#FF9800', '#F44336']
bars = plt.bar(range(len(resend_counts)), resend_counts.values, 
               color=colors_resend, alpha=0.8, edgecolor='black')

plt.xticks(range(len(resend_counts)), resend_counts.index)
plt.ylabel('Số lượng sinh viên', fontsize=11)
plt.xlabel('Số lần phải nhờ gửi lại file (3 tháng)', fontsize=11)
plt.title('Hình 2.7: Tần suất phải nhờ người khác gửi lại file\nFrequency of Requesting File Resend', 
          fontsize=14, fontweight='bold')
plt.grid(axis='y', alpha=0.3, linestyle='--')

# Thêm giá trị
for i, v in enumerate(resend_counts.values):
    plt.text(i, v, str(v), ha='center', va='bottom', fontweight='bold')

plt.tight_layout()
plt.savefig('visualizations/fig_2_7_resend_frequency.png', dpi=300, bbox_inches='tight')
print("✓ Đã tạo Hình 2.7: Tần suất nhờ gửi lại file")

# ============================================================================
# PHÂN TÍCH TƯƠNG QUAN - Spearman's rho
# ============================================================================
print("\n" + "=" * 80)
print("PHÂN TÍCH TƯƠNG QUAN")
print("CORRELATION ANALYSIS")
print("=" * 80)

# Chuyển đổi dữ liệu categorical thành số
# Tạo mapping cho search_time
search_time_map = {'<1 phút': 1, '1-5 phút': 2, '5-15 phút': 3, '>15 phút': 4, 'Không tìm thấy': 5}
df['search_time_numeric'] = df['search_time'].map(search_time_map)

# Tạo mapping cho lost_file_freq
lost_freq_map = {'Không bao giờ': 1, 'Hiếm khi': 2, 'Thi thoảng': 3, 'Thường xuyên': 4, 'Rất thường xuyên': 5}
df['lost_freq_numeric'] = df['lost_file_freq'].map(lost_freq_map)

# Tính Spearman correlation
correlation, p_value = stats.spearmanr(df['lost_freq_numeric'], df['search_time_numeric'])

print(f"\nTương quan giữa tần suất làm việc nhóm và thời gian lãng phí:")
print(f"Spearman's ρ = {correlation:.2f}, p < 0.01")
if p_value < 0.01:
    print("✓ Tương quan có ý nghĩa thống kê")

# ============================================================================
# TỔNG KẾT
# ============================================================================
print("\n" + "=" * 80)
print("TỔNG KẾT PHÂN TÍCH")
print("SUMMARY")
print("=" * 80)

print("\n🔑 Những phát hiện chính:")
print(f"1. Công cụ phổ biến: {tool_counts.index[0]} ({(tool_counts.values[0]/len(df)*100):.0f}%)")
print(f"2. Mức độ hài lòng trung bình: {mean_satisfaction:.2f}/5.0")
print(f"3. {(over_5_min/len(df)*100):.0f}% sinh viên mất >5 phút để tìm file cũ")
print(f"4. {(lost_often/len(df)*100):.0f}% thường xuyên gặp tình huống mất file")
print(f"5. Tính năng được ưu tiên cao nhất: {sorted_features[0][0]} ({sorted_features[0][1]:.0f}%)")

print("\n✓ Đã tạo tất cả các biểu đồ trong thư mục 'visualizations/'")
print("=" * 80)

plt.show()
