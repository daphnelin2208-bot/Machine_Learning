#
# Daphne, 2026/2/25
# Daphne_Hello.py
# Print Hello
#

name ="THU"
price = 250   
units_sold = 1200
total_sales = price * units_sold
discount = total_sales * 0.05
net_sales = price * units_sold

print(f"Total_Sales : ${total_sales:,}")
print(f"Discount    : ${discount:,.2f}")
print(f"Net Sales   : ${net_sales:,.2f}")