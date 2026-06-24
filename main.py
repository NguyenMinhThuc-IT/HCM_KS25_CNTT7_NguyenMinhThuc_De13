class InventoryItem:
    def __init__(self, id, name, category, quantity, unit_price, storage_fee):
        self.__id = id
        self.__name = name
        self.__category = category
        self.__quantity = int(quantity)
        self.__unit_price = int(unit_price)
        self.__storage_fee = float(storage_fee)

        self.__total_inventory_value = 0.0
        self.__total_inventory = ""

    
        @property
        def id(self):
            return self.__id
        
        @property
        def name(self):
            return self.__name
        
        @property
        def category(self):
            return self.__category
        
        @property
        def quantity(self):
            return self.__quantity
        
        @property
        def unit_price(self):
            return self.__unit_price
        
        @property
        def storage_fee(self):
            return self.__storage_feee

        @property
        def total_inventory_value(self):
            return self.____total_inventory_value

        @property
        def total_inventory(self):
            return self.__total_inventory

        def calculate_inventory_value(self):
            if self.__total_inventory_value <= 5000000:
                self.__total_inventory = "Thấp"
            elif self.__total_inventory_value <= 20000000:
                self.__total_inventory = "Trung bình"
            elif self.__total_inventory_value <= 50000000:
                self.__total_inventory = "Cao"
            else:
                self.__total_inventory = "Rất cao"
        def calassify_inventory():
            self.__total_inventory_value = self.__quantity * self.__storage_fee

class InventoryItemManager: 
    def __init__(self):
        self.items = ["Tim" , "NGủ"]

    def show_all(self):
        print("--------- DANH SACH KHO HANG -----------")
        print("-"*150)
        print(f"Mã Hàng | Tên Hàng Hóa | Danh Mục | Số Lượng Tồn Kho | Đơn Giá Nhập | Chi Phí Lưu Kho | Tổng Giá Trị Tồn Kho | Phân Loại Giá Trị Tồn Kho")
        print("-"*150)
        if not self.items:
            print("Kho đang trống!!")
            return
        for i in self.items:
            print(f"{i.id:<5} | {i.name:<20} | {i.category:<10} | {i.quantity:<5} | {i.unit_price:<5} | {i.storage_fee:<5} | {i.total_inventory:<8} | {i.inventory_type:<5}")
            print("-"*150)

    def add_item(self):
        while True:
            id = input("Nhập mã hàng hóa: ")

            if not id:
                print("[Lỗi]-ID không được để rỗng")
                continue

            find = False
            for i in self.items:
                if find == id:
                    print("[Lỗi ID này đã tồn tại]")
                    find = True
            break
        name = input("Nhập tên sản phẩm: ")
        category = input("Nhập loại hàng hóa: ")
        while True:
            try:
                quantity = int(input("Nhập vào số lượng: "))
                 
                if quantity <= 0:
                    print("Lỗi không được nhỏ hơn 0 và bằng 0")
                elif quantity > 1000:
                    print("Kho không đủ sức chứa")
                    break
            except ValueError:
                print("Nhập vào là số nguyên")
            break

        while True:
            try:
                unit_price = int(input("Nhập vào đơn giá: "))
                 
                if unit_price < 0:
                    print("Lỗi không được nhỏ hơn 0 ")
            except ValueError:
                print("Nhập vào là số nguyên")
            break

        while True:
            try:
                storage_fee = int(input("Nhập vào chi phí lưu kho: "))
                 
                if storage_fee < 0:
                    print("Lỗi phải lớn hơn 0")
            except ValueError:
                print("Nhập vào là số nguyên")
            break

        new_item = InventoryItemManager(id, name, category, quantity, unit_price, storage_fee)
        self.items.append(new_item)
        print("Đã thêm thành công")

    def delete_item(self):
        id = input("Nhập id cần xóa: ")

        for item in self.items:
            if self.id == id:
                print(f"Đã tìm thấy id {id}")

            confim = input("Bạn có chắc muốn xóa id này không (Y/N)")
            if confim == "y":
                self.items.remove(item)
            elif confim == "n":
                print("Đã hoàn tác vụ Id không bị xóa")
            else:
                print("id của bạn không có trong kho") 
        print("lựa chọn không hợp lệ")

    def search_item(self):
        print("---- Tìm kiếm -----")

        search = input("Nhập vào Tên Hàng Hóa & Danh Mục Hàng Hóa: ").strip().lower()

        for i in self.items:
            if search in self.name.lower() or search in self.category.lower():
                print(f"Đã tìm thấy {i.id} | {i.name} {i.category} | {i.quantity} | {i.unit_price}")
        else:
            print("Không có hàng hóa hợp lệ")
            return            

def menu():
    print("""
============= MENU ===============
1. Hiểm thị danh sách hàng hóa
2. Thêm hàng hóa mới
3. Cập nhật hàng hóa
4. Xóa hàng hóa mới
5. Tìm kiếm hàng hóa
6. Thoát
==================================""")

def main():
    manager = InventoryItemManager()

    while True:
        menu()
        choice = input("Nhập lựa chọn của bạn: ")
        match choice:
            case "1":
                manager.show_all()
            case "2":
                manager.add_item()
            case "3":
                pass
            case "4":
                manager.delete_item()
            case "5":
                manager.search_item()
            case "6":
                print("[Thông báo]-Đang thoát chương trình!!")
                break
            case _:
                print("[Lỗi]-Lựa chọn không hợp lệ [ Vui lòng nhập lại!!]")
if __name__ == "__main__":
    main()
            

