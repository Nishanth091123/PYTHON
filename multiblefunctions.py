class multiblefunctions():

    def bmi(self):
        bmi = float(input("enter your bmi:"))
        if bmi < 18:
            print("under weight")
        elif bmi < 25:
            print("normal weight")
        elif bmi < 30:
            print("over weight")
        else:
            print("very over weight")

    def value(self):
        value = int(input("enter the value"))
        if value == 10:
            print("correct")

    def age(self):
        age = int(input("enter your age:"))
        if age < 15:
            print("child")
        elif age < 22:
            print("teenager")
        elif age < 60:
            print("adult")
        else:
            print("senior citizen")

    def subfields(self):
        print("Sub-fields in AI are:")
        print("Machine Learning")
        print("Neural Networks")
        print("Vision")
        print("Robotics")
        print("Speech Processing")
        print("Natural Language Processing")

    def oddeven(self):
        num = int(input("enter number"))
        if num % 2 == 0:
            print(num, "is even number")
        else:
            print(num, "is odd number")


# Example usage (only runs if you execute this file directly,
# not when it's imported with "from multiblefunctions import multiblefunctions")
if __name__ == "__main__":
    obj = multiblefunctions()
    obj.bmi()
    obj.value()
    obj.age()
    obj.subfields()
    obj.oddeven()
   