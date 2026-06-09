
###################  1a  #########################
#Lämpig testdata är värde under -273.15 tex -273, eller värde över eller lika med -273.15 tex 0.

###################  1b  #########################
#Degree har 2 ekvivalentklasser, värde som är mindre än -273.15, eller värde som är över eller lika med -273.15.

#################### 1c ##########################
def c_to_f(degree):
    if degree < -273.15:
        return None
    return degree * 9 / 5 + 32

def test_c_to_f():
    assert c_to_f(0) == 32 #Testa degree är över 273.15
    assert c_to_f(-274) is None #Testa degree är under -273.15
    assert c_to_f(0.0) == 31 #Simulerar ett fel

####################  2a-c ############################
'''
Krav (funktionella krav)
Funktionen ska ta emot en sträng som indata
Funktionen ska returnera ett heltal för antalet ord som finns i strängen.
Ett ord definieras som en sekvens av tecken separerade av mellanslag

Acceptanskriterier (AK):
När funktionen anropas Så ska antalet ord returneras korrekt tex "Hellow world" = 2
En tom sträng eller en sträng med enbart mellanslag ska ge resultatet 0
En sträng med ett ord skall resultatet vara 1
'''

def count_words(sentence):
    count = len(sentence.split()) #Separerar ord map mellanslag och räknar ihop antal ord i strängen.
    return count

def test_count_words():
    assert count_words("Hello world") == 2
    assert count_words("Hello") == 1
    assert count_words("") == 0
    assert count_words("    ") == 0
    assert count_words(" Make my day ") == 3

####################  3a-c  ############################
'''
Krav
- Funktionen ska ta emot en lista med tal som indata
- Funktionen ska returnera medianen som ett tal (heltal eller flyttal)
- Om listan innehåller ett udda antal element ska medianen vara det mittersta talet
- Om listan innehåller ett jämnt antal element ska medianen vara medelvärdet av de två mittersta talen

Acceptanskriterier
- Lista [1, 3, 4] ska resultatet vara 3, eftersom 3 är det mittersta talet.
- Lista [1, 2, 3, 4, 5, 6] ska resultatet vara 3.5 eftersom medianen är medelvärdet av de två mittersta talen 3 och 4-
- lista [2], ska resultatet vara 2, eftersom det enda talet som också är medianen.
'''
def find_median(values):
    index = 0
    if values:
        sorted_values = sorted(values)
        if len(values)%2 != 0: #Udda antal tal i listan
            return sorted_values[len(sorted_values)//2] #Heltals division.
        else:
            mean = (sorted_values[len(sorted_values)//2] + sorted_values[len(sorted_values)//2-1])/2
            return mean
    else:
        return None

def test_find_median():
    assert find_median([3, 5, 1, 4, 2]) == 3
    assert find_median([6, 2, 4, 3, 5, 1]) == 3.5
    assert find_median([2.2, 1.1, 3.3]) == 2.2
    assert find_median([5.5]) == 5.5
    assert find_median([-3, -10, -1]) == - 3
    assert find_median([]) is None

####################  4a-c  ############################
'''
--- A ----
Ekvivalentklasser för True:
Lista kan vara tom (anses det vara sorterad)
Lista kan vara [1,2,3,4,5] 
Lista kan vara [1,1,2,2,3]
Lista kan innehålla endast ett nummer.

Ekvivalentklasser för False:
- Lista kan vara [1,2,4,3,5] , alltså icke sorterad.

-----  B -------
Krav:
Funktionen is_sorted_ascending(numbers) ska ta emot en lista som inparameter.
Funktionen ska kontrollera om listan är sorterad i stigande ordning.
Funktionen ska jämföra varje element med efterföljande elementet i listan
Funktionen ska kunna hantera tomma listor utan att ge fel.

Acceptanskriterier:
Funktionen ska returnera True om listan är sorterad i stigande ordning.
Funktionen ska retunera True om listan har endast ett element, vilket anses som sorterad??
Funktionen ska returnera True om listan har 0 element.
Funktionen ska returnera True om varje element i listan är mindre än eller lika med nästa element .
Funktionen ska returnera False om listan inte är sorterad i stigande ordning.

Avgräsning:
Funktionen hanterar inte listor med strängar eller tecken.
'''


def is_sorted_ascending(numbers):
    if not numbers: #Hantera en tom lista
        return True
    for i in range(len(numbers)-1): #len([1,2,3,4,5]) = 5
        if numbers[i] > numbers[i+1]: #Jämför nuvarande tal mot efterföljande tal.
            return False #Retunera False om efterföljande tal är större än nuvarande tal
    return True #Om for-loopen lyckas ta sig genom alla element så är listan sorterad.

def test_is_sorted_ascending():
    assert is_sorted_ascending([1,2,3,4,5]) == True
    assert is_sorted_ascending([1,2,2,4,5]) == True
    assert is_sorted_ascending([]) == True
    assert is_sorted_ascending([1,1,1,1,1]) == True
    assert is_sorted_ascending([-4, -2, 1,2,3]) == True
    assert is_sorted_ascending([-4,2,3,- 4,5]) == True #Simulera ett fel
