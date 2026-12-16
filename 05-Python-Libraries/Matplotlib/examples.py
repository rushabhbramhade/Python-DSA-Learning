"""Matplotlib basics: line, bar, scatter and subplots."""

import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr", "May"]
scores = [72, 78, 81, 85, 90]

# Line chart
fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(months, scores, marker="o", label="score")
ax.set_title("Monthly Progress")
ax.set_xlabel("Month")
ax.set_ylabel("Score")
ax.set_ylim(0, 100)
ax.legend()
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

# Bar chart
fig, ax = plt.subplots(figsize=(7, 4))
ax.bar(months, scores, color="steelblue")
ax.set_title("Scores by Month")
ax.set_xlabel("Month")
ax.set_ylabel("Score")
plt.tight_layout()
plt.show()

# Two plots side by side
fig, axes = plt.subplots(1, 2, figsize=(10, 4))
axes[0].plot(months, scores, marker="o")
axes[0].set_title("Line")
axes[1].bar(months, scores)
axes[1].set_title("Bar")
plt.tight_layout()
plt.show()

# TODO: load data with Pandas and plot a histogram of one numeric column.
