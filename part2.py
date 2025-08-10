class Product:
    def __init__(self, name, quantity):
        self.name = name
        self.quantity = quantity

class Store:
    def __init__(self):
        self.__products = []  # private attribute

    def add_product(self, name, quantity):
        product = Product(name, quantity)
        self.__products.append(product)

    def show_products(self):
        if not self.__products:
            print("ไม่มีสินค้าในร้าน")
        else:
            print("รายการสินค้าทั้งหมด:")
            for i, product in enumerate(self.__products, start=1):
                print(f"{i}. {product.name} - จำนวน {product.quantity}")

# ทดสอบการทำงาน
store = Store()
store.add_product("กล้วย", 10)
store.add_product("ส้ม", 20)
store.add_product("แอปเปิ้ล", 15)
store.show_products()