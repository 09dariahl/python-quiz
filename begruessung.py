#  01 - willkommen und name eingabe


def begruessung():
    print("=================================")
    print("Willkommen zu unserem Quiz-Spiel!")
    print("=================================")


def name_eingabe():
    name = input("Wie heisst du?")
    print(f"Hallo {name}, willkommen zu unserem Quiz.")
    return name


# 02 - kategorie auswahl


def kategorie_auswahl():
    print("1. Allgemeinwissen")
    print("2. Sport")
    print("3. Geografie")
    print("4. Mathematik")

    kategorie = input("Wählen Sie eine Kategorie aus (1-4): ")
    if kategorie == "1":
        print("Sie haben Kategorie - Allgemeinwissen ausgewählt.")
    elif kategorie == "2":
        print("Sie haben Kategorie - Sport ausgewählt.")
    elif kategorie == "3":
        print("Sie haben Kategorie - Geografie ausgewählt.")
    elif kategorie == "4":
        print("Sie haben Kategorie - Mathematik ausgewählt.")
    else:
        print("Ungültige Auswahl (1-4)")
        return None

    return kategorie


# 03 - quiz spielen


def quiz_spielen(fragen):
    punkte = 0
    for frage in fragen:
        print(frage["question"])

    print("1.", frage["answers"][0])
    print("2.", frage["answers"][1])
    print("3.", frage["answers"][2])
    print("4.", frage["answers"][3])
