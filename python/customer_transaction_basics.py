'''customer_name=input("Customer :")
product_name=input("Product:")
quantity=input("quantity:")
unit_price=input("unit_price:")
quantity_converted = int(quantity)
converted_unit_price = float(unit_price)
total_revenue=quantity_converted*converted_unit_price
print(total_revenue)
is_returning_customer = True
print("Returning Customer:", is_returning_customer)

revenue = 85000
print(revenue > 50000)
print(revenue < 100000)
print(revenue == 85000)
print(revenue != 50000)
print(revenue >= 85000)
print(revenue <= 85000)
is_active = True
result = revenue > 50000 and is_active
print(result)
is_returning_customer = True
result = (
    revenue > 50000
    and is_active
    and is_returning_customer)
order_quantity=15
if order_quantity >= 10:
    print("Bulk Order")
else:
    print("Regular Order")'''


customer_name = "rahul"
if customer_name:
    print("Customer name exists")
else:
    print("Customer name is missing")
#exercise1
revenue = 75000
if revenue!=50000:
    print("revenue is greater than 50k")
else:
    print("smaller")

revenue = 75000
is_active = True
is_returning_customer = True
if revenue>=100000 or not is_returning_customer:
    print("active")
else:
    print("not")

revenue=45000
if revenue<25000:
    print("low")
elif revenue<=99999:
    print("meduim")

purchase_count = 5
is_active = True
if purchase_count>=3 and is_active:
    print("retained")
else:
    print("at risk")
    