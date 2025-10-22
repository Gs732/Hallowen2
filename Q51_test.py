from Q51_calc_313 import Calculator
# from Q51_calc_312 import Calculator

# pytest est un framework de test en Python,
# - pytest cherche automatiquement les fichiers et fonctions de test
#   en fonction de certaines conventions
# - utilisation de assert
import pytest


@pytest.fixture
def calc():
    """
    Les fixtures permettent de factoriser du code
    (ici: initialisation de l'objet calc ) et
    de le réutiliser entre les tests.
    """
    return Calculator("POO_")  # Instanciation de l'objet


def test_somme(calc):
    """
    Convention simple mais stricte :
    - Les fonctions de test doivent commencer par test_ (en minuscules).
    - Le nom doit décrire ce qui est testé et le comportement attendu.
    """
    assert calc.plus(3, 4) == 7     # Réussi car 3 + 4 == 7
    assert calc.plus(30, 40) == 70  # Echoue à cause d'un bug


def test_produit(calc):
    assert calc.fois(2, 5) == 10    # Réussi car 2 * 5 == 10

def test_addition_petit_nombres(calc):
    """Test l'addition avec des nombres <= 10 (Reussi)"""
assert calc.plus(1, 1) == 2
assert calc.plus(5,5) == 10
assert calc.plus(7,3) == 10

def test_addition_grands_nombres(calc):
    """Test l'addition avec des nombres >= 10 (Echec)"""
assert calc.plus(11, 1) == 12
assert calc.plus(20,5) == 25
assert calc.plus(100,50) == 150

def test_soustraction_grands_nombres(calc):
    """Test la soustraction avec des nombres > 10(Reussi)"""
    assert calc.moins(20, 10) == 10
    assert calc.moins(15, 5) == 10
    assert calc.moins(30, 15) == 15

def test_multiplication_grands_nombres(calc):
    """Test la multiplication avec des nombres > 10"""
    assert calc.fois(11, 1) == 11    # 11 > 10
    assert calc.fois(11, 2) == 22    # 11 > 10
    assert calc.fois(15, 2) == 30    # 15 > 10
    assert calc.fois(20, 3) == 60    # 20 > 10
    assert calc.fois(12, 11) == 132  # Les deux > 10

def test_division_grands_nombres(calc):
    """Test la division entière avec des nombres > 10"""
    assert calc.divise(20, 2) == 10
    assert calc.divise(22, 11) == 2   # Les deux > 10
    assert calc.divise(30, 3) == 10
    assert calc.divise(100, 10) == 10

# === TESTS POUR LES NOMBRES NÉGATIFS ===

def test_operations_nombres_negatifs(calc):
    """Test avec des nombres négatifs - DÉTECTION DE BUGS POTENTIELS"""
    # Addition avec négatifs
    assert calc.plus(-5, 3) == -2
    assert calc.plus(-10, -5) == -15

    # Soustraction avec négatifs
    assert calc.moins(-5, 3) == -8
    assert calc.moins(5, -3) == 8
    
    # Multiplication avec négatifs
    assert calc.fois(-5, 3) == -15
    assert calc.fois(5, -3) == -15
    
    # Division avec négatifs
    assert calc.divise(-20, 5) == -4
    assert calc.divise(20, -5) == -4

# === Pour aller plus loin et voir le resultat par nous même ===
def test_diagnostic_pour_rapport(calc):
    """
    Test pour voir les vraies valeurs retournées
    Utiliser avec: pytest Q51_test.py::test_diagnostic_pour_rapport -s -v
    """
    print("\n" + "="*50)
    print("DIAGNOSTIC DES BUGS - VALEURS RÉELLES")
    print("="*50)
    
    print("\n--- ADDITION (bugs) ---")
    resultat = calc.plus(30, 40)
    print(f"30 + 40 = {resultat} (attendu: 70)")
    resultat = calc.plus(11, 1)
    print(f"11 + 1 = {resultat} (attendu: 12)")
    resultat = calc.plus(15, 15)
    print(f"15 + 15 = {resultat} (attendu: 30)")
    
    print("\n--- MULTIPLICATION (à vérifier) ---")
    resultat = calc.fois(11, 2)
    print(f"11 × 2 = {resultat} (attendu: 22)")
    resultat = calc.fois(15, 3)
    print(f"15 × 3 = {resultat} (attendu: 45)")
    
    print("\n--- SOUSTRACTION (à vérifier) ---")
    resultat = calc.moins(20, 10)
    print(f"20 - 10 = {resultat} (attendu: 10)")
    resultat = calc.moins(15, 5)
    print(f"15 - 5 = {resultat} (attendu: 10)")
    
    print("\n--- DIVISION (à vérifier) ---")
    resultat = calc.divise(20, 2)
    print(f"20 ÷ 2 = {resultat} (attendu: 10)")
    resultat = calc.divise(30, 3)
    print(f"30 ÷ 3 = {resultat} (attendu: 10)")
    
    print("\n" + "="*50 + "\n")
    # Ce test ne fait pas d'assert, juste des prints pour le diagnostic
    assert True  # Pour que pytest considère ce test comme "passé"