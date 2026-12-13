# Algorithm to calculate sales tax on an item sold (Hint: 𝑆𝑎𝑙𝑒𝑠 𝑇𝑎𝑥 =𝑐𝑜𝑠𝑡 𝑜𝑓 𝑖𝑡𝑒𝑚 × 𝑠𝑎𝑙𝑒𝑠 𝑡𝑎𝑥 𝑟𝑎𝑡𝑒 )
def calculate_sales_tax(cost_of_item, sales_tax_rate):
    return cost_of_item * sales_tax_rate
cost_of_item = float(input("Enter the cost of the item: "))
sales_tax_rate = float(input("Enter the sales tax rate: "))
result = calculate_sales_tax(cost_of_item, sales_tax_rate)
print("The sales tax on the item is", result)