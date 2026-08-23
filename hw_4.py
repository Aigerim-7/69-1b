class Contact:
    def init(self, name, phone_number):
        self.name = name
        self.phone_number = phone_number

    @classmethod
    def validate_phone_number(cls, phone_number):
        phone_str = str(phone_number)
        return len(phone_str) == 10 and phone_str.isdigit()

class ContactList:
    def init(self):
        self.contacts = []

print(Contact.validate_phone_number("1234567890"))
print(Contact.validate_phone_number("12345"))
print(Contact.validate_phone_number("12345678901"))
print(Contact.validate_phone_number("abcdefghij"))