import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/cleaned_data.csv")

# Top 10 States by Orders
plt.figure(figsize=(10,5))

df["ship-state"].value_counts().head(10).plot(kind="bar")

plt.title("Top 10 States by Orders")
plt.xlabel("State")
plt.ylabel("Orders")

plt.tight_layout()

plt.savefig("screenshots/top_states.png")

plt.close()

print("Chart Generated Successfully!")