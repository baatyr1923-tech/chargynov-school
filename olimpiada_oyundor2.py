"""
ИНФОРМАТИКА ОЛИМПИАДАСЫНА ДАЯРДЫК: ОЮНДОР ЖАНА АНИМАЦИЯ
Иштетүү: python olimpiada_oyundor.py   (Python 3, turtle камтылган)
"""
import turtle
import colorsys
import time


def beep():
    """Үн чыгаруу (терминалда). Windows'то winsound да колдонсо болот."""
    print("\a", end="", flush=True)


# ---------------------------------------------------------------
# 1. АНИМАЦИЯ: түстүү спираль (цикл жана бурч темасы)
# ---------------------------------------------------------------
def animatsiya():
    ekran = turtle.Screen()
    ekran.bgcolor("black")
    ekran.tracer(0)
    t = turtle.Turtle()
    t.hideturtle()
    t.speed(0)
    t.width(2)

    # ТАПШЫРМА: 59 санын 91 же 121 кылып өзгөртүп көр. Эмне болот?
    BURCH = 59
    for i in range(400):
        t.pencolor(colorsys.hsv_to_rgb((i % 360) / 360, 1, 1))
        t.forward(i * 0.8)
        t.left(BURCH)
        if i % 4 == 0:
            ekran.update()
    ekran.update()
    ekran.exitonclick()


# ---------------------------------------------------------------
# 2. ОЮН: "Сан табуу" - компьютер СЕНИН санынды табат
#    (бинардык издөө алгоритми, 1..100 ичинен максимум 7 аракет)
# ---------------------------------------------------------------
def san_tabuу():
    print("\n🎩 Мен 1ден 100гө чейин ойлонгон санынды 7 аракетте табам!")
    input("Санды ойлон да, Enter бас... ")
    left, right = 1, 100
    urunuu = 0
    while left <= right:
        orto = (left + right) // 2
        urunuu += 1
        j = input(f"Аракет {urunuu}: бул {orto} бекен? (көп / аз / туура): ").strip().lower()
        if j == "туура":
            beep()
            print(f"🎉 Таптым! {urunuu} аракет кетти.")
            print("Сыры: ар жолу мүмкүн болгон сандарды ЖАРЫМГА кыскартам.")
            return
        elif j == "көп":
            right = orto - 1
        elif j == "аз":
            left = orto + 1
    print("Ой, сен алдадың окшойт! 😄")

# ТАПШЫРМА: 1..1000000 болсо канча аракет керек? (жооп: 20)


# ---------------------------------------------------------------
# 3. ОЛИМПИАДА-КВЕСТ: автоматтык текшерүү (мини "жюри")
#    Окуучу ТОЛТУРУУ керек болгон жерлер: "# ---- СЕН ЖАЗ ----"
# ---------------------------------------------------------------
def cifra_summa(n):
    # ---- СЕН ЖАЗ ---- (мис: cifra_summa(1234) -> 10)
    return None


def jonokoy_san(n):
    # ---- СЕН ЖАЗ ---- (n жөнөкөй сан болсо True, болбосо False)
    return None


def fizzbuzz_sany(n):
    # ---- СЕН ЖАЗ ---- 1..n ичинен 3кө ЖЕ 5ке бөлүнгөн сандардын суммасы
    return None


TAPSHYRMALAR = [
    ("Цифралардын суммасы", cifra_summa,
     [(1234, 10), (7, 7), (99999, 45), (1000, 1)]),
    ("Жөнөкөй сан", jonokoy_san,
     [(2, True), (15, False), (97, True), (1, False), (10007, True)]),
    ("3 же 5ке бөлүнгөндөр", fizzbuzz_sany,
     [(10, 33), (1, 0), (100, 2418)]),
]


def kvest():
    print("\n🏆 ОЛИМПИАДА-КВЕСТ башталды!\n")
    jalpy = 0
    for at, funksiya, testter in TAPSHYRMALAR:
        otту = 0
        for kirish, kutulgon in testter:
            try:
                t0 = time.time()
                jооп = funksiya(kirish)
                ok = (jооп == kutulgon) and (time.time() - t0 < 1)
            except Exception:
                ok = False
            otту += ok
        juldyz = "⭐" * otту + "▫️" * (len(testter) - otту)
        print(f"{at:28} {juldyz}  ({otту}/{len(testter)})")
        if otту == len(testter):
            beep()
        jalpy += otту
    print(f"\nЖалпы упай: {jalpy}/{sum(len(t[2]) for t in TAPSHYRMALAR)}")


# ---------------------------------------------------------------
def menyu():
    while True:
        print("\n=== МЕНЮ ===\n1 - Анимация\n2 - Сан табуу оюну\n3 - Олимпиада-квест\n0 - Чыгуу")
        s = input("Тандоо: ").strip()
        if s == "1":
            animatsiya()
            return  # turtle'ден кийин кайра ачуу татаал, андыктан чыгабыз
        elif s == "2":
            san_tabuу()
        elif s == "3":
            kvest()
        elif s == "0":
            break


if __name__ == "__main__":
    menyu()
