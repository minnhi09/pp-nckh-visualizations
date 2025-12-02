"""
Phân tích nâng cao - Advanced Survey Data Analysis
Bao gồm các biểu đồ tương quan, phân tích nhóm, và insight sâu hơn
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from scipy import stats
from matplotlib.gridspec import GridSpec
import warnings
warnings.filterwarnings('ignore')

# Cấu hình
plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['axes.unicode_minus'] = False
plt.rcParams['figure.autolayout'] = True

# Đọc dữ liệu
df = pd.read_csv('data.csv')

# Đổi tên cột
df.columns = [
    'timestamp', 'tool', 'satisfaction', 'search_time', 'lost_file_freq',
    'organization_method', 'resend_count', 'biggest_problem',
    'rank_chat_drift', 'rank_unknown_uploader', 'rank_version_confusion',
    'rank_duplicates', 'rank_access_control',
    'agree_time_wasted', 'agree_naming_difficulty', 'agree_ai_search', 'agree_notification'
]

# Tạo thư mục
import os
os.makedirs('advanced_viz', exist_ok=True)

print("=" * 80)
print("PHÂN TÍCH NÂNG CAO - ADVANCED ANALYSIS")
print("=" * 80)

# ============================================================================
# 1. PHÂN TÍCH THEO NHÓM CÔNG CỤ (Tool-based Segmentation)
# ============================================================================
print("\n1️⃣  PHÂN TÍCH THEO CÔNG CỤ...")

fig = plt.figure(figsize=(16, 10))
gs = GridSpec(2, 2, figure=fig, hspace=0.3, wspace=0.3)

# 1a. Satisfaction by Tool (detailed)
ax1 = fig.add_subplot(gs[0, 0])
tool_satisfaction = df.groupby('tool')['satisfaction'].agg(['mean', 'std', 'count'])
tools = tool_satisfaction.index
x_pos = np.arange(len(tools))

bars = ax1.bar(x_pos, tool_satisfaction['mean'], 
               yerr=tool_satisfaction['std'],
               capsize=5, alpha=0.7, 
               color=['#673AB7', '#9C27B0', '#E91E63', '#3F51B5'])

ax1.set_xticks(x_pos)
ax1.set_xticklabels(tools, rotation=0)
ax1.set_ylabel('Mức độ hài lòng trung bình')
ax1.set_title('Mức độ hài lòng theo công cụ\n(với độ lệch chuẩn)', fontweight='bold')
ax1.axhline(y=3, color='red', linestyle='--', alpha=0.5, label='Trung lập (3.0)')
ax1.set_ylim(0, 5.5)
ax1.legend()
ax1.grid(axis='y', alpha=0.3)

# Thêm giá trị
for i, (bar, mean, count) in enumerate(zip(bars, tool_satisfaction['mean'], tool_satisfaction['count'])):
    ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.15,
             f'{mean:.2f}\n(n={count})', ha='center', fontsize=9, fontweight='bold')

# 1b. Search time distribution by tool
ax2 = fig.add_subplot(gs[0, 1])
search_time_order = ['<1 phút', '1-5 phút', '5-15 phút', '>15 phút'] 
pivot_search = pd.crosstab(df['tool'], df['search_time'], normalize='index') * 100
pivot_search = pivot_search.reindex(columns=search_time_order, fill_value=0)

pivot_search.plot(kind='bar', stacked=True, ax=ax2, 
                  color=['#4CAF50', '#FFC107', '#FF9800', '#F44336'],
                  legend=True, alpha=0.8)
ax2.set_ylabel('Phần trăm (%)')
ax2.set_xlabel('Công cụ')
ax2.set_title('Phân bố thời gian tìm file theo công cụ', fontweight='bold')
ax2.set_xticklabels(ax2.get_xticklabels(), rotation=45, ha='right')
ax2.legend(title='Thời gian', bbox_to_anchor=(1.05, 1), loc='upper left', fontsize=8)

# 1c. Lost file frequency by tool
ax3 = fig.add_subplot(gs[1, 0])
lost_freq_order = ['Không bao giờ', 'Hiếm khi', 'Thi thoảng', 'Thường xuyên', 'Rất thường xuyên']
pivot_lost = pd.crosstab(df['tool'], df['lost_file_freq'], normalize='index') * 100
pivot_lost = pivot_lost.reindex(columns=lost_freq_order, fill_value=0)

pivot_lost.plot(kind='bar', stacked=True, ax=ax3,
                color=['#2E7D32', '#66BB6A', '#FDD835', '#F57C00', '#D32F2F'],
                legend=True, alpha=0.8)
ax3.set_ylabel('Phần trăm (%)')
ax3.set_xlabel('Công cụ')
ax3.set_title('Tần suất mất file theo công cụ', fontweight='bold')
ax3.set_xticklabels(ax3.get_xticklabels(), rotation=45, ha='right')
ax3.legend(title='Tần suất', bbox_to_anchor=(1.05, 1), loc='upper left', fontsize=8)

# 1d. Organization method by tool
ax4 = fig.add_subplot(gs[1, 1])
pivot_org = pd.crosstab(df['tool'], df['organization_method'], normalize='index') * 100

pivot_org.plot(kind='bar', ax=ax4, alpha=0.8, 
               color=['#E91E63', '#9C27B0', '#673AB7', '#3F51B5'])
ax4.set_ylabel('Phần trăm (%)')
ax4.set_xlabel('Công cụ')
ax4.set_title('Phương pháp tổ chức file theo công cụ', fontweight='bold')
ax4.set_xticklabels(ax4.get_xticklabels(), rotation=45, ha='right')
ax4.legend(title='Phương pháp', bbox_to_anchor=(1.05, 1), loc='upper left', fontsize=8)

plt.suptitle('Phân tích chi tiết theo Công cụ sử dụng', fontsize=16, fontweight='bold', y=0.995)
plt.savefig('advanced_viz/tool_segmentation_analysis.png', dpi=300, bbox_inches='tight')
print("✓ Đã tạo: tool_segmentation_analysis.png")

# ============================================================================
# 2. MA TRẬN TƯƠNG QUAN (Correlation Matrix)
# ============================================================================
print("\n2️⃣  PHÂN TÍCH TƯƠNG QUAN...")

# Chuẩn bị dữ liệu số
numeric_df = df.copy()

# Mapping categorical to numeric
satisfaction_map = {1: 1, 2: 2, 3: 3, 4: 4, 5: 5}
search_time_map = {'<1 phút': 1, '1-5 phút': 2, '5-15 phút': 3, '>15 phút': 4, 'Không tìm thấy': 5}
lost_freq_map = {'Không bao giờ': 1, 'Hiếm khi': 2, 'Thi thoảng': 3, 'Thường xuyên': 4, 'Rất thường xuyên': 5}
resend_map = {'0 lần': 0, '1-2 lần': 1.5, '3-5 lần': 4, '>5 lần': 6}

numeric_df['satisfaction_num'] = df['satisfaction']
numeric_df['search_time_num'] = df['search_time'].map(search_time_map)
numeric_df['lost_freq_num'] = df['lost_file_freq'].map(lost_freq_map)
numeric_df['resend_num'] = df['resend_count'].map(resend_map)

# Select numerical columns
corr_cols = ['satisfaction_num', 'search_time_num', 'lost_freq_num', 'resend_num',
             'rank_chat_drift', 'rank_unknown_uploader', 'rank_version_confusion',
             'rank_duplicates', 'rank_access_control',
             'agree_time_wasted', 'agree_naming_difficulty', 'agree_ai_search', 'agree_notification']

corr_matrix = numeric_df[corr_cols].corr()

# Plot correlation heatmap
plt.figure(figsize=(14, 12))
mask = np.triu(np.ones_like(corr_matrix, dtype=bool))
sns.heatmap(corr_matrix, mask=mask, annot=True, fmt='.2f', 
            cmap='RdYlGn_r', center=0, vmin=-1, vmax=1,
            square=True, linewidths=1, cbar_kws={"shrink": 0.8})

plt.title('Ma trận tương quan (Correlation Matrix)\nSpearman Correlation between Variables', 
          fontsize=14, fontweight='bold', pad=20)

# Tạo nhãn dễ đọc hơn
labels = ['Hài lòng', 'Thời gian\ntìm file', 'Tần suất\nmất file', 'Số lần\nnhờ gửi lại',
          'Rank: File\ntrôi chat', 'Rank: Không\nbiết uploader', 'Rank: Version\nlẫn lộn',
          'Rank: File\ntrùng lặp', 'Rank: Kiểm\nsoát quyền',
          'Mất thời\ngian tìm', 'Khó đặt\ntên file', 'Muốn AI\nsearch', 'Muốn\nthông báo']

plt.xticks(np.arange(len(labels)) + 0.5, labels, rotation=45, ha='right', fontsize=9)
plt.yticks(np.arange(len(labels)) + 0.5, labels, rotation=0, fontsize=9)
plt.tight_layout()
plt.savefig('advanced_viz/correlation_matrix.png', dpi=300, bbox_inches='tight')
print("✓ Đã tạo: correlation_matrix.png")

# Print top correlations
print("\nTương quan mạnh nhất (|r| > 0.3):")
corr_pairs = []
for i in range(len(corr_matrix.columns)):
    for j in range(i+1, len(corr_matrix.columns)):
        corr_val = corr_matrix.iloc[i, j]
        if abs(corr_val) > 0.3:
            corr_pairs.append((corr_matrix.columns[i], corr_matrix.columns[j], corr_val))

corr_pairs.sort(key=lambda x: abs(x[2]), reverse=True)
for col1, col2, val in corr_pairs[:5]:
    print(f"  {col1} <-> {col2}: r={val:.3f}")

# ============================================================================
# 3. PHÂN TÍCH NHÓM NGƯỜI DÙNG (User Segmentation)
# ============================================================================
print("\n3️⃣  PHÂN TÍCH NHÓM NGƯỜI DÙNG...")

# Phân loại người dùng theo mức độ vấn đề
df['problem_score'] = (
    (5 - df['satisfaction']) +  # Không hài lòng
    numeric_df['search_time_num'] +  # Mất thời gian tìm
    numeric_df['lost_freq_num'] +  # Mất file thường xuyên
    numeric_df['resend_num'] / 2  # Phải nhờ gửi lại
) / 4

# Phân nhóm: Low, Medium, High problem
df['user_segment'] = pd.cut(df['problem_score'], 
                             bins=[0, 2.5, 3.5, 6], 
                             labels=['Ít vấn đề', 'Trung bình', 'Nhiều vấn đề'])

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))

# 3a. Distribution of user segments
segment_counts = df['user_segment'].value_counts()
colors_seg = ['#4CAF50', '#FFC107', '#F44336']
wedges, texts, autotexts = ax1.pie(segment_counts.values, labels=segment_counts.index, 
                                     autopct='%1.1f%%', colors=colors_seg, startangle=90,
                                     textprops={'fontsize': 12, 'fontweight': 'bold'})

ax1.set_title('Phân nhóm người dùng theo mức độ vấn đề\nUser Segmentation by Problem Severity', 
              fontsize=13, fontweight='bold')

# 3b. Feature demands by segment
feature_cols = ['agree_ai_search', 'agree_notification', 'agree_time_wasted', 'agree_naming_difficulty']
feature_names = ['AI Search', 'Thông báo', 'Giải quyết\nmất TG', 'Hỗ trợ\nđặt tên']

segment_features = []
for segment in ['Ít vấn đề', 'Trung bình', 'Nhiều vấn đề']:
    segment_data = df[df['user_segment'] == segment]
    feature_scores = []
    for col in feature_cols:
        # % người cho điểm 1-2 (rất muốn/muốn)
        score = (segment_data[col] <= 2).sum() / len(segment_data) * 100
        feature_scores.append(score)
    segment_features.append(feature_scores)

x = np.arange(len(feature_names))
width = 0.25

bars1 = ax2.bar(x - width, segment_features[0], width, label='Ít vấn đề', color='#4CAF50', alpha=0.8)
bars2 = ax2.bar(x, segment_features[1], width, label='Trung bình', color='#FFC107', alpha=0.8)
bars3 = ax2.bar(x + width, segment_features[2], width, label='Nhiều vấn đề', color='#F44336', alpha=0.8)

ax2.set_ylabel('% Sinh viên rất muốn/muốn (%)')
ax2.set_xlabel('Tính năng')
ax2.set_title('Nhu cầu tính năng theo nhóm người dùng', fontsize=13, fontweight='bold')
ax2.set_xticks(x)
ax2.set_xticklabels(feature_names)
ax2.legend()
ax2.grid(axis='y', alpha=0.3)
ax2.set_ylim(0, 110)

plt.tight_layout()
plt.savefig('advanced_viz/user_segmentation.png', dpi=300, bbox_inches='tight')
print("✓ Đã tạo: user_segmentation.png")

print(f"\nPhân bố nhóm:")
for segment, count in segment_counts.items():
    print(f"  {segment}: {count} người ({count/len(df)*100:.1f}%)")

# ============================================================================
# 4. TIME SERIES ANALYSIS (if có timestamp)
# ============================================================================
print("\n4️⃣  PHÂN TÍCH THEO THỜI GIAN...")

df['hour'] = pd.to_datetime(df['timestamp'], format='%d/%m/%Y %H:%M:%S').dt.hour

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 10))

# 4a. Responses over time
hourly_counts = df.groupby('hour').size()
ax1.plot(hourly_counts.index, hourly_counts.values, marker='o', linewidth=2, markersize=8,
         color='#673AB7')
ax1.fill_between(hourly_counts.index, hourly_counts.values, alpha=0.3, color='#673AB7')
ax1.set_xlabel('Giờ trong ngày')
ax1.set_ylabel('Số lượng phản hồi')
ax1.set_title('Phân bố số phản hồi theo giờ\nResponse Distribution by Hour', 
              fontsize=13, fontweight='bold')
ax1.grid(True, alpha=0.3)
ax1.set_xticks(range(8, 20))

# 4b. Average satisfaction over time
hourly_satisfaction = df.groupby('hour')['satisfaction'].mean()
ax2.plot(hourly_satisfaction.index, hourly_satisfaction.values, marker='s', linewidth=2, 
         markersize=8, color='#E91E63')
ax2.fill_between(hourly_satisfaction.index, hourly_satisfaction.values, 3, 
                  where=(hourly_satisfaction.values >= 3), alpha=0.3, color='#4CAF50', label='Trên trung bình')
ax2.fill_between(hourly_satisfaction.index, hourly_satisfaction.values, 3,
                  where=(hourly_satisfaction.values < 3), alpha=0.3, color='#F44336', label='Dưới trung bình')
ax2.axhline(y=3, color='gray', linestyle='--', alpha=0.5, label='Trung lập (3.0)')
ax2.set_xlabel('Giờ trong ngày')
ax2.set_ylabel('Mức độ hài lòng trung bình')
ax2.set_title('Mức độ hài lòng theo giờ phản hồi', fontsize=13, fontweight='bold')
ax2.grid(True, alpha=0.3)
ax2.legend()
ax2.set_xticks(range(8, 20))
ax2.set_ylim(1, 5)

plt.tight_layout()
plt.savefig('advanced_viz/ time_series_analysis.png', dpi=300, bbox_inches='tight')
print("✓ Đã tạo: time_series_analysis.png")

# ============================================================================
# 5. CHI-SQUARE TEST (Independence test)
# ============================================================================
print("\n5️⃣  KIỂM ĐỊNH THỐNG KÊ...")

# Test: Tool vs Satisfaction level
contingency_table = pd.crosstab(df['tool'], df['satisfaction'] >= 4)
chi2, p_value, dof, expected = stats.chi2_contingency(contingency_table)

print(f"\nKiểm định Chi-square: Công cụ vs Mức độ hài lòng")
print(f"  χ² = {chi2:.4f}")
print(f"  p-value = {p_value:.4f}")
print(f"  Degrees of freedom = {dof}")
if p_value < 0.05:
    print("  ✓ Có sự khác biệt có ý nghĩa về mức độ hài lòng giữa các công cụ")
else:
    print("  ✗ Không có sự khác biệt có ý nghĩa")

# ============================================================================
# 6. SUMMARY DASHBOARD
# ============================================================================
print("\n6️⃣  TẠO DASHBOARD TỔNG HỢP...")

fig = plt.figure(figsize=(18, 12))
gs = GridSpec(3, 3, figure=fig, hspace=0.4, wspace=0.3)

# Key Metrics
metrics = [
    ('Số phản hồi', len(df), '#673AB7'),
    ('Hài lòng TB', f'{df["satisfaction"].mean():.2f}/5.0', '#E91E63'),
    ('% Không hài lòng', f'{(df["satisfaction"] <= 2).sum()/len(df)*100:.0f}%', '#F44336'),
    ('% Mất >5 phút', f'{(df["search_time"].isin(["5-15 phút", ">15 phút", "Không tìm thấy"])).sum()/len(df)*100:.0f}%', '#FF9800'),
    ('% Muốn AI', f'{(df["agree_ai_search"] <= 2).sum()/len(df)*100:.0f}%', '#4CAF50'),
    ('% Mất file', f'{(df["lost_file_freq"].isin(["Thi thoảng", "Thường xuyên", "Rất thường xuyên"])).sum()/len(df)*100:.0f}%', '#FFC107'),
]

for i, (label, value, color) in enumerate(metrics):
    row = i // 3
    col = i % 3
    ax = fig.add_subplot(gs[row, col])
    ax.text(0.5, 0.6, str(value), ha='center', va='center', 
            fontsize=36, fontweight='bold', color=color)
    ax.text(0.5, 0.3, label, ha='center', va='center',
            fontsize=14, color='gray')
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')
    
    # Add border
    rect = plt.Rectangle((0.05, 0.05), 0.9, 0.9, fill=False, 
                          edgecolor=color, linewidth=3, transform=ax.transAxes)
    ax.add_patch(rect)

# Bottom row: Mini charts
# Tool distribution
ax_tool = fig.add_subplot(gs[2, :])
tool_counts = df['tool'].value_counts()
bars = ax_tool.barh(range(len(tool_counts)), tool_counts.values, 
                     color=['#673AB7', '#9C27B0', '#E91E63', '#3F51B5', '#2196F3'], alpha=0.8)
ax_tool.set_yticks(range(len(tool_counts)))
ax_tool.set_yticklabels(tool_counts.index)
ax_tool.set_xlabel('Số lượng sinh viên')
ax_tool.set_title('Công cụ phổ biến nhất', fontweight='bold')
ax_tool.grid(axis='x', alpha=0.3)

for i, v in enumerate(tool_counts.values):
    ax_tool.text(v, i, f' {v} ({v/len(df)*100:.0f}%)', va='center', fontweight='bold')

plt.suptitle('📊 DASHBOARD TỔNG HỢP - KHẢO SÁT QUẢN LÝ FILE NHÓM', 
             fontsize=18, fontweight='bold', y=0.98)

plt.savefig('advanced_viz/summary_dashboard.png', dpi=300, bbox_inches='tight')
print("✓ Đã tạo: summary_dashboard.png")

# ============================================================================
# FINAL SUMMARY
# ============================================================================
print("\n" + "=" * 80)
print("✅ HOÀN THÀNH PHÂN TÍCH NÂNG CAO")
print("=" * 80)
print("\nĐã tạo 6 biểu đồ phân tích nâng cao:")
print("  1. tool_segmentation_analysis.png - Phân tích theo công cụ")
print("  2. correlation_matrix.png - Ma trận tương quan")
print("  3. user_segmentation.png - Phân nhóm người dùng")
print("  4. time_series_analysis.png - Phân tích theo thời gian")
print("  5. summary_dashboard.png - Dashboard tổng hợp")
print("\nTất cả file được lưu trong thư mục 'advanced_viz/'")
print("=" * 80)

plt.show()
