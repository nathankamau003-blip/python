class car:
    def move(self):
        print("The car is driving")
class motorcycle:
    def move(self):
        print("The motorcycle is riding")
class bicycle:
    def move(self):
        print("The bicycle is peddaling")
vehicles= [car(), motorcycle(), bicycle()]
for vehicle in vehicles:
    vehicle.move()

