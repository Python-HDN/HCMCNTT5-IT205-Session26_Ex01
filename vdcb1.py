# Nguyên nhân: Lập trình viên định nghĩa lớp con Warrior kế thừa từ lớp cha Character nhưng trong hàm khởi tạo __init__ của Warrior lại bỏ quên việc gọi hàm khởi tạo của lớp cha.

# Trong Python, khi lớp con định nghĩa một hàm __init__ mới, nó sẽ ghi đè hoàn toàn (override) hàm __init__ của lớp cha. Do không triệu hồi lớp cha, các thuộc tính name, hp, và attack_power chưa từng được khởi tạo cho đối tượng của lớp Warrior.

# Cú pháp thiếu: Lập trình viên đã thiếu cú pháp super().__init__(name, hp, attack_power) ở ngay đầu hàm khởi tạo của lớp Warrior.

# Character.__init__(self, name, hp, attack_power) 

# Tên lỗi (Exception): TypeError

# Nguyên nhân: Phép so sánh lớn hơn (>) là một toán tử có sẵn, tuy nhiên Python chỉ tự biết cách so sánh các kiểu dữ liệu cơ bản (như số nguyên, số thực, chuỗi...). Đối với các đối tượng tự định nghĩa phức tạp (Custom Objects) như Warrior, Python không thể tự đoán xem bạn muốn so sánh dựa trên tiêu chí nào (Máu? Tên? Hay Giáp?). Vì vậy, dấu > sẽ vô tác dụng và ném ra ngoại lệ TypeError.
                                                                                                                                                                                                                                                                                                                   
# Magic method cần dùng: Khai báo Dunder method __gt__ (Greater Than) vào trong lớp Warrior.

# Số lượng tham số: Hàm này nhận vào đúng 2 tham số:

# self: Đại diện cho đối tượng chiến binh bên trái dấu >.

# other: Đại diện cho đối tượng chiến binh bên phải dấu >.



# Lớp cha: Nhân vật cơ bản
class Character:
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power

# Lớp con: Chiến binh cận chiến
class Warrior(Character):
    def __init__(self, name, hp, attack_power, bonus_armor):
        # Sửa Lỗi 1: Triệu hồi hàm khởi tạo của lớp cha để kế thừa thuộc tính sinh tồn
        super().__init__(name, hp, attack_power)
        self.bonus_armor = bonus_armor

    def get_total_power(self):
        """Hàm tính tổng sức mạnh chiến đấu của chiến binh."""
        return self.attack_power + self.bonus_armor

    def __gt__(self, other):
        """
        Nạp chồng toán tử '>' (Greater Than)
        So sánh tổng sức mạnh chiến đấu giữa 2 đối tượng Warrior.
        """
        if not isinstance(other, Warrior):
            return NotImplemented
        return self.get_total_power() > other.get_total_power()

# --- KỊCH BẢN MATCHMAKING CHUẨN ---
if __name__ == "__main__":
    # Tạo 2 đối tượng chiến binh với các chỉ số ban đầu
    w1 = Warrior("Arthur", 1000, 150, 50)   # Tổng sức mạnh: 150 + 50 = 200
    w2 = Warrior("Lancelot", 900, 180, 10)  # Tổng sức mạnh: 180 + 10 = 190

    # In thông báo xuất trận (Không còn lỗi AttributeError)
    print(f"Chiến binh {w1.name} xuất trận!")

    # So sánh sức mạnh bằng toán tử '>' trực tiếp (Không còn lỗi TypeError)
    if w1 > w2:
        print(f"{w1.name} mạnh hơn {w2.name}!")
    else:
        print(f"{w2.name} mạnh hơn hoặc hòa!")

