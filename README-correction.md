


q1 :

(e, n) -> K_PUB
d et (n) -> K_PRIV (c'est surtout d qui représente la clé privée)



q2 :
Génération/Création d'un secret/d'une clé entre 2 entités. La clé créée (généralement appelée K_session) sera la clé d'un chiffrement symétrique.




q3 :
3 infos obligatoires :
- sujet ou sujets alternatifs -> noms de domaine de l'entité détentrice du certificat
- la clé publique de l'entité
- signature d'une autorité de certification

informations moins importantes :
- date de validité
- algorithme utilisé pour la signature
- type (algo) de K_PUB






q4 :
1 - Alice envoie son certif à Bob.
2 - Bob vérifie le certificat d'Alice :
  - vérification nom saisi dans l'URL est présent dans les sujets du certificat
  - Bob vérifie la signature en utilisant K_PUB_ca1
  - Bob vérifie le certificat de ca1 en utilisant K_PUB_ROOT_CA (K_PUB_ROOT_CA est présent directement dans l'OS de Bob)

  certificat de ca1 :
    - Soit il le demande à ca1 (rarement fait)
    - généralement, lorsque Alice envoie son certificat, le fichier envoyé contient le certificat de ca1 et le certificat d'Alice.

3 - Echange Diffie-Hellman
4 - Alice signe l'échange Diffie-Hellman avec sa K_PRIV_ALICE et envoie la signature à Bob.
5 - Bob vérifie la signature en utilisant la K_PUB_ALICE présente dans le certificat d'Alice.




q7 base 64. Quel est l’avantage de cet encodage ?

facilite transfert de clé et compatibilité entre différents systèmes (big endian, little endian).





q8 : pour facilement la partager sans envoyer la clé publique.



q9 : clé publique






q10 :
"Bonjour de X" <-- utilisation de K_PUB pour chiffrer

C'est le padding ajouté qui fait que chaque cipher est différent :
Ajout de padding :
  -> "bourrage"
    "[bits aléatoires]Bonjour de X" <--- c'est tout ça qui est chiffré
      -> taille des bits adaptés pour permettre le chiffrement + ajout d'aléatoire





q11 :
On utilise des CA intermédiaires pour diluer le risque, si la Root CA (CA racine) se fait compromise, il faudrait désactiver tous les certificats, de plus les certificats racines sont intégrés aux OS donc rien ne garanti qu'ils seront mis à jour en cas de problème.


- depth 2 : HARICA TLS ROOT CA 2021 -> certificat de l'autorité de certification racine -> intégré à l'OS, c'est un certificat auto-signé -> normalement, vu en cours, c'est un certificat auto-signé. dans la capture, on voit que ce certificat a été signé par la CA de 2015.
- depth 1 : GEANT TLS RSA 1 -> certificat de l'autorité de certification intermédiaire
- depth 0 : *.univ-grenoble-alpes.fr -> certificat du serveur


Un ancien client qui n'a pas été mis à jour ne connait pas la K_PUB de ROOT CA 2021, il ne connait que la K_PUB de ROOT CA 2015.
Ainsi, pour une machine non mise à jour, il y a une étape de validation en plus :
validation de ROOT CA 2021 par ROOT CA 2015
Mais on s'assure ainsi que les nouveaux certificats sont validés par des machines "anciennes" et "récentes".






