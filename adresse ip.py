adresses_ip=["192.168.0.1","10.0.0.1","172.16.0.1","200.100.50.1","169.254.0.1"]
print("la premiere adresse dans la liste est",adresses_ip[0])
print("la derniere adresse dans la liste est",adresses_ip[-1])
print("la troisieme adresse dans la liste est",adresses_ip[2])
adresses_ip.append("172.31.0.1")
print ("le nouveau tableau avec la nouvelle valeur est",adresses_ip)
adresses_ip.remove("200.100.50.1")
print ("le nouveau tableau en supprimant la valeur 200.100.50.1 est",adresses_ip)
l=len(adresses_ip)
print("le nombre d adresses restants apres modifications est",l)
est_dans_ma_liste="192.168.0.1" in adresses_ip
print(est_dans_ma_liste)

def classe(adresse):
    if adresse.startswith("192."):
        return "classe C"
    if adresse.startswith("10."):
        return "classe A"
    if adresse.startswith("172."):
        return "classe B"
    if adresse.startswith("200."):
        return "adresse ip publique"
    if adresse.startswith("169."):
        return "adresse ip de lien local (APIPA) "
    else:
        return "adresse ip introuvable"

print("la classe de l adresse ip 10.0.0.1 est",classe("10.0.0.1"))
adresses_ip.sort()
print("la liste par ordre croissant est",adresses_ip)
dans_c=True
for i in adresses_ip:
    if classe(i) != "classe C":
        dans_c=False
        break

if dans_c:
    print("les adresses de la liste appartiennent tous a la classe c")
else:
    print("les adresses de la liste n'appartiennent pas tous a la classe c")

compt=0
for i in adresses_ip:
    if classe(i) == "adresse ip publique":
        compt=compt+1
print("le nombre des adresses ip publiques dans la liste est",compt)