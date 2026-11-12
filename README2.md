### Question 10

J'ai créé un fichier `clair.txt` contenant le message « Bonjour de WIKLACZ », puis je l'ai chiffré avec la clé publique de mon voisin à l'aide de la commande suivante :

`openssl pkeyutl -encrypt -pubin -inkey pub.benkirya.pem -in clair.txt -out cipher.bin`

Le chiffrement a réussi et j'ai obtenu un fichier `cipher.bin` de 128 octets, correspondant à la taille de la clé RSA de 1024 bits.

### Question 11
Les trois chiffrements successifs du même message produisent des fichiers différents, comme le confirment leurs empreintes SHA-256.

Ce comportement est normal : le chiffrement RSA avec le remplissage PKCS#1 v1.5 utilise des octets aléatoires pour éviter qu'un même message produise systématiquement le même résultat chiffré.