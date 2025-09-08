class Student:
    def __init__(self,firstname,lastname):
        self.firstname = firstname
        self.lastname =lastname
        self.score =[]
    def fullname(self):
        return f"{self.firstname} {self.lastname}"
    def AddScore(self,new_score):
        return self.score.append(new_score)
    def TotalScore(self):
        return sum(self.score)
    def highestscore(self):
        return max(self.score)
    def lowestscore(self):
        return  min(self.score)
    def welcome(self):
        return f"welcome to blockfuselabs {student1.fullname()}"
student1 = Student("justice","morgak")
student2 = Student("john","smith")
print(student1.welcome())
print(student1.fullname())
print(student1.AddScore(20))
print(student1.AddScore(59))
print(student1.AddScore(30))
print(student1.TotalScore())
print(student1.highestscore())
print(student1.lowestscore())
