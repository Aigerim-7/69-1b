class Person:
    def init(self, name, birth_date, occupation, higher_education):
        self.name = name
        self.birth_date = birth_date
        self.occupation = occupation
        self.higher_education = higher_education

    def introduce(self):
        edu_status = "высшее образование есть" if self.higher_education else "высшего образования нет"
        print(
            f"Привет, меня зовут {self.name}, я родился {self.birth_date}, по профессии {self.occupation}, {edu_status}.")


class Classmate(Person):
    def init(self, name, birth_date, occupation, higher_education, group_name):
        # Вызов конструктора родительского класса
        super().init(name, birth_date, occupation, higher_education)
        self.group_name = group_name

    def introduce(self):
        print(
            f"Привет, меня зовут {self.name}, мы учимся вместе в группе {self.group_name}, я родился {self.birth_date}, планирую стать {self.occupation}.")


class Friend(Person):
    def init(self, name, birth_date, occupation, higher_education, hobby):
        super().init(name, birth_date, occupation, higher_education)
        self.hobby = hobby

    def introduce(self):
        print(
            f"Привет, меня зовут {self.name}, я твой друг, я родился {self.birth_date}, работаю {self.occupation}, а мое хобби — {self.hobby}.")


print("=== Основное задание ===")

classmate1 = Classmate("Максим", "15.04.2005", "маркетологом", False, "М-101")
classmate2 = Classmate("Олег", "22.09.2004", "бухгалтером", False, "Б-202")

friend1 = Friend("Денис", "11.02.2003", "дизайнером", False, "игра на гитаре")
friend2 = Friend("Артем", "07.12.2002", "фотографом", False, "скейтбординг")

classmate1.introduce()
classmate2.introduce()
friend1.introduce()
friend2.introduce()

print("\n=== Доп задание 1 (Цикл по списку) ===")

person1 = Person("Евгений", "10.10.1990", "юрист", True)

people_list = [person1, classmate1, classmate2, friend1, friend2]

for person in people_list:
    person.introduce()