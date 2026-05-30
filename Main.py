import matplotlib
matplotlib.use("Agg")
import yfinance as yf
import matplotlib.pyplot as plt

print("Downloading Bund data...")
data = yf.download("^TNX", start="2024-01-01", auto_adjust=True)

close = data["Close"].squeeze()

plt.figure(figsize=(12, 5))
plt.plot(close.index, close.values, color="#003087", linewidth=1.5)
plt.title("10YR German Bund Yield", fontsize=14, fontweight="bold")
plt.ylabel("Yield (%)")
plt.xlabel("Date")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("bund_yield.png", dpi=150)
print("Done.")