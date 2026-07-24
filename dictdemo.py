product ={"id":"P001","name":"Laptop","price":67654} #single product
print(type(product)) # dict
print(product)

p = product["price"] #get
print(p)

product["price"] = 55000 #set
print(product)

products =[
            {"id":"P001","name":"Laptop","price":67654,"stock":10},
            {"id":"P002","name":"Smart Phones","price":25000,"stock":0},
            {"id":"P003","name":"Tablet","price":7654,"stock":0},
            {"id":"P004","name":"Smart Watch","price":3500,"stock":5}
          ]

for item in products:
    p = item["price"]
    gst = (p*5)/100
    item["pricewithgst"]=p + gst # to add new key/value
    print("Product Id",item["id"])
    print("Product Name",item["name"])
    print("Product Price",item["price"])
    print("PricewithGST",item["pricewithgst"])
    print("Stock",item["stock"])
    print("=================================")
    del item["stock"]
print(products)
products.clear()
print(products)

persons = [
    {"id": "P001", "name": "Amit", "age": 25,"gender":"Male"},
    {"id": "P002", "name": "Priya", "age": 22,"gender":"Female"}
    {"id": "P003", "name": "Rahul", "age": 28,"gender":"Male"},
    {"id": "P004", "name": "Sneha", "age": 24,"gender":"Female"}
    {"id": "P005", "name": "Vikas", "age": 30},"gender":"Male"}
    {"id": "P006", "name": "Neha", "age": 27,"gender":"Female"}
]    
    
