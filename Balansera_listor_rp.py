#########################   Balansera listor   ##############################################
# Som en del i ett större program har vi en lista som kan innehålla flera element. Men      #
# elementen kan flyttas mellan denna och en annan lista. Vi behöver ett sätt att balansera  #
# listorna, så att de har lika många element - åtminstone så nära som möjligt. Ordningen på #
# elementen är inte viktig.                                                                 #
#############################################################################################

'''
Krav:
- Funktionen ska ta emot två listor som indata.
- Funktionen ska omfördela element mellan listorna så att de innehåller lika många element som möjligt.
- Om det totala antalet element är udda ska skillnaden mellan listorna vara högst ett element.
- Ordningen på elementen behöver inte bevaras.

AK:
1 Efter att funktionen har körts ska skillnaden i antal element mellan listorna vara högst ett.
2 Funktionen ska fungera korrekt oavsett hur många element listorna innehåller.
3 Om listorna redan är balanserade ska inga förändringar göras.
4 Funktionen skall kunna ta emot 2 listor som inparametrar.
5 Funktionen ska fungera även för tomma listor.
'''

def balansera_listor(lista1, lista2):
    length1 = len(lista1)
    length2 = len(lista2)
    diff = (length2 - length1)//2 #Heltalsdivition för att antal element som behlver flyttas
    if diff  == 0: #Listorna har lika många eller nästan lika många element. listana kan vara tomma också
        print("Do nothing")
    elif diff > 0: #Lista 2 har fler element än Lista1.
        # Ta bort sista element ur lista2 *diff gånger och lägg elementen i en temporär lista
        temp_list = [lista2.pop() for _ in range(diff)]
        lista1.extend(temp_list) #Lägger till element i den kortare listan

    else: #Lista 1 har fler element än lista2
        temp_list = [lista1.pop() for _ in range(abs(diff))]  # Remove
        lista2.extend(temp_list) #Lägger till element i den kortare listan

    return lista1, lista2 #Returnera balanserade listorna


def test_balansera_listor():
    lista1 = [1,2,3,4,5,6,7,8,9,10]
    lista2 = [1,2]

    l1, l2 = balansera_listor(lista1, lista2)
    assert abs(len(l1)-len(l2)) <= 1  #AK 1, 2, 4 (Jämn antal element)

    lista1 = [1,2]
    lista2 = [1,2,3,4,5,6,7,8,9,10]
    l1, l2 = balansera_listor(lista1, lista2)
    assert abs(len(l1)-len(l2)) <= 1  #AK 1, 2, 4 (Jämn antal element)

    lista1 = [1,2,3,4,5]
    l1, l2 = balansera_listor(lista1, lista1)
    assert abs(len(l1)-len(l2)) <= 1  #AK 3 (Lika långa listor)

    lista1 = [1, 2]
    lista2 = [1, 2, 3, 4, 5]
    l1, l2 = balansera_listor(lista1, lista2)
    assert abs(len(l1)-len(l2)) <= 1  #AK 1, 2, 4 (med udda antal element)

    lista1 =[]
    l1, l2 = balansera_listor(lista1, lista1)
    assert abs(len(l1)-len(l2)) <= 1  #AK 4,5


