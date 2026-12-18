class Movie:
    def __init__(self, title, duration, genre):
        self.title = title
        self.duration = duration
        self.genre = genre

    def __str__(self):
        return f"{self.title} | {self.genre} | {self.duration} хв."


class Seat:
    def __init__(self, row, number):
        self.row = row
        self.number = number
        self.is_booked = False

    def __str__(self):
        status = "X" if self.is_booked else "O"
        return f"{status}({self.row},{self.number})"


class Hall:
    def __init__(self, name, rows, seats_per_row):
        self.name = name
        self.rows = rows
        self.seats_per_row = seats_per_row

        # Матриця місць
        self.seats = [
            [Seat(i + 1, j + 1) for j in range(seats_per_row)]
            for i in range(rows)
        ]

    def show_seats(self):
        print(f"\nЗал: {self.name}")
        print("O - вільне місце, X - зайняте")

        print("     " + " ".join(
            f"{i + 1:2}" for i in range(self.seats_per_row)
        ))

        for i, row in enumerate(self.seats):
            print(
                f"{i + 1:2} | " +
                " ".join(
                    " X" if seat.is_booked else " O"
                    for seat in row
                )
            )

    def book_seat(self, row, number):
        if row < 1 or row > self.rows:
            return False

        if number < 1 or number > self.seats_per_row:
            return False

        seat = self.seats[row - 1][number - 1]

        if seat.is_booked:
            return False

        seat.is_booked = True
        return True


class Session:
    def __init__(self, movie, hall, time, price):
        self.movie = movie
        self.hall = hall
        self.time = time
        self.price = price

    def __str__(self):
        return (
            f"{self.movie.title} | "
            f"{self.time} | "
            f"{self.hall.name} | "
            f"{self.price} грн"
        )


class Ticket:
    def __init__(self, session, row, seat_number):
        self.session = session
        self.row = row
        self.seat_number = seat_number
        self.price = session.price

    def __str__(self):
        return (
            f"Квиток: {self.session.movie.title}, "
            f"час: {self.session.time}, "
            f"місце: ряд {self.row}, "
            f"місце {self.seat_number}, "
            f"{self.price} грн"
        )


class FoodItem:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name} - {self.price} грн"


class Order:
    def __init__(self):
        self.tickets = []
        self.food = []

    def add_ticket(self, ticket):
        self.tickets.append(ticket)

    def add_food(self, food_item, quantity):
        self.food.append((food_item, quantity))

    def total_price(self):
        total = 0

        for ticket in self.tickets:
            total += ticket.price

        for food_item, quantity in self.food:
            total += food_item.price * quantity

        return total

    def show_order(self):
        print("\n========== ЗАМОВЛЕННЯ ==========")

        if self.tickets:
            print("\nКВИТКИ:")

            for ticket in self.tickets:
                print(ticket)

        if self.food:
            print("\nПОП-КОРН:")

            for food_item, quantity in self.food:
                print(
                    f"{food_item.name} x{quantity} "
                    f"= {food_item.price * quantity} грн"
                )

        print("\nЗАГАЛЬНА СУМА:", self.total_price(), "грн")


class Cinema:
    def __init__(self):
        self.movies = []
        self.sessions = []
        self.food_menu = []

    def add_movie(self, movie):
        self.movies.append(movie)

    def add_session(self, session):
        self.sessions.append(session)

    def add_food(self, food):
        self.food_menu.append(food)

    def show_sessions(self):
        print("\n========== СЕАНСИ ==========")

        for i, session in enumerate(self.sessions):
            print(f"{i + 1}. {session}")

    def show_food_menu(self):
        print("\n========== МЕНЮ ==========")

        for i, food in enumerate(self.food_menu):
            print(f"{i + 1}. {food}")

    def run(self):
        print("================================")
        print("   СИСТЕМА КІНОТЕАТРУ")
        print("================================")

        order = Order()

        while True:
            print("\n========== МЕНЮ ==========")
            print("1. Переглянути сеанси")
            print("2. Забронювати / купити квиток")
            print("3. Переглянути місця")
            print("4. Купити попкорн")
            print("5. Показати замовлення")
            print("0. Вийти")

            choice = input("\nВаш вибір: ")

            if choice == "1":
                self.show_sessions()

            elif choice == "2":
                self.show_sessions()

                try:
                    session_number = int(
                        input("Оберіть номер сеансу: ")
                    )

                    session = self.sessions[session_number - 1]

                    session.hall.show_seats()

                    row = int(input("Введіть номер ряду: "))
                    seat = int(input("Введіть номер місця: "))

                    if session.hall.book_seat(row, seat):

                        ticket = Ticket(
                            session,
                            row,
                            seat
                        )

                        order.add_ticket(ticket)

                        print("\nКвиток успішно заброньовано!")
                        print(ticket)

                    else:
                        print(
                            "\nПомилка: місце вже зайняте "
                            "або введено неправильне місце."
                        )

                except (ValueError, IndexError):
                    print("Неправильний вибір!")

            elif choice == "3":
                self.show_sessions()

                try:
                    session_number = int(
                        input("Оберіть номер сеансу: ")
                    )

                    session = self.sessions[session_number - 1]

                    session.hall.show_seats()

                except (ValueError, IndexError):
                    print("Неправильний вибір!")

            elif choice == "4":
                self.show_food_menu()

                try:
                    food_number = int(
                        input("Оберіть товар: ")
                    )

                    quantity = int(
                        input("Введіть кількість: ")
                    )

                    food = self.food_menu[food_number - 1]

                    order.add_food(food, quantity)

                    print(
                        f"Додано: {food.name} x{quantity}"
                    )

                except (ValueError, IndexError):
                    print("Неправильний вибір!")

            elif choice == "5":
                order.show_order()

            elif choice == "0":
                print("\nДякуємо за використання системи!")
                break

            else:
                print("Невідомий пункт меню!")


# ==========================================
# СТВОРЕННЯ КІНОТЕАТРУ
# ==========================================

cinema = Cinema()


# Фільми
movie1 = Movie(
    "Аватар 2",
    192,
    "Фантастика"
)

movie2 = Movie(
    "Інтерстеллар",
    169,
    "Фантастика"
)

cinema.add_movie(movie1)
cinema.add_movie(movie2)


# Зали
hall1 = Hall(
    "Зал №1",
    6,
    8
)

hall2 = Hall(
    "Зал №2",
    5,
    6
)


# Сеанси
session1 = Session(
    movie1,
    hall1,
    "18:00",
    180
)

session2 = Session(
    movie2,
    hall2,
    "20:30",
    160
)

session3 = Session(
    movie1,
    hall1,
    "22:00",
    180
)

cinema.add_session(session1)
cinema.add_session(session2)
cinema.add_session(session3)


# Їжа
popcorn = FoodItem(
    "Попкорн великий",
    100
)

small_popcorn = FoodItem(
    "Попкорн малий",
    70
)

cola = FoodItem(
    "Кола",
    50
)

nachos = FoodItem(
    "Начос",
    120
)

cinema.add_food(popcorn)
cinema.add_food(small_popcorn)
cinema.add_food(cola)
cinema.add_food(nachos)


# Запуск програми
cinema.run()