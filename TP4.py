import pandas as pd
import random

rand = random.randint(-10, 10)

w = rand;
b = rand;

df = pd.read_csv("donnevrai.csv", header = None, names=["vitesse", "danger"])
dataFrame1MonJeuDeDonneeDentrainement = pd.DataFrame(df);

vitesse = dataFrame1MonJeuDeDonneeDentrainement["vitesse"]
danger = dataFrame1MonJeuDeDonneeDentrainement["danger"].map({"safe": 0, "danger": 1}) 

#print(vitesse[:5], danger[:5]);

print(dataFrame1MonJeuDeDonneeDentrainement["danger"] .tolist())