class Employee:
    def __init__(self, name: str, position: str, base_salary: float, experience_years: int):
        self.name = name
        self.position = position
        self.base_salary = base_salary
        self.experience_years = experience_years

    def salary(self) -> float:
        # Надбавка 2% за каждый год стажа
        return self.base_salary * (1 + 0.02 * self.experience_years)

    def introduce(self) -> str:
        return (
            f"Меня зовут {self.name}, я {self.position}, "
            f"стаж: {self.experience_years} лет, зарплата: {self.salary():.2f}."
        )


class Manager(Employee):
    def __init__(
        self,
        name: str,
        position: str,
        base_salary: float,
        experience_years: int,
        department: str,
        subordinates_count: int,
        bonus_percent: float,
    ):
        super().__init__(name, position, base_salary, experience_years)
        self.department = department
        self.subordinates_count = subordinates_count
        self.bonus_percent = bonus_percent

    def salary(self) -> float:
        base = super().salary()
        return base * (1 + self.bonus_percent / 100)

    def introduce(self) -> str:
        return (
            f"Руководитель {self.name} (отдел «{self.department}», "
            f"подчинённых: {self.subordinates_count}, бонус: {self.bonus_percent}%), "
            f"зарплата: {self.salary():.2f}."
        )


class Developer(Employee):
    LEVEL_BONUSES = {
        "junior": 0.0,
        "middle": 0.30,
        "senior": 0.60,
    }

    def __init__(
        self,
        name: str,
        position: str,
        base_salary: float,
        experience_years: int,
        language: str,
        level: str,
    ):
        super().__init__(name, position, base_salary, experience_years)
        self.language = language
        self.level = level.lower()
        if self.level not in self.LEVEL_BONUSES:
            raise ValueError(f"Неизвестный уровень: {level}")

    def salary(self) -> float:
        base = super().salary()
        return base * (1 + self.LEVEL_BONUSES[self.level])

    def introduce(self) -> str:
        return (
            f"Разработчик {self.name} ({self.level}, {self.language}), "
            f"стаж: {self.experience_years} лет, зарплата: {self.salary():.2f}."
        )


team = [
    Manager("Алина", "Team Lead", 150000, 6, "Platform", 8, 20),
    Manager("Максим", "Product Manager", 140000, 4, "Growth", 5, 15),
    Developer("Иван", "Backend Engineer", 120000, 5, "Python", "senior"),
    Developer("Елена", "Frontend Engineer", 100000, 3, "TypeScript", "middle"),
    Developer("Дмитрий", "Mobile Engineer", 95000, 2, "Kotlin", "middle"),
    Developer("София", "QA Automation", 70000, 1, "Python", "junior"),
]

for member in team:
    print(member.introduce())

payroll = sum(member.salary() for member in team)
print(f"Общий зарплатный фонд: {payroll:.2f}")
#

# №2
class TourPackage:
    def __init__(self, title: str, country: str, days: int, base_price: float):
        self.title = title
        self.country = country
        self.days = days
        self.base_price = base_price

    def season_discount(self, month: int) -> float:
        # Возвращает долю скидки (например, 0.15 = 15%)
        if month in (11, 12, 1, 2):
            return 0.10
        if month in (6, 7, 8):
            return 0.0
        return 0.15

    def total_price(self, persons: int, month: int = 7) -> float:
        discount = self.season_discount(month)
        return self.base_price * persons * (1 - discount)

    def describe(self) -> str:
        return f"Тур «{self.title}» ({self.country}), {self.days} дн., база: {self.base_price:.2f}"


class BeachTour(TourPackage):
    def __init__(
        self,
        title: str,
        country: str,
        days: int,
        base_price: float,
        resort: str,
        hotel_stars: str,
        flight_included: bool,
        meal_plan: str,
    ):
        super().__init__(title, country, days, base_price)
        self.resort = resort
        self.hotel_stars = hotel_stars
        self.flight_included = flight_included
        self.meal_plan = meal_plan

    def season_discount(self, month: int) -> float:
        if month in (6, 7, 8):
            return 0.0
        if month in (5, 9):
            return 0.12
        return 0.25

    def total_price(self, persons: int, month: int = 7) -> float:
        price = super().total_price(persons, month)
        if self.flight_included:
            price += 25000 * persons
        return price

    def describe(self) -> str:
        flight = "с перелётом" if self.flight_included else "без перелёта"
        return (
            f"Пляжный тур «{self.title}» — {self.country}, {self.resort}, "
            f"отель {self.hotel_stars}, {self.days} дн., питание {self.meal_plan}, {flight}."
        )


class AdventureTour(TourPackage):
    def __init__(
        self,
        title: str,
        country: str,
        days: int,
        base_price: float,
        route: str,
        fitness_level: str,
        gear_list: list[str],
        guide_included: bool,
    ):
        super().__init__(title, country, days, base_price)
        self.route = route
        self.fitness_level = fitness_level
        self.gear_list = gear_list
        self.guide_included = guide_included

    def season_discount(self, month: int) -> float:
        if month in (6, 7, 8, 9):
            return 0.05
        return 0.20

    def total_price(self, persons: int, month: int = 7) -> float:
        price = super().total_price(persons, month)
        if self.guide_included:
            price += 15000
        return price

    def describe(self) -> str:
        guide = "гид включён" if self.guide_included else "без гида"
        gear = ", ".join(self.gear_list)
        return (
            f"Приключение «{self.title}» ({self.country}), маршрут: {self.route}, "
            f"сложность: {self.fitness_level}, {self.days} дн., {guide}, снаряжение: [{gear}]."
        )


beach_tours = [
    BeachTour("Солнечный берег", "Турция", 7, 45000, "Анталья", "5*", True, "AI"),
    BeachTour("Лазурный бриз", "Кипр", 10, 52000, "Айя-Напа", "4*", True, "HB"),
    BeachTour("Тёплый залив", "Египет", 8, 38000, "Шарм-эль-Шейх", "4*", False, "BB"),
]

adventure_tours = [
    AdventureTour("Тропами Тянь-Шаня", "Кыргызстан", 9, 48000, "Каракол — Ала-Кёль", "средний", ["трекинговые ботинки", "спальник", "рюкзак"], True),
    AdventureTour("Вулканы Камчатки", "Россия", 11, 85000, "Мутновский — Горелый", "сложный", ["кошки", "штормовка", "трекинговые палки"], True),
    AdventureTour("Каньоны и озёра", "Алтай", 6, 36000, "Чуйский тракт — Марс", "лёгкий", ["ветровка", "дождевик", "термос"], False),
]

for tour in beach_tours + adventure_tours:
    print(tour.describe(), "Цена за 2 чел. (июль):", f"{tour.total_price(2, 7):.2f}")
    
    #  №3
    
    
class Appliance:
    ENERGY_COEFF = {
        "A++": 0.7,
        "A+": 0.85,
        "A": 1.0,
        "B": 1.2,
        "C": 1.4,
    }

    def __init__(self, brand: str, power_watts: int, price: float, energy_class: str):
        self.brand = brand
        self.power_watts = power_watts
        self.price = price
        self.energy_class = energy_class.upper()
        if self.energy_class not in self.ENERGY_COEFF:
            raise ValueError(f"Неизвестный класс энергопотребления: {energy_class}")

    def energy_cost(self, hours: float, rate: float) -> float:
        # rate — стоимость 1 кВт*ч
        kwh = (self.power_watts / 1000) * hours * self.ENERGY_COEFF[self.energy_class]
        return kwh * rate

    def spec(self) -> str:
        return (
            f"{self.brand}: мощность {self.power_watts} Вт, "
            f"класс {self.energy_class}, цена {self.price:.2f}"
        )

    def compare(self, other: "Appliance") -> str:
        diff_price = self.price - other.price
        diff_power = self.power_watts - other.power_watts
        return (
            f"Сравнение {self.brand} и {other.brand}: "
            f"разница в цене {diff_price:+.2f}, разница в мощности {diff_power:+d} Вт."
        )


class WashingMachine(Appliance):
    def __init__(
        self,
        brand: str,
        power_watts: int,
        price: float,
        energy_class: str,
        drum_kg: float,
        modes: list[str],
        wash_temp: int,
    ):
        super().__init__(brand, power_watts, price, energy_class)
        self.drum_kg = drum_kg
        self.modes = modes
        self.wash_temp = wash_temp

    def spec(self) -> str:
        return (
            f"Стиральная машина {super().spec()}, барабан {self.drum_kg} кг, "
            f"макс. темп. {self.wash_temp}°C, режимы: {', '.join(self.modes)}."
        )


class Refrigerator(Appliance):
    def __init__(
        self,
        brand: str,
        power_watts: int,
        price: float,
        energy_class: str,
        volume_liters: int,
        chambers: int,
        freezer_temp: int,
    ):
        super().__init__(brand, power_watts, price, energy_class)
        self.volume_liters = volume_liters
        self.chambers = chambers
        self.freezer_temp = freezer_temp

    def spec(self) -> str:
        return (
            f"Холодильник {super().spec()}, объём {self.volume_liters} л, "
            f"камер: {self.chambers}, морозилка до {self.freezer_temp}°C."
        )


wm = WashingMachine("Bosch", 2000, 42000, "A++", 8.0, ["Хлопок", "Синтетика", "Быстрая 15"], 90)
fridge = Refrigerator("LG", 180, 54000, "A+", 360, 2, -18)

print(wm.spec())
print(fridge.spec())
print("Расход стирки (2ч по 6 руб/кВт*ч):", f"{wm.energy_cost(2, 6):.2f}")
print("Расход холодильника (24ч по 6 руб/кВт*ч):", f"{fridge.energy_cost(24, 6):.2f}")
print(wm.compare(fridge))




    #№4




class Athlete:
    def __init__(self, name: str, age: int, country: str, medals: list[tuple[str, int]] | None = None):
        self.name = name
        self.age = age
        self.country = country
        # Храним список кортежей (медаль, год)
        self.medals: list[tuple[str, int]] = list(medals) if medals else []

    def add_medal(self, medal: str, year: int) -> None:
        self.medals.append((medal, year))

    def medals_count(self) -> int:
        return len(self.medals)

    def avg_speed(self) -> float:
        return 0.0

    def achievement(self) -> str:
        return (
            f"{self.name} ({self.country}, {self.age} лет): "
            f"медалей — {self.medals_count()}, ср. скорость — {self.avg_speed():.2f} м/с."
        )


class Swimmer(Athlete):
    def __init__(
        self,
        name: str,
        age: int,
        country: str,
        specialization: str,
        record_100m_sec: float,
        style: str,
        medals: list[tuple[str, int]] | None = None,
    ):
        super().__init__(name, age, country, medals)
        self.specialization = specialization
        self.record_100m_sec = record_100m_sec
        self.style = style

    def avg_speed(self) -> float:
        return 100.0 / self.record_100m_sec

    def achievement(self) -> str:
        return (
            f"Пловец {self.name} ({self.country}), стиль: {self.style} ({self.specialization}), "
            f"100м за {self.record_100m_sec:.2f}с ({self.avg_speed():.2f} м/с), "
            f"медалей: {self.medals_count()}."
        )


class Sprinter(Athlete):
    def __init__(
        self,
        name: str,
        age: int,
        country: str,
        distance_m: float,
        record_sec: float,
        starts_count: int,
        medals: list[tuple[str, int]] | None = None,
    ):
        super().__init__(name, age, country, medals)
        self.distance_m = distance_m
        self.record_sec = record_sec
        self.starts_count = starts_count

    def avg_speed(self) -> float:
        return self.distance_m / self.record_sec

    def achievement(self) -> str:
        return (
            f"Спринтер {self.name} ({self.country}), {self.distance_m}м за {self.record_sec:.2f}с "
            f"({self.avg_speed():.2f} м/с), стартов: {self.starts_count}, "
            f"медалей: {self.medals_count()}."
        )


swimmer = Swimmer("Артём", 22, "Казахстан", "спринт", 48.5, "вольный", [("Золото", 2024)])
swimmer.add_medal("Серебро", 2025)

sprinter = Sprinter("Даниил", 24, "Узбекистан", 100, 10.12, 35, [("Бронза", 2023)])

print(swimmer.achievement())
print(sprinter.achievement())

faster = swimmer if swimmer.avg_speed() > sprinter.avg_speed() else sprinter
print(f"Выше средняя скорость у спортсмена: {faster.name} ({faster.avg_speed():.2f} м/с)")





#  №5


class Property:
    def __init__(self, address: str, area_sqm: float, price: float, year_built: int, current_year: int = 2026):
        self.address = address
        self.area_sqm = area_sqm
        self.price = price
        self.year_built = year_built
        self.current_year = current_year

    def price_per_sqm(self) -> float:
        return self.price / self.area_sqm

    def is_affordable(self, budget: float) -> bool:
        return self.price <= budget

    def age(self) -> int:
        return max(0, self.current_year - self.year_built)

    def describe(self) -> str:
        return (
            f"{self.address}: {self.area_sqm} м², цена {self.price:.2f} "
            f"({self.price_per_sqm():.2f}/м²), возраст {self.age()} лет."
        )


class Apartment(Property):
    def __init__(
        self,
        address: str,
        area_sqm: float,
        price: float,
        year_built: int,
        floor: int,
        rooms: int,
        has_balcony: bool,
        prop_type: str,
    ):
        super().__init__(address, area_sqm, price, year_built)
        self.floor = floor
        self.rooms = rooms
        self.has_balcony = has_balcony
        self.prop_type = prop_type

    def describe(self) -> str:
        balcony = "с балконом" if self.has_balcony else "без балкона"
        return (
            f"Квартира ({self.prop_type}) — {super().describe()} "
            f"Этаж: {self.floor}, комнат: {self.rooms}, {balcony}."
        )


class House(Property):
    def __init__(
        self,
        address: str,
        area_sqm: float,
        price: float,
        year_built: int,
        floors: int,
        plot_sotki: float,
        material: str,
        has_garage: bool,
    ):
        super().__init__(address, area_sqm, price, year_built)
        self.floors = floors
        self.plot_sotki = plot_sotki
        self.material = material
        self.has_garage = has_garage

    def describe(self) -> str:
        garage = "есть гараж" if self.has_garage else "нет гаража"
        return (
            f"Дом ({self.material}) — {super().describe()} "
            f"Этажей: {self.floors}, участок: {self.plot_sotki} сот., {garage}."
        )


properties: list[Property] = [
    Apartment("ул. Ленина, 12", 64, 6800000, 2022, 5, 2, True, "новостройка"),
    Apartment("пр. Мира, 45", 52, 4600000, 1998, 3, 2, False, "вторичка"),
    House("с. Орто-Сай, ул. Садовая, 8", 180, 11700000, 2018, 2, 6.0, "кирпич", True),
    House("мкр. Аламедин-1, 19", 140, 8400000, 2015, 2, 4.5, "газобетон", False),
]

for item in properties:
    print(item.describe(), "| Доступно при бюджете 8 млн:", item.is_affordable(8_000_000))

best_value = min(properties, key=lambda p: p.price_per_sqm())
print("Лучшее соотношение цена/площадь:", best_value.describe())



   # №6
   
class Food:
    def __init__(
        self,
        name: str,
        calories_100g: float,
        proteins_100g: float,
        fats_100g: float,
        carbs_100g: float,
        price_per_kg: float,
    ):
        self.name = name
        self.calories_100g = calories_100g
        self.proteins_100g = proteins_100g
        self.fats_100g = fats_100g
        self.carbs_100g = carbs_100g
        self.price_per_kg = price_per_kg

    def label(self) -> str:
        return (
            f"[{self.name}] на 100г: {self.calories_100g:.0f} ккал | "
            f"Б: {self.proteins_100g}г, Ж: {self.fats_100g}г, У: {self.carbs_100g}г | "
            f"Цена: {self.price_per_kg:.2f}/кг"
        )

    def calories_per_serving(self, serving_g: float) -> float:
        return self.calories_100g * (serving_g / 100.0)


class Dairy(Food):
    def __init__(
        self,
        name: str,
        calories_100g: float,
        proteins_100g: float,
        fats_100g: float,
        carbs_100g: float,
        price_per_kg: float,
        fat_percent: float,
        shelf_life_days: int,
        dairy_type: str,
    ):
        super().__init__(name, calories_100g, proteins_100g, fats_100g, carbs_100g, price_per_kg)
        self.fat_percent = fat_percent
        self.shelf_life_days = shelf_life_days
        self.dairy_type = dairy_type

    def is_fresh(self, days_since_production: int) -> bool:
        return 0 <= days_since_production <= self.shelf_life_days
    
    def label(self) -> str:
        return (
            f"{super().label()} | {self.dairy_type}, жирность {self.fat_percent}%, "
            f"срок годности {self.shelf_life_days} дн."
        )


class Bakery(Food):
    def __init__(
        self,
        name: str,
        calories_100g: float,
        proteins_100g: float,
        fats_100g: float,
        carbs_100g: float,
        price_per_kg: float,
        ingredients: str,
        weight_g: float,
        bakery_type: str,
    ):
        super().__init__(name, calories_100g, proteins_100g, fats_100g, carbs_100g, price_per_kg)
        self.ingredients = ingredients
        self.weight_g = weight_g
        self.bakery_type = bakery_type

    def label(self) -> str:
        return (
            f"{super().label()} | {self.bakery_type}, вес {self.weight_g}г, "
            f"состав: {self.ingredients}"
        )


yogurt = Dairy("Йогурт натуральный", 66, 4.3, 3.2, 5.0, 180, 3.2, 10, "йогурт")
bread = Bakery("Хлеб цельнозерновой", 245, 8.5, 2.1, 46.0, 140, "цельнозерновая мука, вода, соль, закваска", 400, "хлеб")

print(yogurt.label())
print("Свежий через 4 дня:", yogurt.is_fresh(4), "| 200г:", f"{yogurt.calories_per_serving(200):.1f} ккал")
print(bread.label())
print("150г хлеба:", f"{bread.calories_per_serving(150):.1f} ккал")



     #   №7
     
     
class Instrument:
    def __init__(self, name: str, origin_country: str, year_created: int, inst_type: str):
        self.name = name
        self.origin_country = origin_country
        self.year_created = year_created
        self.inst_type = inst_type

    def tune(self) -> str:
        return f"{self.name}: инструмент настроен."

    def play(self) -> str:
        return f"{self.name}: звучит партия."

    def describe(self) -> str:
        return f"{self.name} ({self.inst_type}, {self.origin_country}, {self.year_created} г.)"


class StringInstrument(Instrument):
    def __init__(
        self,
        name: str,
        origin_country: str,
        year_created: int,
        strings_count: int,
        deck_material: str,
        string_type: str,
    ):
        super().__init__(name, origin_country, year_created, "струнный")
        self.strings_count = strings_count
        self.deck_material = deck_material
        self.string_type = string_type

    def tune(self) -> str:
        return f"{self.name}: настраиваем {self.strings_count} струн (дека: {self.deck_material})."

    def play(self) -> str:
        technique = "смычком" if self.string_type == "смычковый" else "щипком"
        return f"{self.name}: играем {technique}."

    def describe(self) -> str:
        return (
            f"{super().describe()} — {self.string_type}, струн: {self.strings_count}, "
            f"дека: {self.deck_material}."
        )


class WindInstrument(Instrument):
    def __init__(
        self,
        name: str,
        origin_country: str,
        year_created: int,
        note_range: str,
        material: str,
        wind_type: str,
    ):
        super().__init__(name, origin_country, year_created, "духовой")
        self.note_range = note_range
        self.material = material
        self.wind_type = wind_type

    def tune(self) -> str:
        return f"{self.name}: проверяем строй в диапазоне {self.note_range}."

    def play(self) -> str:
        return f"{self.name}: звучит духовая партия ({self.wind_type}, {self.material})."

    def describe(self) -> str:
        return (
            f"{super().describe()} — {self.wind_type}, материал: {self.material}, "
            f"диапазон: {self.note_range}."
        )


orchestra: list[Instrument] = [
    StringInstrument("Скрипка", "Италия", 1720, 4, "ель", "смычковый"),
    StringInstrument("Арфа", "Франция", 1810, 47, "ель", "щипковый"),
    WindInstrument("Флейта", "Германия", 1847, "C4–D7", "металл", "деревянный"),
    WindInstrument("Труба", "Германия", 1820, "F#3–C6", "металл", "медный"),
]

for inst in orchestra:
    print(inst.describe())
    print(" ", inst.tune())
    print(" ", inst.play())
    
    
    
    # №8
class Mountain:
    def __init__(self, name: str, height_m: float, country: str, first_ascent_year: int):
        self.name = name
        self.height_m = height_m
        self.country = country
        self.first_ascent_year = first_ascent_year

    def is_highaltitude(self) -> bool:
        return self.height_m > 5000

    def climbing_difficulty(self) -> str:
        return "Оценка сложности не задана"

    def describe(self) -> str:
        alt = "высокогорная (>5000 м)" if self.is_highaltitude() else "до 5000 м"
        return (
            f"{self.name} ({self.country}), {self.height_m:.0f} м [{alt}], "
            f"первое восхождение: {self.first_ascent_year}"
        )


class Peak(Mountain):
    DIFFICULTY_TEXT = {
        1: "очень низкая (1/5)",
        2: "низкая (2/5)",
        3: "средняя (3/5)",
        4: "высокая (4/5)",
        5: "экстремальная (5/5)",
    }

    def __init__(
        self,
        name: str,
        height_m: float,
        country: str,
        first_ascent_year: int,
        difficulty: int,
        route_type: str,
        length_km: float,
    ):
        super().__init__(name, height_m, country, first_ascent_year)
        if difficulty not in self.DIFFICULTY_TEXT:
            raise ValueError("Сложность должна быть от 1 до 5")
        self.difficulty = difficulty
        self.route_type = route_type
        self.length_km = length_km

    def climbing_difficulty(self) -> str:
        return self.DIFFICULTY_TEXT[self.difficulty]

    def describe(self) -> str:
        return (
            f"Пик {super().describe()} | маршрут: {self.route_type}, "
            f"{self.length_km} км, сложность: {self.climbing_difficulty()}."
        )


class Volcano(Mountain):
    def __init__(
        self,
        name: str,
        height_m: float,
        country: str,
        first_ascent_year: int,
        status: str,
        last_eruption_year: int,
        crater_diameter_m: float,
    ):
        super().__init__(name, height_m, country, first_ascent_year)
        self.status = status
        self.last_eruption_year = last_eruption_year
        self.crater_diameter_m = crater_diameter_m

    def climbing_difficulty(self) -> str:
        if self.status.lower() == "активный":
            return "опасное восхождение из-за активности вулкана"
        if self.is_highaltitude():
            return "сложное высокогорное восхождение"
        return "умеренная сложность"

    def describe(self) -> str:
        return (
            f"Вулкан {super().describe()} | статус: {self.status}, "
            f"извержение: {self.last_eruption_year} г., кратер: {self.crater_diameter_m} м, "
            f"сложность: {self.climbing_difficulty()}."
        )


peaks = [
    Peak("Ленина", 7134, "Кыргызстан / Таджикистан", 1928, 3, "снежно-ледовый", 14.0),
    Peak("Коммунизма", 7495, "Таджикистан", 1933, 5, "смешанный", 20.0),
    Peak("Учитель", 4527, "Кыргызстан", 1938, 2, "скальный", 7.5),
]

volcanoes = [
    Volcano("Ключевская Сопка", 4750, "Россия", 1788, "активный", 2025, 600),
    Volcano("Фудзи", 3776, "Япония", 1860, "спящий", 1707, 500),
    Volcano("Килиманджаро", 5895, "Танзания", 1889, "спящий", 1800, 2400),
]

for m in peaks + volcanoes:
    print(m.describe())