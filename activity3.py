class India():
    def capital(self):
        print("new Delhi is thwe capital of India. ")

    def language(self):
        print("Hindi is the most widely spoken landuage of India.")

    def type(self):
        print("india is the most powerful countries in the world .")

class Thailand():
    def capital(self):
        print("Bankok is the capital of Thailand")

    def language(selrf):
        print("Thai is the official language of thailand")

    def type(self):
        print("Thailand is the world torist place ")

obj_ind = India()
obj_thai = Thailand()

for country in (obj_ind, obj_thai):
    country.capital()
    country.language()
    country.type()