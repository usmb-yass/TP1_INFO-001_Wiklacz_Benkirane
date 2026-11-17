## TP1 - Chiffrement TSL

Auteurs :
- Wiklacz Alain
- Benkirane Yassine


#### Question 1
###### Soit un message M dont on souhaite assurer la confidentialité, rappeler le calcul réalisé pour chiffrer ce message en utilisant RSA. On notera C le message chiffré. Votre calcul doit faire intervenir les paramètres trouvés à la question 1. Rappeler comment l’opération inverse (déchiffrement) est réalisée.

CHiffrement avec RSA :
- C = M<sup>e</sup> (mod n)
e étant l'exposant public
n le modulo

Déchiffrement :
- M = C<sup>d</sup> (mod n)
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
```
curl -O http://192.168.170.55/pub.wiklacza.pem
```


### Question 10
###### Rechercher tous les paramètres de la commande openssl pkeyutl -encrypt … pour chiffrer un message. Le message en clair sera dans un fichier nommé clair.txt. Ce fichier contiendra « Bonjour de votre_nom ». Le message chiffré devra s’appeler cipher.bin.
```
openssl pkeyutl -encrypt -pubin -inkey alain/pub.wiklacza.pem -in clair.txt -out cipher.bin
```



###### Copier un des fichiers cipher.bin généré dans le dossier /var/www/html. Indiquer à votre voisin qu’il peut télécharger le fichier.



### Question 11
###### Copier un des fichiers cipher.bin généré dans le dossier /var/www/html. Indiquer à votre voisin qu’il peut télécharger le fichier

On copie un fichier dans le serveur web.
```
sudo cp cipher.bin.3 /var/www/html/
```


On déchiffre le fichier cipher.bin en le mettant en entrée de la commande pkeyutl avec l'argument decrypt. En clé d'entrée on utilise rsa_keys.pem qui contient la clé privée.s

```
openssl pkeyutl -decrypt -inkey ../rsa_keys.pem -in cipher.bin
```


### Question 12
###### Lire dans la page de manuel de s_client le rôle de l’option -showcerts. Expliquer le rôle de cette option. Après avoir parcouru le résultat de la commande s_client, indiquer le nombre de certificats qui ont été envoyés par le serveur.

```
-showcerts
           Displays the server certificate list as sent by the server: it only consists of certificates the server has sent (in the order the  server  has
           sent them). It is not a verified chain.
```

Cette option permet d'afficher la liste des certificats envoyés par le serveurs. Ils ne sont pas vérifiés, il s'agit uniquement de la sortie brute des certificats envoyés.

Le serveur a renvoyé 3 certificats :
- Université Grenoble Alpes
- Hellenic Academic and Research Institutions CA (auto-signé)
- Hellenic Academic and Research Institutions CA (signé par Hellenic Academic and Research Institutions Cert. Authority)


### Question 13
###### Que signifie le x509 dans la commande saisie ? Quel est le sujet du certificat ? Expliquer complètement la notation utilisée dans le sujet (C=FR, ST=Auvergne…). Que signifie CN ? Quel est l’organisme qui a délivré le certificat ?


x509 permet à la commande openssl de savoir dans quel format le certificat est écrit. Le sujet du certificat est Université Grenoble Alpes.
Le sujet indique les éléments qui permettent d'identifier l'entité à qui appartient le certificat. C représente le pays, ST représente l'état ou région, L représente la ville, O représente le nom de l'organisation ou entreprise à qui appartient le certificat, et CN représente le nom du serveur principal auquel le certificat est attribué, il représente généralement le ou les noms de domaine principaux. Ici il s'agit de *.univ-grenoble-alpes.fr donc il représente tous les sous-domaines de univ-grenoble-alpes.fr.



### Question 14
###### Que représente le « s », le « i » ?

Le s représente le propriétaire du certificat et le i indique l'autorité de certification (CA) qui a émis le certificat.


### Question 15
###### On analyse le contenu du certificat de www.univ-grenoble-alpes.fr. Quelle partie d'une clé RSA, le certificat contient-il ? Quels algorithmes ont été utilisés pour signer le certificat ? Que contient l’attribut CN présent dans le « sujet » ? Quel attribut contient les autres noms de machine pour lequel le certificat peut être utilisé ? Quelle est la durée de validité du certificat ? Quel est l'utilité du lien pointant vers un fichier .crl ?

Le certificat contient le modulus et l'exposant de la clé RSA publique.

Le certificat a été signé avec ecdsa with SHA256 et sha256 With RSA Encryption.

L'attribut CN contient *.univ-grenoble-alpes.fr, il représente généralement le ou les noms de domaine principaux. Ici il s'agit de *.univ-grenoble-alpes.fr donc il représente tous les sous-domaines de univ-grenoble-alpes.fr.

C'est l'attribut X509v3 Subject Alternative Name qui contient les autres noms de machines pour lequel le certificat peut être utilisé.

Le certificat a une durée de validité de 6-7 mois.

Le fichier .crl permet de récupérer la liste des certificats révoqués par le CA.



### Question 16
###### Par qui le certificat de www.univ-grenoble-alpes.fr a-t-il été signé ? Soit E l’algorithme de chiffrement RSA, donner la formule utilisée pour calculer la signature présente dans le certificat de www.univ-grenoble-alpes.fr.

Le certificat a été signé par Hellenic Academic and Research Institutions CA.



### Question 17
###### Afficher (ou télécharger) le certificat de la CA qui a délivré le certificat de de www.univ-grenoble-alpes.fr. Relever le sujet/objet de ce certificat. Quelle est la taille de la clé publique présente dans ce certificat ? Par quelle CA ce certificat a-t-il été signé ?

###### Intermédiaire

curl -o ca-intermediaire.cer http://crt.harica.gr/HARICA-GEANT-TLS-R1.cer

openssl x509 -inform DER -in ca-intermediaire.cer -noout -text

Subject: C=GR, O=Hellenic Academic and Research Institutions CA, CN=GEANT TLS RSA 1

Public-Key: (3072 bit)

Le certificat a été signé par Hellenic Academic and Research Institutions CA, CN=GEANT TLS RSA 1

###### CA

curl -o ca.cer http://crt.harica.gr/HARICA-TLS-Root-2021-RSA.cer

Subject: C=GR, O=Hellenic Academic and Research Institutions CA, CN=HARICA TLS RSA Root CA 2021

Public-Key: (4096 bit)

L'issuer et le subject sont les même, il est auto-signé. C'est normal, il faut bien une autorité initiale donc elle doit s'auto-certifier.







##### On s’intéresse à la chaîne de certification complète.

openssl s_client -connect www.univ-grenoble-alpes.fr:443 \
  -servername www.univ-grenoble-alpes.fr -showcerts </dev/null 2>/dev/null \
  | awk '/-----BEGIN CERTIFICATE-----/{n++} n>0{print > ("cert" n ".pem")}'

for f in cert*.pem; do
    echo "===== $f ====="
    openssl x509 -in "$f" -noout -subject -issuer
done




### Question 18
###### Pour chaque certificat de niveau n, vérifier rapidement qu’il contient les informations nécessaires pour valider le certificat de niveau n-1. On s’intéresse au certificat de dernier niveau (lorsque j’ai effectué la manipulation, il s’agissait du niveau n2). Quel certificat permet de valider ce certificat ? Où se trouve-t-il ?

===== cert1.pem =====
subject=C=FR, ST=Auvergne-Rhône-Alpes, L=Saint-Martin-d'Hères, O=Université Grenoble Alpes, CN=*.univ-grenoble-alpes.fr
issuer=C=GR, O=Hellenic Academic and Research Institutions CA, CN=GEANT TLS RSA 1
===== cert2.pem =====
subject=C=GR, O=Hellenic Academic and Research Institutions CA, CN=GEANT TLS RSA 1
issuer=C=GR, O=Hellenic Academic and Research Institutions CA, CN=HARICA TLS RSA Root CA 2021
===== cert3.pem =====
subject=C=GR, O=Hellenic Academic and Research Institutions CA, CN=HARICA TLS RSA Root CA 2021
issuer=C=GR, L=Athens, O=Hellenic Academic and Research Institutions Cert. Authority, CN=Hellenic Academic and Research Institutions RootCA 2015

Le 3ème certificat est validé par un certificat qui se trouve dans le magasin de certificats de confiance du système ou du navigateur, car il s'agit de la CA racine de confiance.

openssl x509 -in cert3.pem -noout -issuer -subject






cat /etc/pki/tls/certs/ca-bundle.crt

openssl x509 -in root-ca1.pem -noout -text





### Question 19
###### Comparer les champs subject et issuer. Qu’en déduisez-vous ? Donnez la formule qui a permis de générer la signature de ce certificat ? Comment s’appelle ce type de certificat ?

Issuer: C=GR, L=Athens, O=Hellenic Academic and Research Institutions Cert. Authority, CN=Hellenic Academic and Research Institutions RootCA 2015

Subject: C=GR, L=Athens, O=Hellenic Academic and Research Institutions Cert. Authority, CN=Hellenic Academic and Research Institutions RootCA 2015

valide pendant 35 ans

Le certificat est auto-signé

SHA256^d mod n

C'est un certificat racine






### Question 20
###### Quelle est le type de clé utilisée ? Quelle est la taille de la clé ? Quelle courbe est utilisée ? Quelle est la durée de validité ? Qu’est-ce qui vous permet de dire qu’il s’agit d’un certificat « racine » ou auto-signé ? Pour quels « X509v3 Key Usage » cette autorité de certification peut-elle être utilisée ?

clé id-ecPublicKey
taille 256 bit
courbe P-256
valide 20 ans
Issuer et Subject sont les même donc certificat « racine » ou auto-signé
X509v3 Key Usage: critical
                Digital Signature, Certificate Sign, CRL Sign










### Question 21
###### Quelle valeur avez-vous mise dans le paramètre dir de la section CA_default ? Dans quel dossier et sous quel nom la clé privée de la CA devra-t-elle être stockée ? Dans quel dossier et sous quel nom le certificat de la CA devra-t-il être stocké ?

J'ai mis dir = /home/etudiant/ca

La clé privée sera dans private_key = /home/etudiant/ca/private/ sous le nom intermediate.key.pem
Le certificat de la CA sera dans certificate = /home/etudiant/ca/certs/ sous le nom intermediate.cert.pem



### Question 22
###### Relever la commande saisie pour créer la clé

// générer la clé

openssl ecparam -name prime256v1 -genkey -noout -out private/intermediate.key.pem

// chiffrer la clé avec 

openssl ec -in private/intermediate.key.pem -aes128 -out private/intermediate.key.pem






openssl req -config openssl.cnf -new -sha256 -key private/intermediate.key.pem \
-out csr/intermediate.csr.pem -subj "/C=FR/ST=Savoie/L=Chambery/O=TP Sécurité/CN=RA benkirya"




### Question 23
###### On constate que la demande de certificat contient déjà une signature. Pourquoi est-ce que la présence de cette signature peut être qualifiée d’incongru ? Rechercher sur Internet quel est l’intérêt de cette signature.

La présence de cette signature peut être qualifiée d'**incongrue** car le demandeur signe lui-même sa propre demande de certificat.

En effet, il utilise sa propre clé privée pour signer des informations qu'il fournit lui-même.

Cela peut sembler paradoxal :

- Le demandeur affirme lui-même que les informations de sa demande sont correctes.
- Sa signature ne garantit absolument pas son identité.
- N'importe qui peut créer une paire de clés et signer une demande de certificat.

**Alors pourquoi cette signature existe-t-elle ?**

Elle sert uniquement à :

1. Garantir l'intégrité du CSR (la demande n'a pas été modifiée).
2. Prouver que le demandeur possède bien la clé privée associée à la clé publique incluse dans le CSR.

**Conclusion :** cette signature est incongrue si on l'interprète comme une preuve d'identité ou de confiance. Elle n'est qu'une preuve de possession de la clé privée, pas une validation de l'identité du demandeur.








##### Demander à l’autorité de certification racine de créer un certificat pour votre autorité de certification intermédiaire :

openssl ca -config openssl.cnf -extensions v3_intermediate_ca \
-days 3650 -notext -md sha256 -in csr/benkirya.csr.pem \
-out certs/benkirya.cert.pem




##### Vérifier le contenu du certificat :
cd cert
openssl x509 -in benkirya.cert.pem -noout -text





##### Copier-coller le certificat au format PEM pour qu’il soit présent sur votre machine tls-cavotre_login. Attention à enregistrer le fichier au bon emplacement et avec le bon nom.

je l'ai mis dans ~/ca/certs







### Question 24
###### Sur quelle machine est-il pertinent de générer la clé de chiffrement asymétrique qui sera utilisée par le serveur ?

Sur la machine serveur tls-serv-benkirya car c'est elle qui doit conserver la clé privée associée.


sudo openssl req -new -key /etc/pki/tls/private/serveur_http.pem -out serveur_http.csr.pem -subj "/C=FR/ST=Rhone/L=Lyon/O=Canut benkirya inc/CN=*.benkirya.fr" -addext "subjectAltName = DNS:www.benkirya.fr, DNS:dev.benkirya.fr"





➢ http://@IP_serveur : L'URL / et toutes les URL autres que /admin/ sont servies par <b>web1</b>.
➢ http://@IP_serveur/admin/ : L'URL /admin/ et les sous URL de /admin/ sont servies par <b>web2<b>.
➢ http://@IP_serveur/picture/ : Picture web1
➢ http://@IP_serveur/admin/styles. : Styles web2



Placer la clé privée du serveur et le certificat du serveur aux emplacements adéquats. :
sudo cp /etc/pki/serveur_http.cert.pem nginx-reverse/ssl/
sudo cp /etc/pki/tls/private/serveur_http.pem nginx-reverse/ssl/


###### Vérifier en rajoutant à la commande l’option permettant d’utiliser le mode insecure de curl que, même si les certificats ne peuvent pas être vérifiés, le serveur web fonctionne correctement.
curl -k https://192.168.170.183/admin/

Ca fonctionne.





### Question 25
###### Justifier que la 3ème solution est la plus pertinente.

La troisième solution est la plus pertinente car le certificat de l'autorité racine (Root Lorne) permet de faire confiance à tous les certificats des autorités intermédiaires.

Ça permet également de valider les futurs certificats délivrés par les autorités intermédiaires sans devoir modifier les machines clientes.




###### A partir de la page de manuel (commande man) de la commande update-ca-trust et de recherches sur Internet déterminer comment ajouter un certificat racine sous Redhat.

sudo cp ~/root-ca-lorne.pem /etc/pki/ca-trust/source/anchors/
sudo update-ca-trust



### Question 26
###### Quelle modification (ligne modifiée ou ajoutée) avez-vous effectuée dans le fichier hosts ?

On ajoute ceci :
127.0.0.1    www.benkirya.fr





