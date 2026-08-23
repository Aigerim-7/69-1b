from datetime import datetime

class Person:
    def init(self, name, birth_date, occupation, higher_education):
        self.name = name
        self.birth_date = birth_date
        self.__occupation = occupation
        self.__higher_education = higher_education

    @property
    def age(self):
        birth_dt = datetime.strptime(self.__birth_date, "%d.%m.%Y")
        today = datetime.now()
        return today.year - birth_dt.year - ((today.month, today.day) < (birth_dt.month, birth_dt.day))

    @property
    def occupation(self):
        return self.__occupation

    @property
    def higher_education(self):
        return self.__higher_education

    def introduce(self):
        edu_status = "есть высшее образование" if self.__higher_education else "нет высшего образования"
        print(f"Привет, меня зовут {self.name}. Моя профессия {self.__occupation}. У меня {edu_status}.")

class Classmate(Person):
    def __init(self, name, birth_date, occupation, higher_education, group_name):
        super().init(name, birth_date, occupation, higher_education)
        self.group_name = group_name

    def introduce(self):
        edu_status = "есть высшее образование" if self.higher_education else "нет высшего образования"
        print(f"Привет, меня зовут {self.name}. Моя профессия {self.occupation}. Я учился в группе {self.group_name}. У меня {edu_status}.")

class Friend(Person):
    def init(self, name, birth_date, occupation, higher_education, hobby):
        super().init(name, birth_date, occupation, higher_education)
        self.hobby = hobby

    def introduce(self):
        edu_status = "есть высшее образование" if self.higher_education else "нет высшего образования"
        print(f"Привет, меня зовут {self.name}. Моя профессия {self.occupation}. Мое хобби {self.hobby}. У меня {edu_status}.")

cl1 = Classmate("Максим", "12.05.2001", "студент", True, "10А")
cl1.introduce()
print(cl1.age)

fr1 = Friend("Алина", "25.10.2000", "менеджер", True, "теннис")
fr1.introduce()
print(fr1.age)
