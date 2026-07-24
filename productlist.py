#module example
#productlist.py
def create_product(product):
    print(product)
    print("Product Created")

def list_product(products):
    for product in products:
        print("product id",product["id"])
        print("product name",product["name"])
        print("Product Price",product["price"])
        print("==========================")



