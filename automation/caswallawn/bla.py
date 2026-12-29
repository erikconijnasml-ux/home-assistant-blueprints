import time


def aftellen(van, interval=0.2):
    """Telt af vanaf 'van' tot 1 met een instelbaar interval."""
    if van < 1:
        print("Geef een getal groter dan 0 op.")
        return
    for i in range(van, 0, -1):
        print(i)
        time.sleep(interval)
    print("Klaar!")


if __name__ == "__main__":
    try:
        waarde = int(input("Vanaf welk getal wil je aftellen? "))
        aftellen(waarde)
    except ValueError:
        print("Voer een geldig geheel getal in.")
