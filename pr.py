from abc import ABC, abstractmethod

class Employee(ABC):
    def __init__(self, name, salary):
        if not self.is_valid_name(name):
            raise ValueError("Имя должно быть минимум из 2 символов")

        self._name = name          
        self.__salary = 0          
        self.set_salary(salary)

    def get_salary(self):
        return self.__salary

    def set_salary(self, value):
        if value < 0:
            raise ValueError("Зарплата не может быть < 0")
        self.__salary = value

    @abstractmethod
    def work(self):
        pass

    @classmethod
    def create_from_string(cls, data):
        name, salary = data.split(",")
        return cls(name, float(salary))

    @staticmethod
    def is_valid_name(name):
        return len(name) >= 2

    # ===== Магические методы =====
    def __str__(self):
        return f"{self._name} - {self.__salary}"

    def __len__(self):
        return len(self._name)

    def __eq__(self, other):
        if isinstance(other, Employee):
            return self.__salary == other.__salary
        return False

class LoggerMixin:
    def log(self, message):
        print(f"[LOG]: {message}")


class BonusMixin:
    def add_bonus(self, amount):
        if amount < 0:
            raise ValueError("Бонус не может быть отрицательным")
        self.set_salary(self.get_salary() + amount)

class Developer(Employee, LoggerMixin, BonusMixin):
    def work(self):
        return "Пишет код"


class Manager(Employee, LoggerMixin):
    def work(self):
        return "Управляет командой"



if __name__ == "__main__":
    dev = Developer("He", 1000)
    mgr = Manager.create_from_string("She,1500")

    dev.add_bonus(500)
    dev.log("Разработчик получил бонус")

    employees = [dev, mgr]

    for emp in employees:
        print(emp.work())
        print(emp)
        print(len(emp))

    dev2 = Developer("Tim", 1500)
    print("Сравнение зарплат:", dev == dev2)