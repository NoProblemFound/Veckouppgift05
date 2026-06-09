##############################################################
# En funktion som kan ge oss multiplikationstabellen.        #
# Parametern "n" talar om vilket tals tabell vi ska skapa.   #
# Parametern "limit" talar om var vi ska sluta.              #
##############################################################
'''
Krav
Funktionen ska ta två parametrar, n som talar om vilket tals tabell ska skapas och limit när tabellen ska sluta.
Funktionen ska beräkna produkten av n multiplicerat med alla heltal från 1 till limit.
Funktionen ska returnera en multipliktionstabell i format n * i = resultat.
Funktionen ska avbryta beräkningen om resultatet blir större än det största representerbara flyttalet.
Parameter n ska kunna hantera både heltal och flyttal.
Funktionen ska returnera ett flyttal avrundat till 2 decimaler.
Funktionen ska returnera None om någon av parametrarna n eller limit är ogiltiga.
Resultatet ska presenteras i följande format '5 x 1 = 5'.

AK:
1 Funktionen ska returnera en multiplikationstabell när parametrar n och limit är giltiga.
2 Resultatet ska innehålla alla multiplikationer från 1 upp till och med limit.
3 Funktionen ska fungera korrekt när n är ett heltal.
4 Funktionen ska fungera korrekt när n är ett flyttal (t.ex. 3.14).
5 Given tex 3.1415 ska det avrundas till 3.14
6 Funktionen ska returnera None när n eller limit är ogiltiga.
7 Funktionen ska avbryta beräkningen om någon produkt överskrider det största flyttalet.
8 Om beräkningen avbryts pga för stort värde ska de värden som hunnit beräknas presenteras i resultatet.
9 Resultaten ska presenteras från 1 till limit, tex
2 x 1 = 2
2 x 2 = 4
2 x 3 = 6
'''

import sys
import tests_for_multiplication_table

#Tar reda på det största talet som dator hanterar.
max_value = sys.float_info.max

def print_multiplikationstabellen(result):
    if result:
        for i in result:
            print(i)


def multiplication_table(n, limit):
    result = []
    string = ""
    #Kontrollera om n och limit har giltiga tal
    if not isinstance(n, (int, float)) or not isinstance(limit, int):
        print("n or limit is not a value number")
        return None
    #Kontrollera om n är mindre än det största talet.
    if n > max_value:
        print("n är för stort, kan ej skapa multiplikationstabellen")
        return None
    for i in range(1, limit + 1):
        product = round(n * i,2)
        #Avbryter beräkningen när n x i = inf.
        if product > max_value:
            break
        else:
            string = str(n) + " x " + str(i) + " = " + str(product)
            result.append(string)
    return result

result = multiplication_table(2, 4)
print_multiplikationstabellen(result)

def test_multiplication_table():
    expected =["1 x 1 = 1","1 x 2 = 2","1 x 3 = 3"]
    assert (multiplication_table(1, 3)) == expected
    expected = ["5 x 1 = 5", "5 x 2 = 10", "5 x 3 = 15", "5 x 4 = 20"]
    assert (multiplication_table(5, 4)) == expected

    #Testar med dictionary, tycker koden blir rensare med detta sätt att koda.
    for (a, b), expected in tests_for_multiplication_table.results.items():
        assert (multiplication_table(a,b)) == expected


