from matplotlib import pyplot as plt


def plot_revenue_by_category(by_category, file_path):
    revenue = by_category["revenue"].sort_values()
    plt.barh(revenue.index, revenue.values / 1_000_000, color="#6677FE")
    plt.title("Revenue by category")
    plt.xlabel("Revenue (million EUR)")
    plt.ylabel("Category")
    plt.tight_layout()
    plt.savefig(file_path)
