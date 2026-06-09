import master_list
'''
Krav:
Funktionen ska ta två parametrar: en sträng input och en lista master_list.
Funktionen ska fungera även om input är en tom sträng.
Funktionen ska inte vara case-sensitive.
Funktionen ska söka efter matchnde strängar i master_list.
Funktionen ska returnera en lista med alla element som matchar sökningen.
Funktionen ska endast inkludera element som börjar med input.

Acceptanskriterier:
Funktionen ska returnera hela mastr_list om input är tom.
Funktionen ska returnera en tom lista om det input missmatchar master_list.
Funktionen ska returnera en lista med alla relavanta element i master_list.
Funktionen ska inte vara case-sensitive
Funktionen ska endast returnera elment som börjar som input, tex "Ali" matchar "Alicia" men inte "Annalisa".
'''
#Använder string.startswith(prefix) för att jämföra input mot master_list
#string = texten som vi vill kontrollera, tex Alexander
#prefix = det vi vill att texten ska börja med, tex Ale
def autocomplete_list(input,_master_list):
    hit = []
    for item_in_master_list in _master_list: #Iterera genom alla element i master_list
        #Gör om alla tecknen i item och input till gemener.
        #Använder startswitch för att söka efter om item_in_master_list börjar sträng i input.
        if item_in_master_list.lower().startswith(input.lower()):
            hit.append(item_in_master_list)
    return hit

def test_autocomplete_list():
    assert autocomplete_list("", master_list.names) == master_list.names #Returnerar hela master_list
    assert autocomplete_list("A", master_list.names) == master_list.names #Efter alla strängar i listan börjar på A
    assert autocomplete_list("a", master_list.names) == master_list.names #Testar Case-sensitivity
    assert autocomplete_list("alE", master_list.names) == ["Alexander", "Alexandra"] #2 träffar, matchar inte Ashaley
    assert autocomplete_list("b", master_list.names) ==  [] #Ingen träff
    assert autocomplete_list("le", master_list.names) == []  #Matchar inte "Alexander"
