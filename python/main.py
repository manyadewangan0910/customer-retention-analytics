'''print("Welcome to Customer Retention & Revenue Analytics")
print("Hello")
customer_name = "Rahul"
product_name = "Laptop"
quantity = 2
price = 55000
total = quantity * price
print("Customer:", customer_name)
print("Product:", product_name)
print("Quantity:", quantity)
print("Total Revenue:", total)
middle_name=None
print(type(middle_name ))
quantity=10
print(type(quantity))
customer_name = "Rahul"
quantity = 5
price = 999.99
is_active = True
print(type(customer_name))
print(type(quantity))
print(type(price))
print(type(is_active))
quantity = 10
print(isinstance(quantity, int))
print(type(quantity))
customer_name = input("Enter customer name: ")
print(customer_name)



#customer_name = input("Enter customer name: ")
#product_name = input("Enter product  name: ")
#quantity = int(input("Enter quantity: "))
#unit_price = float(input("Enter unit price: "))
total_revenue = quantity * unit_price
print(f"Customer: {customer_name}")
print(f"Product: {product_name}")
print(f"Quantity: {quantity}")
print(f"Unit Price: {unit_price}")
print(f"Total Revenue: {total_revenue}")

#exercise1
customer_name="Amit"
customer_age=29
order_quantity=4
unit_price=1499.50
is_returning_customer=True
print(customer_name )
print(type(customer_name))
#exercise 2

#quantity=5
#unit_price=1200
total_revenue=quantity*unit_price
print(total_revenue)


#exercise 3
quantity = "10"
unit_price = "1200"

quantity_converted = int(quantity)
converted_unit_price = int(unit_price)

print(quantity_converted)
print(converted_unit_price)

total_revenue = quantity_converted * converted_unit_price

print(total_revenue)
#exercise-4

values = [
    100,
    100.50,
    "100",
    True,
    None
]
print(type(100))
print(type(None))

customer_name=input("Customer :")
product_name=input("Product:")
quantity=input("quantity:")
unit_price=input("unit_price:")
quantity_converted = int(quantity)
converted_unit_price = int(unit_price)
total_revenue=converted_unit_price*quantity_converted

print(total_revenue)'''


customers=["John","shinu","ravi","kishan"]
for number, customer in enumerate(customers):
    print(f"{number}.{customer}")


