product = "Mobile-phone"
print(product[0])
print(product[-1])
print(product[4])
print(len(product))
print(product.upper())
customer_id = "CUST1001"
print(type(customer_id))
customer_id = 1001
print(type(customer_id))
customer_name = "  rAHUL shARMA  "
city = "mUmBaI"
print(city.upper())
print(city.lower())
print(customer_name.strip())
print(customer_name.title())
product=product.replace("-"," ")
print(product)
customer_name = "Rahul,25,Bengaluru"
print(customer_name.split())
name="Data Analyst"
print(name.split())
email = "rahul@gmail.com"
print(email.split("@"))
classs="data,analyst"
print(classs.split())
words = ["Data", "Analyst"]
print("-".join(words))

product = "Data Analyst"
print(product.find("A"))
print(product.find("Analyst"))

product = "Mobile Phone"

print(product.find("P"))
print(product.find("Phone"))
print(product.find("Laptop"))


sales = [500, 1500, 2500, 4000, 6000, 8000]

high_sales = []

for amount in sales:
    if amount>2000:
        high_sales.append(amount)
print(high_sales)















