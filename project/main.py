from os import path

import pandas as pd

from mail import send_mail
from config import SMTP_CONFIG
from plot import plot_revenue_by_category
from stats import filter_valid_orders, revenue_by_category


if __name__ == "__main__":
    xlsx_path = path.join("files", "webshop.xlsx")
    chart_path = "revenue_by_category.svg"

    orders = pd.read_excel(xlsx_path, sheet_name="orders")
    products = pd.read_excel(xlsx_path, sheet_name="products")

    valid_orders = filter_valid_orders(orders)
    by_category = revenue_by_category(valid_orders, products)

    plot_revenue_by_category(by_category, chart_path)

    message = f"Revenue  by category: \n\n{by_category.to_string()}\n\nThe chart is attached."
    send_mail(SMTP_CONFIG, "mail@mail.com", "Revenue report", message, chart_path)
    print("Mail sent")
