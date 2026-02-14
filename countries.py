import random

countries_data = [
    # [Country, Continent, Language, Area (km2), Population, Capital, Currency, Calling Code]
    ["Afghanistan", "Asia", "Pashto/Dari", 652230, 42200000, "Kabul", "Afghani", "+93"],
    ["Argentina", "South America", "Spanish", 2780400, 46200000, "Buenos Aires", "Argentine Peso", "+54"],
    ["Australia", "Oceania", "English", 7692024, 26000000, "Canberra", "Australian Dollar", "+61"],
    ["Brazil", "South America", "Portuguese", 8515767, 215300000, "Brasília", "Real", "+55"],
    ["Canada", "North America", "English/French", 9984670, 38900000, "Ottawa", "Canadian Dollar", "+1"],
    ["China", "Asia", "Mandarin", 9596961, 1412000000, "Beijing", "Renminbi", "+86"],
    ["Egypt", "Africa", "Arabic", 1002450, 110000000, "Cairo", "Egyptian Pound", "+20"],
    ["France", "Europe", "French", 551695, 68000000, "Paris", "Euro", "+33"],
    ["Germany", "Europe", "German", 357022, 83200000, "Berlin", "Euro", "+49"],
    ["India", "Asia", "Hindi/English", 3287263, 1408000000, "New Delhi", "Indian Rupee", "+91"],
    ["Japan", "Asia", "Japanese", 377975, 125700000, "Tokyo", "Yen", "+81"],
    ["Kenya", "Africa", "Swahili/English", 580367, 54000000, "Nairobi", "Kenyan Shilling", "+254"],
    ["Mexico", "North America", "Spanish", 1964375, 127500000, "Mexico City", "Mexican Peso", "+52"],
    ["Nigeria", "Africa", "English", 923768, 218500000, "Abuja", "Naira", "+234"],
    ["South Africa", "Africa", "Zulu/Xhosa/Afrikaans/English", 1221037, 59800000, "Pretoria", "Rand", "+27"],
    ["United Kingdom", "Europe", "English", 242495, 67300000, "London", "Pound Sterling", "+44"],
    ["United States", "North America", "English", 9833517, 333000000, "Washington, D.C.", "US Dollar", "+1"]
]

def continent_tip():
    print([countries_data[chosen_country][1]])

def first_letter_tip():
    print([countries_data[chosen_country][0][0]])

def language_tip():
    print([countries_data[chosen_country][2]])

def area_tip():
    print([countries_data[chosen_country][3]])

def area_tip():
    print([countries_data[chosen_country][3]])

def population_tip():
    print([countries_data[chosen_country][4]])

def capital_tip():
    print([countries_data[chosen_country][5]])

def currency_tip():
    print([countries_data[chosen_country][6]])

def calling_code_tip():
    print([countries_data[chosen_country][7]])

print("Hello! Welcome to my country guessing game")
print("You start with 1100 points and every tip has a cost:")
print("Choose what you want to see:")
print(""""
      1. First letter in name - 200
      2. Continent - 100
      3. Language - 100
      4. Area (km2) - 50
      5. Population - 50
      6. Capital - 500
      7. Currency - 49
      8. Calling code - 50
      9. I want to guess! - Free
""")

chosen_country = random.randint(0, (len(countries_data)-1))
points = 1100
is_correct = False

while is_correct == False:

    tip_number = input("Type your number of choice: ")

    if tip_number == "1":
        points = points - 200
        first_letter_tip()

    if tip_number == "2":
        points = points - 100
        continent_tip()

    if tip_number == "3":
        points = points - 100
        language_tip()

    if tip_number == "4":
        points = points - 50
        area_tip()

    if tip_number == "5":
        points = points - 50
        population_tip()

    if tip_number == "6":
        points = points - 500
        capital_tip()

    if tip_number == "7":
        points = points - 49
        currency_tip()

    if tip_number == "8":
        points = points - 50
        calling_code_tip()

    if tip_number == "9":
        guess = input("Guess the country name: ")
       # print(guess)
       # print(countries_data[chosen_country][0])
        if guess == countries_data[chosen_country][0]:
            is_correct = True
            print("Congratulations! You won!")
            print("You scored", points, "points")
    else: is_correct = False