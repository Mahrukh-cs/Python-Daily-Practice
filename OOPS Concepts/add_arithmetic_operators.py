class Distance:
    def __init__(self, km):
        self.km = km

    def __add__(self, other):
        return self.km + other.km
        # create new object
        # return Distance(self.km + other.km)

    def __sub__(self, other):
        # return self.km - other.km
        return Distance(self.km - other.km)

    def __mul__(self, times):
        return self.km * times
        # return Distance(self.km * times)

    def __str__(self):
        return f"{self.km} Km"

d1 = Distance(15)
d2 = Distance(10)
print(d1 + d2)
# new_distance = Distance(d1 + d2)
# print(new_distance)
print(d1 - d2)
print(d1 * 6)
print(d1.__str__())