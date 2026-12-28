article = input("Article : ")
prix = float(input("Prix : "))
quantite = int(input("Quantité : "))
remise_pourcent = float(input("Remise en % : "))

total = prix * quantite
remise = total * remise_pourcent / 100
a_payer = total - remise

print(quantite, "x", article)
print("Total :", format(total, ".2f"), "DH")
print("Remise :", format(remise, ".2f"), "DH")
print("À payer :", format(a_payer, ".2f"), "DH")