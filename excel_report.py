import pandas as pd
import matplotlib.pyplot as plt

# Load CSV
df = pd.read_csv("sales_data.csv")

# Create Summary
summary = df.groupby("Category")["Amount"].sum().reset_index()

print("Summary:")
print(summary)

# Create Bar Chart
plt.figure()
plt.bar(summary["Category"], summary["Amount"])
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.title("Sales by Category")
plt.savefig("sales_chart.png")
plt.close()

# Export to Excel
with pd.ExcelWriter("Sales_Report.xlsx", engine="openpyxl") as writer:
    df.to_excel(writer, sheet_name="Raw Data", index=False)
    summary.to_excel(writer, sheet_name="Summary", index=False)

print("Report Generated Successfully!")