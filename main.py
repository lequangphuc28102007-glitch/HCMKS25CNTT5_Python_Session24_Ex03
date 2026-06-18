import re


class MemberCard:
    """
    Member Card Management System
    """

    point_value_vnd = 1000

    def __init__(self, card_id, name):
        self.card_id = card_id
        self.name = name.title()
        self.__points = 0
        self.__tier = "Standard"

    @property
    def points(self):
        return self.__points

    @property
    def tier(self):
        return self.__tier

    @staticmethod
    def is_valid_card_id(card_id):
        """
        Check card id format.

        Valid examples:
        RC01
        RC99
        """
        pattern = r"^RC\d{2}$"
        return bool(re.match(pattern, card_id))

    def earn_points(self, bill_amount):
        """
        Earn points from purchase.

        Every 10,000 VND = 1 point.
        """

        earned_points = bill_amount // 10000
        old_tier = self.__tier

        self.__points += earned_points

        if self.__points >= 100:
            self.__tier = "VIP"

        promoted = (
            old_tier == "Standard"
            and self.__tier == "VIP"
        )

        return earned_points, promoted

    def redeem_points(self, points_to_use):
        """
        Redeem points for discount.
        """

        if points_to_use <= 0:
            return False, 0

        if points_to_use > self.__points:
            return False, 0

        self.__points -= points_to_use

        discount = (
            points_to_use *
            MemberCard.point_value_vnd
        )

        return True, discount

    @classmethod
    def update_point_value(cls, new_value):
        cls.point_value_vnd = new_value

    def __str__(self):
        return (
            f"Mã: {self.card_id} | "
            f"Tên: {self.name:<20} | "
            f"Điểm: {self.points:<4} | "
            f"Hạng: {self.tier}"
        )



def find_card(cards_database, card_id):
    for card in cards_database:
        if card.card_id == card_id:
            return card
    return None


def input_positive_int(message):
    while True:
        try:
            value = int(input(message))

            if value <= 0:
                print("Giá trị phải lớn hơn 0!")
                continue

            return value

        except ValueError:
            print("Vui lòng nhập số nguyên hợp lệ!")


cards_database = []

card1 = MemberCard("RC01", "Nguyen Van A")
card1.earn_points(1500000)  # 150 điểm

card2 = MemberCard("RC02", "Tran Thi B")
card2.earn_points(200000)  # 20 điểm

cards_database.extend([card1, card2])



while True:

    print("\n===== HỆ THỐNG THẺ THÀNH VIÊN RIKKEI COFFEE =====")
    print("1. Xem danh sách thẻ thành viên")
    print("2. Đăng ký thẻ mới")
    print("3. Khách mua hàng (Tích điểm)")
    print("4. Khách dùng điểm (Đổi ưu đãi)")
    print("5. Cập nhật tỷ giá quy đổi điểm")
    print("0. Thoát chương trình")
    print("================================================")

    choice = input("Chọn chức năng (1-6): ").strip()
    match choice:
        case "1":
            print("\n--- DANH SÁCH THẺ THÀNH VIÊN ---")

            if not cards_database:
                print("Chưa có dữ liệu.")
                continue

            for index, card in enumerate(cards_database, start=1):
                print(f"{index}. {card}")

        case "2":

            print("\n--- ĐĂNG KÝ THẺ THÀNH VIÊN MỚI ---")

            card_id = input("Nhập mã thẻ: ").strip()

            if not MemberCard.is_valid_card_id(card_id):
                print(
                    "Mã thẻ không hợp lệ! "
                    "Định dạng đúng: RC01, RC99..."
                )
                continue

            if find_card(cards_database, card_id):
                print("\nMã thẻ đã tồn tại trong hệ thống!")
                print("Vui lòng kiểm tra lại.")
                continue

            name = input("Nhập tên khách hàng: ").strip()

            if not name:
                print("Tên khách hàng không được để trống!")
                continue

            new_card = MemberCard(card_id, name)
            cards_database.append(new_card)

            print("\nĐăng ký thẻ thành viên thành công!")
            print(f"Mã thẻ: {new_card.card_id}")
            print(f"Tên khách hàng: {new_card.name}")
            print(f"Điểm ban đầu: {new_card.points}")
            print(f"Hạng thẻ: {new_card.tier}")

        case "3":

            print("\n--- KHÁCH MUA HÀNG - TÍCH ĐIỂM ---")

            card_id = input("Nhập mã thẻ: ").strip()

            card = find_card(cards_database, card_id)

            if not card:
                print("Không tìm thấy thẻ!")
                continue

            bill_amount = input_positive_int(
                "Nhập tổng tiền hóa đơn: "
            )

            earned_points, promoted = card.earn_points(
                bill_amount
            )

            print(f"\nKhách hàng: {card.name}")
            print(f"Hóa đơn: {bill_amount:,} VNĐ")
            print(f"Số điểm được tích: {earned_points}")
            print(f"Tổng điểm hiện tại: {card.points}")

            if promoted:
                print(
                    "\nChúc mừng! Khách hàng đã được "
                    "nâng hạng lên VIP."
                )

            print(f"Hạng thẻ hiện tại: {card.tier}")

        case "4":

            print("\n--- KHÁCH DÙNG ĐIỂM - ĐỔI ƯU ĐÃI ---")

            card_id = input("Nhập mã thẻ: ").strip()

            card = find_card(cards_database, card_id)

            if not card:
                print("Không tìm thấy thẻ!")
                continue

            points_to_use = input_positive_int(
                "Nhập số điểm muốn sử dụng: "
            )

            success, discount = card.redeem_points(
                points_to_use
            )

            if success:

                print(f"\nĐã trừ {points_to_use} điểm.")
                print(
                    f"Khách hàng được giảm giá "
                    f"{discount:,} VNĐ vào hóa đơn!"
                )
                print(
                    f"Số điểm còn lại: {card.points}"
                )
                print(
                    f"Hạng thẻ hiện tại: {card.tier}"
                )

            else:

                print("\nKhông thể đổi điểm!")

                if points_to_use > card.points:
                    print(
                        "Số điểm muốn sử dụng vượt quá "
                        "số điểm hiện có."
                    )

                print(
                    f"Điểm hiện tại của khách: "
                    f"{card.points}"
                )
                print("Điểm cũ được giữ nguyên.")
                print(
                    f"Số điểm sau giao dịch: "
                    f"{card.points}"
                )

        case "5":

            print(
                "\n--- CẬP NHẬT TỶ GIÁ QUY ĐỔI ĐIỂM ---"
            )

            print(
                f"Tỷ giá hiện tại: "
                f"1 điểm = "
                f"{MemberCard.point_value_vnd:,} VNĐ"
            )

            new_value = input_positive_int(
                "Nhập tỷ giá mới cho 1 điểm: "
            )

            MemberCard.update_point_value(
                new_value
            )

            print("\nCập nhật tỷ giá thành công!")
            print(
                f"Tỷ giá mới: "
                f"1 điểm = "
                f"{MemberCard.point_value_vnd:,} VNĐ"
            )

        case "0":

            print(
                "\nCảm ơn bạn đã sử dụng hệ thống "
                "thẻ thành viên Rikkei Coffee!"
            )
            break

        case _:
            print("Lựa chọn không hợp lệ!")