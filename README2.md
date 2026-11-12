#### Question 10

J'ai créé un fichier `clair.txt` contenant le message « Bonjour de WIKLACZ », puis je l'ai chiffré avec la clé publique de mon voisin à l'aide de la commande suivante :

`openssl pkeyutl -encrypt -pubin -inkey pub.benkirya.pem -in clair.txt -out cipher.bin`

Le chiffrement a réussi et j'ai obtenu un fichier `cipher.bin` de 128 octets, correspondant à la taille de la clé RSA de 1024 bits.

#### Question 11
Les trois chiffrements successifs du même message produisent des fichiers différents, comme le confirment leurs empreintes SHA-256.

Ce comportement est normal : le chiffrement RSA avec le remplissage PKCS#1 v1.5 utilise des octets aléatoires pour éviter qu'un même message produise systématiquement le même résultat chiffré.

#### Question 12

L'option `-showcerts` permet d'afficher tous les certificats envoyés par le serveur TLS.

J'ai constaté que le serveur transmet trois certificats : celui de l'Université Grenoble Alpes, celui de l'autorité intermédiaire GEANT TLS RSA 1 et celui de HARICA TLS RSA Root CA 2021.

#### Question 13

X.509 est une norme définissant le format des certificats numériques.

Le sujet du certificat correspond à l'Université Grenoble Alpes :
- C = FR : pays, France.
- ST = Auvergne-Rhône-Alpes : région.
- L = Saint-Martin-d'Hères : localité.
- O = Université Grenoble Alpes : organisation.
- CN = *.univ-grenoble-alpes.fr : nom commun du certificat.

Le certificat a été délivré par l'autorité GEANT TLS RSA 1.

#### Question 14

Le champ `s` (subject) désigne le propriétaire du certificat.

Le champ `i` (issuer) désigne l'autorité de certification qui l'a délivré et signé.