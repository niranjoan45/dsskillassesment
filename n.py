import pandas as pd
from scipy.stats import f_oneway

# Load Dataset
df = pd.read_csv("Q12_music_streaming (1).csv")

# -----------------------------
# Data Preparation
# -----------------------------

# Fill missing listening minutes with mean
df['avg_listening_minutes'].fillna(
    df['avg_listening_minutes'].mean(),
    inplace=True
)

# Fill missing subscription tier with mode
df['subscription_tier'].fillna(
    df['subscription_tier'].mode()[0],
    inplace=True
)

# Remove duplicate user IDs
df.drop_duplicates(subset='user_id', inplace=True)

# -----------------------------
# Descriptive Statistics
# -----------------------------

print("\nDescriptive Statistics:")
stats = df.groupby('subscription_tier')['avg_listening_minutes'].describe()
print(stats)

# Average listening minutes for each tier
print("\nAverage Listening Minutes:")
print(df.groupby('subscription_tier')['avg_listening_minutes'].mean())

# -----------------------------
# One-Way ANOVA
# -----------------------------

free = df[df['subscription_tier'] == 'Free']['avg_listening_minutes']
standard = df[df['subscription_tier'] == 'Standard']['avg_listening_minutes']
premium = df[df['subscription_tier'] == 'Premium']['avg_listening_minutes']

f_stat, p_value = f_oneway(free, standard, premium)

print("\nANOVA Results")
print("F-Statistic =", f_stat)
print("P-Value =", p_value)

# -----------------------------
# Interpretation
# -----------------------------

alpha = 0.05

print("\nConclusion:")
if p_value < alpha:
    print("Reject the Null Hypothesis.")
    print("There is a significant difference in listening behavior among Free, Standard, and Premium subscribers.")
else:
    print("Fail to Reject the Null Hypothesis.")
    print("There is no significant difference in listening behavior among the subscription tiers.")