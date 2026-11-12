## TP1 - Chiffrement TSL

Auteurs :
- Wiklacz Alain
- Benkirane Yassine


#### Question 1
###### Soit un message M dont on souhaite assurer la confidentialité, rappeler le calcul réalisé pour chiffrer ce message en utilisant RSA. On notera C le message chiffré. Votre calcul doit faire intervenir les paramètres trouvés à la question 1. Rappeler comment l’opération inverse (déchiffrement) est réalisée.

CHiffrement avec RSA :
- C = M<sup>e</sup> (mod n)
e étant l'exposant public

Déchiffrement :
- M=C<sup>d</sup> (mod n)
d étant l'exposant privé


#### Question 2
###### Rappeler le rôle de la méthode Diffie-Hellman

La méthode Diffie-Hellman permet de définir une clé commune à partir de 2 nombres aléatoires sans que quiconque ne puisse retrouver cette clé commune, même en interceptant l'ensemble des échanges des nombres aléatoires précédemment définis.


#### Question 3
###### Donner 4 informations importantes contenues dans un certificat.

Il y a la signature du certificat, la clé RSA publique, les informations de l'autorité de certification (CA) ainsi que l'organisme ou entreprise et ses noms de domaines auquel le certificat est fourni.


#### Question 4
###### Lorsque Bob se connecte en https au site www.alice.com, indiquer, en les détaillant un minimum, toutes les étapes pour l’authentification du site de Alice. On considère que le certificat d’Alice a été délivré par ca1 et que le certificat de ca1 a été délivré par root-ca.

- Le navigateur vérifie que www.alice.com est bien un des noms présent dans les noms de sujets alternatifs du certificat.
- Puis, il calcule le hash des informations du certificat sans la signature : h = hash(infos_certif)
- Il récupère ensuite la clé publique de la CA (K_PUB_CA) qui a signé le certificat donc de ca1.
- Le navigateur calcule ensuite h' = D_K_PUB_CA(s) avec s la signature présente dans le certificat.

### Question 5
Le module n possède une longueur de 1024 bits.

- Chiffrement RSA : C = M^e mod n
- Déchiffrement RSA : M = C^d mod n

L'exposant public e vaut 65537. Il est facile à connaître, mais cela ne pose aucun problème puisque la sécurité RSA repose sur la confidentialité de la clé privée.

### Question 6
Chiffrer une clé publique n'a aucun intérêt puisqu'elle est destinée à être partagée. En revanche, chiffrer la clé privée permet de la protéger contre une utilisation non autorisée.

### Question 7
La clé publique utilise le format PEM, qui contient des données DER encodées en Base64. Cet encodage permet de stocker et de transmettre facilement la clé sous forme de texte ASCII.

### Question 8
On retrouve bien le module n et l'exposant public e. La clé privée n'est pas présente. Disposer d'un fichier contenant uniquement la clé publique permet de la partager sans risquer de divulguer la clé privée.

### Question 9
Pour chiffrer un message confidentiel destiné à une personne, on utilise la clé publique de cette personne. Seule sa clé privée permet de déchiffrer le message.


###### En utilisant wget ou curl et les informations que vous a communiquées votre voisin, récupérer sa clé publique.
Pour récupérer la clé et la sauvegarder dans un fichier :
curl -O http://192.168.170.55/pub.wiklacza.pem
