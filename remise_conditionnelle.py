prix = 200
if prix > 300:
    remise = prix / 100 * 10
    prix_final = prix - remise
else:
    prix_final = prix

print(prix_final)
