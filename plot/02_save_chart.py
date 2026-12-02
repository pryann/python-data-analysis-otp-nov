import matplotlib.pyplot as plt
from snippets import ages_x, js_dev_y, py_dev_y, dev_y

plt.plot(ages_x, js_dev_y, color="#FFFF00", marker="o", label="JS devs")
plt.plot(ages_x, py_dev_y, color="#0000FF", marker="o", label="Python devs")
plt.plot(ages_x, dev_y, color="#FF0000", marker=".", label="All devs", linestyle="--", linewidth="3")
plt.xlabel("Ages")
plt.ylabel("Salary")
plt.title("Median salary (USD) by age")
plt.grid()
plt.tight_layout()
plt.legend()
plt.savefig("salary_by_age.svg")
plt.show()
