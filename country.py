country_code = {"India":"EFHU",
                "USA":"EFUH",
                "Nepal":"EFU"}
print("The country code of India is.")
print(country_code.get("India", "Not found"))
print("The country code of USA is.")
print(country_code.get("USA", "Not found"))
print("The country code of Japan is.")
print(country_code.get("Japan", "Not found"))
