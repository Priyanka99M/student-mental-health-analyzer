import pandas as pd
import matplotlib.pyplot as plt
from db import get_connection

# Step 1: Connect to the database
conn = get_connection()

# =============================
# Fetch Student Reports
# =============================
query_reports = "SELECT * FROM student_reports;"
df_reports = pd.read_sql(query_reports, conn)

print("Student Reports Data:")
print(df_reports)

# =============================
# Fetch Support Sessions
# =============================
query_sessions = """
SELECT s.session_id, sr.student_name, s.session_date, s.counselor_name, 
       s.session_type, s.notes, s.follow_up_needed
FROM support_sessions s
JOIN student_reports sr ON s.student_id = sr.id;
"""
df_sessions = pd.read_sql(query_sessions, conn)

print("\nSupport Sessions Data:")
print(df_sessions)

# =============================
# Identify High-Risk Students
# =============================
high_risk = df_reports[
    (df_reports['stress_level'] > 7) |
    (df_reports['anxiety_level'] > 7) |
    (df_reports['sleep_hours'] < 5)
]
print("\nHigh-Risk Students:")
print(high_risk[['student_name', 'stress_level', 'anxiety_level', 'sleep_hours', 'activity_minutes']])

# =============================
# Correlation Analysis
# =============================
numeric_cols = ['stress_level', 'anxiety_level', 'sleep_hours', 'mood', 'activity_minutes']
print("\nCorrelation Matrix:")
print(df_reports[numeric_cols].corr())

# =============================
# Visualization 1: Stress Levels by Student
# =============================
plt.bar(df_reports['student_name'], df_reports['stress_level'], color='salmon')
plt.title('Stress Levels by Student')
plt.xlabel('Student')
plt.ylabel('Stress Level (1-10)')
plt.show()

# =============================
# Visualization 2: Activity Minutes vs Stress Level
# =============================
plt.scatter(df_reports['activity_minutes'], df_reports['stress_level'], color='green')
plt.title('Activity vs Stress Level')
plt.xlabel('Activity Minutes')
plt.ylabel('Stress Level')
plt.show()

# =============================
# Visualization 3: Support Sessions per Student
# =============================
session_count = df_sessions['student_name'].value_counts()
plt.bar(session_count.index, session_count.values, color='blue')
plt.title('Number of Support Sessions per Student')
plt.xlabel('Student')
plt.ylabel('Session Count')
plt.show()
