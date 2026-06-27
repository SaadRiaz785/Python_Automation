import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


df = pd.read_excel('cleaned_file.xlsx')


df = df.drop_duplicates()
df = df.map(lambda x: x.strip() if isinstance(x, str) else x)


total_cost = df['Purchase Cost'].sum()
total_profit = df['Profit'].sum()


top5_products = df.groupby('Product Name')['Profit'].sum().sort_values(ascending=False).head(5).reset_index()
top5_products = top5_products.rename(columns={'Profit': 'Product Profit'})


total_row = pd.DataFrame([{
    'Metric/Product': 'GRAND TOTALS', 
    'Purchase Cost': total_cost,
    'Profit': total_profit
}])


top5_formatted = top5_products.rename(columns={
    'Product Name': 'Metric/Product',
    'Product Profit': 'Profit'
})


executive_summary = pd.concat([total_row, top5_formatted], ignore_index=True)


df.to_csv('final_cleaned_transactions.csv', index=False)
executive_summary.to_csv('executive_financial_summary.csv', index=False)


plt.figure(figsize=(10, 6))
plt.bar(top5_products['Product Name'], top5_products['Product Profit'], color='#1dab22', edgecolor='black')

plt.title('Profit Of Best Selling Products', fontfamily='Arial', fontweight='bold', fontsize=24, color='#1dab22')
plt.xlabel('Product Name', fontfamily='Arial', fontweight='bold', fontsize=16)
plt.ylabel('Profit of Top 5 Products', fontfamily='Arial', fontweight='bold', fontsize=16)
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig('Best_Selling_Products.png', dpi=300, bbox_inches='tight')
plt.show()
