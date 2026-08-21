import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset
df = pd.read_csv("Q12_music_streaming (1).csv")

# Handle Missing Values
df['avg_listening_minutes'] = df['avg_listening_minutes'].fillna(
    df['avg_listening_minutes'].mean()
)

df['subscription_tier'] = df['subscription_tier'].fillna(
    df['subscription_tier'].mode()[0]
)

# Remove Duplicate User IDs
df = df.drop_duplicates(subset='user_id')

# -------------------------
# BAR CHART
# -------------------------
avg_listening = df.groupby('subscription_tier')['avg_listening_minutes'].mean()

plt.figure(figsize=(6,4))
avg_listening.plot(kind='bar')

plt.title('Average Listening Minutes by Subscription Tier')
plt.xlabel('Subscription Tier')
plt.ylabel('Average Listening Minutes')

plt.show()

# -------------------------
# BOX PLOT
# -------------------------
plt.figure(figsize=(6,4))

sns.boxplot(
    x='subscription_tier',
    y='avg_listening_minutes',
    data=df
)

plt.title('Listening Minutes Distribution by Subscription Tier')
plt.xlabel('Subscription Tier')
plt.ylabel('Listening Minutes')

plt.show()