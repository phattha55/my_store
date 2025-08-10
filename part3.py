class Product:
    def __init__(self, name, description, price, online_shop):
        self.name = name
        self.description = description
        self.price = price
        self.online_shop = online_shop


class Customer:
    def __init__(self, name, email, address):
        self.name = name
        self.email = email
        self.address = address
        self.cart = []  # รายการสินค้าในตะกร้า (list of tuples: (Product, quantity))
        self.past_orders = []  # รายการคำสั่งซื้อที่สั่งไปแล้ว


class OnlineShop:
    def __init__(self, name, url):
        self.name = name
        self.url = url
        self.products = []  # รายการสินค้าในร้าน

    def add_product(self, product):
        self.products.append(product)

    def addingItemsToCart(self, customer, product, quantity):
        customer.cart.append((product, quantity))
        print(f"เพิ่ม {product.name} x{quantity} ลงในตะกร้าของ {customer.name} แล้ว")

    def checkOut(self, customer):
        if not customer.cart:
            print("ไม่มีสินค้าในตะกร้า ไม่สามารถทำการชำระเงินได้")
            return

        print(f"\nกำลังชำระเงินสำหรับ {customer.name} ...")
        total = 0
        order_items = []
        for product, quantity in customer.cart:
            subtotal = product.price * quantity
            total += subtotal
            order_items.append({
                "product_name": product.name,
                "quantity": quantity,
                "subtotal": subtotal
            })

        order_id = len(customer.past_orders) + 1
        order = {
            "order_id": order_id,
            "items": order_items,
            "total": total
        }

        customer.past_orders.append(order)
        customer.cart.clear()  # เคลียร์ตะกร้า
        print(f"สั่งซื้อสำเร็จ! รหัสคำสั่งซื้อ: {order_id}, ยอดรวม: {total:.2f} บาท")

    def orderTracking(self, customer, order_id):
        print(f"\nตรวจสอบสถานะคำสั่งซื้อของ {customer.name} รหัสคำสั่งซื้อ: {order_id}")
        for order in customer.past_orders:
            if order["order_id"] == order_id:
                print("รายการคำสั่งซื้อ:")
                for item in order["items"]:
                    print(f"- {item['product_name']} x{item['quantity']} = {item['subtotal']} บาท")
                print(f"รวมทั้งหมด: {order['total']} บาท")
                return
        print("ไม่พบคำสั่งซื้อที่ระบุ")

# -------------------------
# ทดสอบการทำงานของระบบ
# -------------------------

# สร้างร้านค้า
shop = OnlineShop("Gadget World", "www.gadgetworld.com")

# เพิ่มสินค้า
product1 = Product("Gaming Mouse Pro X", "เมาส์สำหรับเกมเมอร์", 1500.0, shop)
product2 = Product("Mechanical Keyboard Z", "คีย์บอร์ดแมคคานิคอล", 3200.0, shop)
shop.add_product(product1)
shop.add_product(product2)

# สร้างลูกค้า
customer1 = Customer("สมชาย", "somchai@email.com", "123/45 ถนนประชาชื่น")

# ลูกค้าเพิ่มสินค้าในตะกร้า
shop.addingItemsToCart(customer1, product1, 1)
shop.addingItemsToCart(customer1, product2, 2)

# ลูกค้าชำระเงิน
shop.checkOut(customer1)

# ตรวจสอบสถานะคำสั่งซื้อ
shop.orderTracking(customer1, 1)