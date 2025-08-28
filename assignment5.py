class Superhero:
	def __init__(self, name, power):
		self.name = name
		self.power = power

	def introduce(self):
		print("My name is", self.name)
		print("My superpower is", self.power)

class Sidekick(Superhero):
	def __init__(self, name, power, hero_name):
		super().__init__(name, power)
		self.hero_name = hero_name

	def help_hero(self):
		print(self.name, "helps", self.hero_name)

class Vehicle:
	def move(self):
		print("The vehicle moves.")

class Car(Vehicle):
	def move(self):
		print("The car drives.")

class Plane(Vehicle):
	def move(self):
		print("The plane flies.")

if __name__ == "__main__":
	hero = Superhero("Warigia", "Invisibility")
	hero.introduce()
	sidekick = Sidekick("Matteaus", "Speed", hero.name)
	sidekick.introduce()
	sidekick.help_hero()

	vehicles = [Car(), Plane()]
	for v in vehicles:
		v.move()
