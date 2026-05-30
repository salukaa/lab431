import turtle
import random


class Petal:
    """Клас для опису пелюстки"""

    def __init__(self, size, color):
        self.size = size
        self.color = color

    def draw(self, t):
        t.color(self.color)
        t.begin_fill()
        # Малюємо пелюстку за допомогою двох дуг
        for _ in range(2):
            t.circle(self.size, 60)
            t.left(120)
            t.circle(self.size, 60)
            t.left(120)
        t.end_fill()


class Leaf:
    """Клас для опису листка"""

    def __init__(self, size, color="green"):
        self.size = size
        self.color = color

    def draw(self, t, angle):
        current_heading = t.heading()
        t.setheading(angle)
        t.color(self.color)
        t.begin_fill()
        for _ in range(2):
            t.circle(self.size, 60)
            t.left(120)
            t.circle(self.size, 60)
            t.left(120)
        t.end_fill()
        t.setheading(current_heading)


class Stem:
    """Клас для опису стебла"""

    def __init__(self, length, color="darkgreen", thickness=5):
        self.length = length
        self.color = color
        self.thickness = thickness

    def draw(self, t, start_x, start_y):
        t.penup()
        t.goto(start_x, start_y)
        t.setheading(90)  # Направляємо черепашку вгору
        t.pendown()
        t.color(self.color)
        t.pensize(self.thickness)
        t.forward(self.length)
        t.pensize(1)  # Повертаємо стандартну товщину


class Flower:
    """Клас квітки (Композиція класів Stem, Leaf, Petal)"""

    def __init__(self, x, y, size, petal_color):
        self.x = x
        self.y = y
        self.size = size

        # Композиція: квітка сама ініціалізує свої складові частини
        self.stem = Stem(length=size * 2.5)
        self.petals = [Petal(size, petal_color) for _ in range(8)]
        self.leaves = [Leaf(size * 0.7), Leaf(size * 0.8)]

    def draw(self, t):
        # 1. Малюємо стебло
        self.stem.draw(t, self.x, self.y)
        top_x, top_y = t.pos()  # Зберігаємо координати верхівки стебла

        # 2. Малюємо листя на стеблі
        t.penup()
        t.goto(self.x, self.y + self.stem.length * 0.3)
        t.pendown()
        self.leaves[0].draw(t, 20)  # Листок праворуч

        t.penup()
        t.goto(self.x, self.y + self.stem.length * 0.6)
        t.pendown()
        self.leaves[1].draw(t, 160)  # Листок ліворуч

        # 3. Малюємо пелюстки (голівку квітки)
        t.penup()
        t.goto(top_x, top_y)
        t.pendown()

        angle_step = 360 / len(self.petals)
        for i, petal in enumerate(self.petals):
            t.setheading(i * angle_step)
            petal.draw(t)

        # 4. Малюємо серцевину квітки
        t.penup()
        t.goto(top_x, top_y - self.size * 0.15)
        t.setheading(0)
        t.pendown()
        t.color("yellow", "gold")
        t.begin_fill()
        t.circle(self.size * 0.15)
        t.end_fill()


def main():
    # Налаштування екрану
    screen = turtle.Screen()
    screen.title("Букет квітів")
    screen.bgcolor("lightcyan")

    t = turtle.Turtle()
    t.speed(0)  # Максимальна швидкість малювання
    t.hideturtle()  # Ховаємо курсор черепашки

    # Формуємо букет з кількох квітів з різними параметрами (x, y, розмір, колір)
    bouquet = [
        Flower(x=-120, y=-150, size=50, petal_color="red"),
        Flower(x=-40, y=-180, size=65, petal_color="darkviolet"),
        Flower(x=40, y=-200, size=55, petal_color="magenta"),
        Flower(x=120, y=-130, size=45, petal_color="coral"),
        Flower(x=0, y=-100, size=40, petal_color="white")
    ]

    # Малюємо кожну квітку з букета
    for flower in bouquet:
        flower.draw(t)

    # Залишаємо вікно відкритим до кліку
    screen.exitonclick()


if __name__ == "__main__":
    def main():
        # Налаштування екрану
        screen = turtle.Screen()
        screen.title("Букет квітів")
        screen.bgcolor("lightcyan")

        t = turtle.Turtle()
        t.speed(0)  # Максимальна швидкість малювання
        t.hideturtle()  # Ховаємо курсор черепашки

        # Формуємо букет з кількох квітів з різними параметрами
        bouquet = [
            Flower(x=-120, y=-150, size=50, petal_color="red"),
            Flower(x=-40, y=-180, size=65, petal_color="darkviolet"),
            Flower(x=40, y=-200, size=55, petal_color="magenta"),
            Flower(x=120, y=-130, size=45, petal_color="coral"),
            Flower(x=0, y=-100, size=40, petal_color="white")
        ]

        print("Початок малювання букета...")
        for flower in bouquet:
            # Виводимо інформацію про кожну квітку перед її малюванням
            print(
                f"Відмальовується квітка: координати ({flower.x}, {flower.y}), колір пелюсток - {flower.petals[0].color}")
            flower.draw(t)
        print("Букет успішно намальовано!")
        # ======================================

        # Залишаємо вікно відкритим до кліку
        screen.exitonclick()


    # Точка входу в програму залишається максимально простою
    if __name__ == "__main__":
        main()