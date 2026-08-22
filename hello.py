class student:
    def __init__(self):
        self.__name = None
        self.__roll = None

        def set_name(self,name):
            self_name = name

        def set_roll (self,roll):
            self.__roll = roll

        def get_name(self):
            return self.__name
        def get_roll(self):
            return self.__roll
s1 = student()

s1.set_name("tanisha")
s1.set_roll(101)

print("Name:", s1.get_name())
print("Roll:", s1.get_roll())


