prix = 100
if prix >= 500:
    remise = prix / 100 * 20
    prix_final = prix - remise
elif prix >= 300:
    remise = prix / 100 * 10
    prix_final = prix - remise 
else: 
    prix_final = prix 
print(prix_final)
