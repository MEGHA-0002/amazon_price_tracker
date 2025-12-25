import pandas as pd
import matplotlib.pyplot as plt

# Load price history
df = pd.read_csv(
    "price_history.csv",
    header=None,
    names=["timestamp", "product", "price"]
)

# Convert timestamp to datetime
df["timestamp"] = pd.to_datetime(df["timestamp"])

# Plot each product separately
for product in df["product"].unique():
    product_data = df[df["product"] == product]
    plt.plot(
        product_data["timestamp"],
        product_data["price"],
        marker="o",
        label=product
    )

plt.xlabel("Date & Time")
plt.ylabel("Price (₹)")
plt.title("Amazon Price History")
plt.legend()
plt.grid(True)
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()
