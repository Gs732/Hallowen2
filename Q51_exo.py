from Q51_calc_313 import Calculator

cal = Calculator("POO_")

# Exemples existants (déjà dans le fichier)
p = cal.plus(4, 3)
print(p)

m = cal.moins(4, 3)
print(m)

f = cal.fois(4, 3)
print(f)

d = cal.divise(4, 3)
print(d)

try:
    d = cal.divise(4, 0)
    print(d)
except:
    print("division par zéro impossible")

# Expression 1: (3 + (5 - 2)) * 2
try:
    temp1 = cal.moins(5, 2)
    temp2 = cal.plus(3, temp1)
    resultat1 = cal.fois(temp2, 2)
    print(resultat1)  # Afficher le résultat
except Exception as e:
    print(f"Erreur Expression 1: {e}")

# Expression 2: (12 + 14) * (3 - 16)
try:
    temp1 = cal.plus(12, 14)
    temp2 = cal.moins(3, 16)
    resultat2 = cal.fois(temp1, temp2)
    print(resultat2)  # Afficher le résultat
except Exception as e:
    print(f"Erreur Expression 2: {e}")

# Expression 3: (-3 + 1) * (12 - ((2 + 2) * -3))
try:
    temp1 = cal.plus(-3, 1)
    temp2 = cal.plus(2, 2)
    temp3 = cal.fois(temp2, -3)
    temp4 = cal.moins(12, temp3)
    resultat3 = cal.fois(temp1, temp4)
    print(resultat3)  # Afficher le résultat
except Exception as e:
    print(f"Erreur Expression 3: {e}")