import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os

OUTPUT_DIR = "outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)

st.title("📊 Universal CSV Analyzer")

# -------------------------
# FILE UPLOAD
# -------------------------
uploaded_file = st.file_uploader("Upload CSV file", type=["csv"])

# -------------------------
# USER PROMPT
# -------------------------
prompt = st.text_area(
    "Tell the system what to analyze",
    placeholder="Example: show total sales by city, plot top products, make a pie chart",
)

# -------------------------
# RUN ANALYSIS BUTTON (colored)
# -------------------------
run_analysis = st.button("💡 Run Analysis", key="run_analysis")

if uploaded_file and run_analysis:
    df = pd.read_csv(uploaded_file)
    st.subheader("Preview")
    st.write(df.head())

    # Add total column if numeric
    numeric_cols = df.select_dtypes(include="number").columns
    text_cols = df.select_dtypes(include="object").columns

    if numeric_cols.any():
        df["total"] = (
            df[numeric_cols[0]] * df[numeric_cols[-1]]
            if len(numeric_cols) > 1
            else df[numeric_cols[0]]
        )

    st.subheader("Summary Stats")
    st.write(df.describe())

    # -------------------------
    # DETERMINE CHART TYPE BASED ON PROMPT
    # -------------------------
    chart_type = "bar"  # default
    if "pie" in prompt.lower():
        chart_type = "pie"
    elif "line" in prompt.lower():
        chart_type = "line"
    elif "scatter" in prompt.lower():
        chart_type = "scatter"

    # -------------------------
    # AUTO VISUALIZATION LOGIC
    # -------------------------
    if len(text_cols) > 0 and len(numeric_cols) > 0:
        group_col = text_cols[0]
        value_col = numeric_cols[0]
        grouped = df.groupby(group_col)[value_col].sum()

        fig = plt.figure(figsize=(8, 5))

        if chart_type == "bar":
            grouped.plot(kind="bar", color="teal")
            plt.title(f"{value_col} by {group_col}")
            plt.xticks(rotation=45)
        elif chart_type == "line":
            grouped.plot(kind="line", marker="o", color="orange")
            plt.title(f"{value_col} by {group_col}")
        elif chart_type == "pie":
            grouped.plot(kind="pie", autopct="%1.0f%%")
            plt.title(f"{value_col} by {group_col}")
            plt.ylabel("")
        elif chart_type == "scatter":
            df.plot.scatter(x=text_cols[0], y=numeric_cols[0], color="purple")
            plt.title(f"{value_col} vs {group_col}")

        plt.tight_layout()
        st.pyplot(fig)
        fig.savefig(f"{OUTPUT_DIR}/auto_chart.png")

    # -------------------------
    # SAVE CLEAN DATA
    # -------------------------
    df.to_csv(f"{OUTPUT_DIR}/processed.csv", index=False)
    st.success("✅ Analysis complete. Files saved in outputs/")
