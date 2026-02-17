import os
import pandas as pd
import matplotlib.pyplot as plt


# -------------------------
# PATHS
# -------------------------
file_path = "Data/data.csv"
output_dir = "outputs"


# -------------------------
# CREATE OUTPUT FOLDER
# -------------------------
os.makedirs(output_dir, exist_ok=True)


# -------------------------
# LOAD DATA
# -------------------------
def load_data(path):
    if not os.path.exists(path):
        raise FileNotFoundError(f"File {path} does not exist.")
    return pd.read_csv(path)


# -------------------------
# MAIN
# -------------------------
def main():

    df = load_data(file_path)

    # Add total column
    df["total"] = df["price"] * df["quantity"]

    # Save cleaned dataset
    df.to_csv(f"{output_dir}/cleaned_sales.csv", index=False)

    # -------------------------
    # SALES BY CITY
    # -------------------------
    sales_by_city = df.groupby("city")["total"].sum()

    sales_by_city.to_csv(f"{output_dir}/sales_by_city.csv")

    # -------------------------
    # TOP PRODUCTS
    # -------------------------
    top_products = df.groupby("product")["total"].sum().sort_values(ascending=False)

    top_products.to_csv(f"{output_dir}/top_products.csv")

    # -------------------------
    # CHART 1
    # -------------------------
    plt.figure()
    sales_by_city.plot(kind="bar")
    plt.title("Total Sales by City")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(f"{output_dir}/sales_by_city.png")
    plt.show()

    # -------------------------
    # CHART 2
    # -------------------------
    plt.figure()
    top_products.head(5).plot(kind="bar")
    plt.title("Top 5 Products")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(f"{output_dir}/top_products.png")
    plt.show()

    # -------------------------
    # PIE CHART
    # -------------------------
    plt.figure()
    df["payment_method"].value_counts().plot(kind="pie", autopct="%1.0f%%")
    plt.title("Payment Methods")
    plt.ylabel("")
    plt.savefig(f"{output_dir}/payment_methods.png")
    plt.show()

    print("\n✅ All outputs saved inside:", output_dir)


# -------------------------
# RUN
# -------------------------
if __name__ == "__main__":
    main()
