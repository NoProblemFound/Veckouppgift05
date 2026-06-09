import pytest
'''

 Vilka ekvivalensklasser har uttrycken? 
1a. x > 100 
    2 ekvivalensklasser: True när x är strikt större än 100, false när x är mindre eller lika med 100
1b. y == 42 
    2 ekvivalensklasser: True när y=42, false för övriga tal.
1c. len(text) >= 5 
    2 ekvivalensklasser: True när text är större eller lika med 5. False för 0-4
1d. z == True 
    2 ekvivalensklasser: True när z = true, false när z = false
1e. 8 < v < 16 
    True när v ligger större än 8 och mindre än 16. False  för tal mindre än 8 samt tal större än 16.
1f. w == 32 or w == 64 or w == 128 
    True för w = 32 eller w = 64 eller w = 128. False för övriga tal.
1g. if x < 5: … elif x < 10: … elif x < 15: … else …  
    Ekvivalentklasser:
    Alla tal strikt under 5
    Tal mellan 5 till 9
    Tal mellan 10 till 14
    Tal större än 15
    
'''
###########  2 #####################

def sum_list(list):
    sum = 0
    if len(list)!= 0:
        for item in list:
            sum += item
        return sum
    else:
        return None

def test_empty_list():
    expected = 3
    actual = sum_list([1,3])
    assert actual == expected #Simulera ett fel

def test_number_list():
# TODO: testa med listor som har ett, två respektive fem element.
    assert sum_list([5]) == 5
    assert sum_list([1,2]) == 3
    assert sum_list([1,2,3,4,5]) ==6 #Simulerar ett fel

#################  3a och b  ########################

def count_vowels(word):
    vowels = "aeiouyåäö" #Skapa en lista med vokaler
    sum = 0

    for char in word: #Iterera innehållet/strängen i word.
        if char.lower() in vowels: #omvandlar char till lower case och kontrollera tecknet finns med i vowels
            sum += 1
    print(sum)
    return sum

def test_no_vowels():
    assert count_vowels("qwrt") == 0
    assert count_vowels("Tt") == 0
    assert count_vowels("123 123") == 0
    assert count_vowels("") == 0
    assert count_vowels("bad") == 1
    assert count_vowels("MakE my day") == 5
    assert count_vowels("whO Are yÖU") == 6
    assert count_vowels("hello") == 3 #Simulera ett fel

######################### 4 #########################

def find_max(list):
    if list: #Kontrollera om lista innehåller något
        max = list[0] #Tilldela max med första värde i listan
        for num in list: #Iterera genom alla element i listan
            if num > max: #Om nuvarande värde är störe än max
                max = num #uppdatera max det med nya värdet.
        return max
    return None #Return None if list is empty

def test_find_max():
    assert find_max([1,2,3,4,5]) == 5
    assert find_max([1,2,5,4,3]) == 5
    assert find_max([5,2,3,4,5]) == 5
    assert find_max([1,1,1]) == 1
    assert find_max([]) == None
    assert find_max([1,2,3,4,5]) == 3 #Simulera ett fel

###########  5 ########################
def find_2nd_max(list):
    #numbers = [10, 5, 5, 10, 3]
    if list:
        max1 = max2 = list[0]
        for num in list:
            if num > max1:
                max2 = max1
                max1 = num
            elif num > max2 and num != max1:
                max2 = num
        print(max2)
        return max2
    else:
        return None

def test_find_2nd_max():
    assert find_2nd_max([1,2,3,4,5]) == 4
    assert find_2nd_max([3,2,1,3,5]) == 3
    assert find_2nd_max([1,2,2,1,1]) == 1
    assert find_2nd_max([2,2,2,2,2]) == 2
    assert find_2nd_max([]) is None
    assert find_2nd_max([1,2,3,4,5]) == 3

