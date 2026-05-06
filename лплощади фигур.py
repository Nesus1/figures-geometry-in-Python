result = 0
def rect():
    global result
    a = float(input("Ширина: "))
    b = float(input("Высота: "))
    result = a*b

def trif():
    global result
    a = float(input("Основание: "))
    b = float(input("Высота: "))
    result = a * b * 0.5

def squr(side):
    global result
    result = side**2


def cirl():
    global result
    radiuse = float(input("Радиус: "))
    result = 3.14*radiuse**2


figur = input("1 - Прямоугольник\n"
              "2 - Треугольник\n"
              "3 - Квадрат\n"
              "4 - Круг\n")

if figur == "1":
    rect()
elif figur == "2":
    trif()
elif figur == "3":
    a = float(input("Введите сторону: "))
    squr(a)
elif figur == "4":
    cirl()

print("Площадь: ", result)


