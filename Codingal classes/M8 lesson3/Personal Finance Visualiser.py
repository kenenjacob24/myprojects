import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
income = [3200, 3300, 3250, 3400, 3350, 3500]
expenses = [2800, 3400, 2700, 3000, 3600, 3100]
savings = [i - e for i, e in zip(income, expenses)]

fig, axs = plt.subplots(2, 2, figsize=(10, 8))

# 1. Line chart
axs[0, 0].plot(months, income, label="Income")
axs[0, 0].plot(months, expenses, label="Expenses")
axs[0, 0].set_title("Income vs Expenses")
axs[0, 0].legend()
axs[0, 0].grid(True)

# 2. Bar chart (green if positive, red if negative)
colors = ["green" if s >= 0 else "red" for s in savings]
axs[0, 1].bar(months, savings, color=colors)
axs[0, 1].set_title("Monthly Savings")

# 3. Grouped bar chart
cats = ["Rent", "Food", "Fun"]
x = [0, 1, 2]
axs[1, 0].bar([i - 0.2 for i in x], [1200, 600, 300], 0.4, label="Last month")
axs[1, 0].bar([i + 0.2 for i in x], [1200, 650, 450], 0.4, label="This month")
axs[1, 0].set_xticks(x)
axs[1, 0].set_xticklabels(cats)
axs[1, 0].set_title("Expense Categories")
axs[1, 0].legend()

# 4. Area chart
total = 0
cumulative = []
for s in savings:
    total += s
    cumulative.append(total)
axs[1, 1].fill_between(months, cumulative)
axs[1, 1].set_title("Cumulative Savings")

plt.tight_layout()
plt.savefig("finance.png")