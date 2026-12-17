panier = 80

if panier < 50:
    frais_livraison = 5
    prix_final = panier + frais_livraison
else:
    prix_final = panier

print(prix_final) 
