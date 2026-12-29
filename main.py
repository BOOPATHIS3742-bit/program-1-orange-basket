class Orange:
def __init__(self, color, weight):
self.color = color
self.weight = weight

def display(self):
print(&quot;Orange Color:&quot;, self.color)
print(&quot;Orange Weight:&quot;, self.weight, &quot;grams&quot;)

class Basket:
def __init__(self):
self.oranges = []

def add_orange(self, orange):
self.oranges.append(orange)
print(orange.color, &quot;orange added to basket.&quot;)

def display_basket(self):
print(&quot;\nBasket Contents:&quot;)
for orange in self.oranges:
orange.display()

def total_weight(self):
total = 0
for orange in self.oranges:
total += orange.weight
print(&quot;Total Weight:&quot;, total, &quot;grams&quot;)

orange1 = Orange(&quot;Red&quot;, 150)
orange2 = Orange(&quot;Green&quot;, 120)
orange3 = Orange(&quot;Orange&quot;, 180)

basket = Basket()

basket.add_orange(orange1)
basket.add_orange(orange2)

basket.add_orange(orange3)

basket.display_basket()

basket.total_weight()
