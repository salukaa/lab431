import turtle
import random

class Figure:
    """Базовий клас геометричної фігури"""

    def __init__(self, x=0, y=0, color="black", bg_color="lightcyan"):
        self.x = x
        self.y = y
        self.color = color
        self.bg_color = bg_color
        self.visible = False

    def is_drawn(self):
        return self.visible

    def set_color(self, color):
        self.color = color

    def set_position(self, x, y):
        self.x = x
        self.y = y

    def draw(self, t):
        if self.visible:
            return
        self.visible = True

    def erase(self, t):
        if not self.visible:
            return
        self._draw_with_color(t, self.bg_color)
        self.visible = False

    def move(self, t, x, y):
        if not self.visible:
            self.x = x
            self.y = y
            return

        self.erase(t)
        self.x = x
        self.y = y
        self.draw(t)

    def _draw_with_color(self, t, color):
        raise NotImplementedError("Must be implemented in subclass")

class Petal(Figure):
    """Клас для опису пелюстки"""

    def __init__(self, size, color):
        super().__init__(color=color)
        self.size = size

    def _draw_with_color(self, t, color):
        t.color(color)
        t.begin_fill()

        for _ in range(2):
            t.circle(self.size, 60)
            t.left(120)
            t.circle(self.size, 60)
            t.left(120)

        t.end_fill()

    def draw(self, t):
        super().draw(t)
        t.penup()
        t.goto(self.x, self.y)
        t.pendown()
        self._draw_with_color(t, self.color)


class Leaf(Figure):
    """Клас для опису листка"""

    def __init__(self, size, color="green"):
        super().__init__(color=color)
        self.size = size

    def _draw_with_color(self, t, color):
        current_heading = t.heading()

        t.color(color)
        t.begin_fill()

        for _ in range(2):
            t.circle(self.size, 60)
            t.left(120)
            t.circle(self.size, 60)
            t.left(120)

        t.end_fill()
        t.setheading(current_heading)

    def draw(self, t, angle=0):
        super().draw(t)
        t.penup()
        t.goto(self.x, self.y)
        t.pendown()

        t.setheading(angle)
        self._draw_with_color(t, self.color)



class Stem(Figure):
    """Клас для опису стебла"""

    def __init__(self, length, color="darkgreen", thickness=5):
        super().__init__(color=color)
        self.top_y = None
        self.top_x = None
        self.length = length
        self.thickness = thickness

    def _draw_with_color(self, t, color):
        t.color(color)
        t.pensize(self.thickness)

        t.setheading(90)
        t.forward(self.length)

    def draw(self, t):
        super().draw(t)

        t.penup()
        t.goto(self.x, self.y)
        t.pendown()

        self._draw_with_color(t, self.color)

        # зберігаємо верхівку
        self.top_x, self.top_y = t.pos()


class Flower(Figure):
    """Клас квітки (Композиція класів Stem, Leaf, Petal)"""

    def __init__(self, x, y, size, petal_color):
        super().__init__(x, y)

        self.size = size

        self.stem = Stem(length=size * 2.5)
        self.petals = [Petal(size, petal_color) for _ in range(8)]
        self.leaves = [Leaf(size * 0.7), Leaf(size * 0.8)]

    def draw(self, t):
        super().draw(t)

        # 1. стебло
        self.stem.set_position(self.x, self.y)
        self.stem.draw(t)

        top_x, top_y = self.stem.top_x, self.stem.top_y

        # 2. листки
        self.leaves[0].set_position(self.x, self.y + self.stem.length * 0.3)
        self.leaves[0].draw(t, 20)

        self.leaves[1].set_position(self.x, self.y + self.stem.length * 0.6)
        self.leaves[1].draw(t, 160)

        # 3. пелюстки
        angle_step = 360 / len(self.petals)

        for i, petal in enumerate(self.petals):
            angle = i * angle_step
            petal.set_position(top_x, top_y)

            t.penup()
            t.goto(top_x, top_y)
            t.setheading(angle)
            t.pendown()

            petal.draw(t)

        # 4. серцевина
        t.penup()
        t.goto(top_x, top_y - self.size * 0.15)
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

    # Формуємо букет з кількох квітів
    bouquet = [
        Flower(x=-120, y=-150, size=50, petal_color="red"),
        Flower(x=-40, y=-180, size=65, petal_color="darkviolet"),
        Flower(x=40, y=-200, size=55, petal_color="magenta"),
        Flower(x=120, y=-130, size=45, petal_color="coral"),
        Flower(x=0, y=-100, size=40, petal_color="white")
    ]

    # Створюю файл output.txt
    with open("output.txt", "w", encoding="utf-8") as out_file:
        out_file.write("Початок малювання букета...\n")

        for flower in bouquet:
            out_file.write(
                f"Відмальовується квітка: координати ({flower.x}, {flower.y}), колір пелюсток - {flower.petals[0].color}\n")
            # Малюємо квітку
            flower.draw(t)

        out_file.write("Букет успішно намальовано!\n")
    screen.exitonclick()


if __name__ == "__main__":
    main()