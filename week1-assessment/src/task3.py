"""Task 3: NumPy, Pandas cleaning, joins and charts."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
REPORTS = ROOT / "reports"


def create_dirty_data():
    df = pd.read_csv(DATA / "employees.csv")
    # Two intentionally missing salary values and one duplicate row for cleaning practice.
    df.loc[df["name"].isin(["Priya", "Karthik"]), "salary"] = np.nan
    df = pd.concat([df, df[df["name"] == "Arun"]], ignore_index=True)
    df.to_csv(DATA / "employees_dirty.csv", index=False)

    departments = pd.DataFrame({
        "department": ["Sales", "HR", "IT", "Finance", "Legal"],
        "head": ["Ravi", "Nila", "Manoj", "Geetha", "Kumar"],
        "budget": [500000, 400000, 900000, 700000, 300000],
    })
    departments.to_csv(DATA / "departments.csv", index=False)


def numpy_work():
    marks = np.array([
        [78, 85, 90],
        [88, 76, 92],
        [67, 73, 80],
        [95, 89, 94],
    ])
    weights = np.array([0.30, 0.30, 0.40])
    print("Marks shape:", marks.shape)
    print("Student averages:", marks.mean(axis=1))
    print("Subject averages:", marks.mean(axis=0))
    grace_marks = marks + 5  # Broadcasting adds five to every element.
    print("With grace marks:\n", grace_marks)
    print("Weighted scores:", np.dot(marks, weights))


def clean_and_analyse():
    original = pd.read_csv(DATA / "employees_dirty.csv")
    print("\nDataFrame info:")
    original.info()
    print("\nDescribe:\n", original.describe(include="all"))
    print("\nloc example:\n", original.loc[0:2, ["name", "salary"]])
    print("\niloc example:\n", original.iloc[0:3, 0:3])
    print("\nFiltering salary > 50000:\n", original[original["salary"] > 50000])

    before = {
        "rows": len(original),
        "missing_values": int(original.isna().sum().sum()),
        "duplicates": int(original.duplicated().sum()),
    }
    cleaned = original.drop_duplicates().copy()
    cleaned["salary"] = pd.to_numeric(cleaned["salary"], errors="coerce")
    cleaned["salary"] = cleaned["salary"].fillna(cleaned["salary"].median())
    cleaned["id"] = cleaned["id"].astype(int)
    cleaned["salary"] = cleaned["salary"].round(2)
    cleaned["name"] = cleaned["name"].str.strip().str.title()
    cleaned["department"] = cleaned["department"].str.strip().str.title()
    cleaned["city"] = cleaned["city"].str.strip().str.title()
    after = {
        "rows": len(cleaned),
        "missing_values": int(cleaned.isna().sum().sum()),
        "duplicates": int(cleaned.duplicated().sum()),
    }
    pd.DataFrame([before, after], index=["before", "after"]).to_csv(
        REPORTS / "cleaning_summary.csv"
    )
    cleaned.to_csv(DATA / "clean_data.csv", index=False)

    summary = cleaned.groupby("department").agg(
        headcount=("id", "count"),
        average_salary=("salary", "mean"),
        maximum_salary=("salary", "max"),
    ).reset_index()
    print("\nDepartment summary:\n", summary)
    departments = pd.read_csv(DATA / "departments.csv")
    inner = pd.merge(cleaned, departments, on="department", how="inner")
    left = pd.merge(cleaned, departments, on="department", how="left")
    outer = pd.merge(cleaned, departments, on="department", how="outer", indicator=True)
    no_employees = outer.loc[outer["_merge"] == "right_only", "department"].dropna().unique()
    print("\nInner join rows:", len(inner), "| Left join rows:", len(left))
    print("Outer join departments with no employees:", list(no_employees))
    summary.to_csv(REPORTS / "department_summary.csv", index=False)
    return cleaned, summary


def make_charts(cleaned, summary):
    REPORTS.mkdir(exist_ok=True)
    # 1. Bar chart: average salary by department.
    fig, ax = plt.subplots()
    bars = ax.bar(summary["department"], summary["average_salary"], label="Average salary")
    ax.set(title="Average Salary by Department", xlabel="Department", ylabel="Salary")
    ax.bar_label(bars, fmt="%.0f")
    ax.legend()
    fig.tight_layout()
    fig.savefig(REPORTS / "bar_average_salary.png")
    plt.close(fig)
    print("Insight: The bar chart compares average salary across departments.")

    # 2. Histogram: salary distribution.
    fig, ax = plt.subplots()
    ax.hist(cleaned["salary"], bins=5, edgecolor="black", label="Employees")
    ax.set(title="Employee Salary Distribution", xlabel="Salary", ylabel="Number of employees")
    ax.legend()
    fig.tight_layout()
    fig.savefig(REPORTS / "histogram_salary.png")
    plt.close(fig)
    print("Insight: The histogram shows how employee salaries are distributed across five ranges.")

    # 3. Scatter plot: employee id versus salary, coloured by department.
    fig, ax = plt.subplots()
    for department, group in cleaned.groupby("department"):
        ax.scatter(group["id"], group["salary"], label=department)
    ax.set(title="Employee ID vs Salary", xlabel="Employee ID", ylabel="Salary")
    ax.legend(title="Department")
    fig.tight_layout()
    fig.savefig(REPORTS / "scatter_id_salary.png")
    plt.close(fig)
    print("Insight: The scatter plot shows salary variation by employee and department.")

    # 4. Monthly sales line chart.
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
    sales = [12, 15, 14, 18, 22, 25]
    fig, ax = plt.subplots()
    ax.plot(months, sales, marker="o", label="Monthly sales")
    ax.set(title="Monthly Sales (Jan-Jun)", xlabel="Month", ylabel="Sales")
    ax.legend()
    fig.tight_layout()
    fig.savefig(REPORTS / "line_monthly_sales.png")
    plt.close(fig)
    print("Insight: Monthly sales generally rise from January to June, with a small dip in March.")


if __name__ == "__main__":
    create_dirty_data()
    numpy_work()
    cleaned_df, department_summary = clean_and_analyse()
    make_charts(cleaned_df, department_summary)
