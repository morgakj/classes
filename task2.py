class Student:
    def __init__(self,firstname,lastname):

        self.firstname = firstname
        self.lastname = lastname
        self.score =[]

    def fullname(self):
        return f"{self.firstname } {self.lastname}"
         #print(student1.firstname, student1.lastname)
    def  AddScore(self,new_score):
        return self.score.append(new_score)
    def TotalScore(self):
        return sum(self.score)
    def highestscore(self):
        return max(self.score)
    def lowestscore(self):
        return min(self.score)
james= Student("james", "john")
just =Student("just","jah")
print(james.AddScore(30))
print(just.AddScore(40))
print(james.fullname())
print("james highest",james.highestscore())
class Bus:
    def __init__(self, capacity):
        self.capacity = capacity
        self.passenger_list = []

    def add_passenger(self, name):
        if len(self.passenger_list) >= self.capacity:
            return "Bus is full!"
        else:
            self.passenger_list.append(name)
            return f"{name} added."

    def remove_passenger(self, name):
        if name in self.passenger_list:
            self.passenger_list.remove(name)
            return f"{name} removed."
        else:
            return f"{name} not found."

    def show_passengers(self):
        return self.passenger_list


# Example usage
metro_bus = Bus(capacity=3)
print(metro_bus.add_passenger("John"))
print(metro_bus.add_passenger("Mary"))
print(metro_bus.add_passenger("Paul"))
print(metro_bus.add_passenger("Lisa"))  # "Bus is full!"
print(metro_bus.show_passengers())      # ["John", "Mary", "Paul"]
