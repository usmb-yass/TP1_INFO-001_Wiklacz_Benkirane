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
