durée = int(input("durée en secondes :"))
heures = durée // 3600
reste = durée % 3600
minutes = reste // 60 
secondes = reste % 60
print(heures , "h", minutes,"min", secondes ,"s")