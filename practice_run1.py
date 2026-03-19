class Workers:
    def __init__(self, name, age, salary):
        self.name=name
        self.age=age
        self.salary=salary
    def profile(self):
        if self.salary<=300:
            return (f"{self.name.title()} is a new employee\n"
                    f"When he turn {self.age+3}yrs in the firm\n" 
                    f"His ${self.salary} salary will increase to ${self.salary+50}\n")
            
        else:
            return (f"{self.name.title()} is a senior staff\n"
                    f"He is {self.age}yrs old\n"
                    f"He earns ${self.salary} in the firm")
who=Workers("suceess", 23, 300)

print(who.profile())

who1=Workers("Melody", 27, 350)
print(who1.profile())