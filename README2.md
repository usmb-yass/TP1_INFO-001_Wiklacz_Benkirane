### Question 10

J'ai créé un fichier `clair.txt` contenant le message « Bonjour de WIKLACZ », puis je l'ai chiffré avec la clé publique de mon voisin à l'aide de la commande suivante :

`openssl pkeyutl -encrypt -pubin -inkey pub.benkirya.pem -in clair.txt -out cipher.bin`

Le chiffrement a réussi et j'ai obtenu un fichier `cipher.bin` de 128 octets, correspondant à la taille de la clé RSA de 1024 bits.

### Question 11
Les trois chiffrements successifs du même message produisent des fichiers différents, comme le confirment leurs empreintes SHA-256.

Ce comportement est normal : le chiffrement RSA avec le remplissage PKCS#1 v1.5 utilise des octets aléatoires pour éviter qu'un même message produise systématiquement le même résultat chiffré.

### Question 12

L'option `-showcerts` permet d'afficher tous les certificats envoyés par le serveur TLS.

J'ai constaté que le serveur transmet trois certificats : celui de l'Université Grenoble Alpes, celui de l'autorité intermédiaire GEANT TLS RSA 1 et celui de HARICA TLS RSA Root CA 2021.

### Question 13

X.509 est une norme définissant le format des certificats numériques.

Le sujet du certificat correspond à l'Université Grenoble Alpes :
- C = FR : pays, France.
- ST = Auvergne-Rhône-Alpes : région.
- L = Saint-Martin-d'Hères : localité.
- O = Université Grenoble Alpes : organisation.
- CN = *.univ-grenoble-alpes.fr : nom commun du certificat.

Le certificat a été délivré par l'autorité GEANT TLS RSA 1.

### Question 14

Le champ `s` (subject) désigne le propriétaire du certificat.

Le champ `i` (issuer) désigne l'autorité de certification qui l'a délivré et signé.

### Question 15

J'ai analysé le certificat de l'Université Grenoble Alpes avec la commande `openssl x509 -in cert0.pem -noout -text`.

Le certificat contient une **clé publique RSA de 2048 bits**, avec un exposant public de 65537.

Le certificat est signé avec l'algorithme **SHA-256 associé à RSA** (`sha256WithRSAEncryption`).

Le champ CN (Common Name) contient `*.univ-grenoble-alpes.fr`, ce qui correspond aux sous-domaines de l'université.

L'extension Subject Alternative Name (SAN) contient les noms supplémentaires pour lesquels le certificat est valide :
- `*.univ-grenoble-alpes.fr`
- `univ-grenoble-alpes.fr`

Le certificat est valide du 20 octobre 2026 au 7 mai 2027, soit environ **199 jours**.

Enfin, le lien vers le fichier `.crl` permet de consulter la liste des certificats révoqués par l'autorité de certification, afin de vérifier qu'un certificat n'a pas été invalidé avant sa date d'expiration.

### Question 16

Le certificat de l'Université Grenoble Alpes a été signé par l'autorité de certification intermédiaire **GEANT TLS RSA 1**.

La signature est calculée à partir de l'empreinte SHA-256 des données du certificat, puis en utilisant la clé privée RSA de l'autorité de certification.

La formule simplifiée est :

`S = H(M)^d mod n`

Avec :
- S : la signature numérique.
- H(M) : l'empreinte SHA-256 des données à signer.
- d : l'exposant privé de l'autorité de certification.
- n : le module RSA de cette autorité.

En pratique, RSA utilise également un encodage et un remplissage normalisés avant le calcul de la signature.

La signature peut ensuite être vérifiée avec la clé publique de GEANT TLS RSA 1.

### Question 17

J'ai affiché le certificat de l'autorité ayant délivré celui de l'Université Grenoble Alpes avec la commande `openssl x509 -in cert1.pem -noout -text`.

Le sujet du certificat est `C=GR, O=Hellenic Academic and Research Institutions CA, CN=GEANT TLS RSA 1`.

Il contient une clé publique RSA de 3072 bits et utilise l'algorithme de signature SHA-256 avec RSA.

Ce certificat a été signé par l'autorité de certification HARICA TLS RSA Root CA 2021.

### Question 18

J'ai vérifié la chaîne de certification avec la commande :

`openssl verify -CAfile /etc/pki/tls/certs/ca-bundle.crt -untrusted chain.pem cert0.pem`

Le résultat `cert0.pem: OK` confirme que la chaîne peut être validée jusqu'à une autorité de confiance du système.

Chaque certificat possède les informations nécessaires à la vérification de celui du niveau inférieur, notamment la clé publique et les informations d'identification de l'autorité signataire.

Le dernier certificat envoyé par le serveur, `HARICA TLS RSA Root CA 2021`, a été signé par `Hellenic Academic and Research Institutions RootCA 2015`.

Le certificat de cette autorité racine peut être recherché dans le magasin de certificats de confiance d'AlmaLinux, notamment dans `/etc/pki/ca-trust/extracted/openssl/ca-bundle.trust.crt`.

### Question 19

J'ai extrait le certificat racine HARICA TLS RSA Root CA 2021 depuis le magasin de certificats de confiance d'AlmaLinux.

En comparant les champs `subject` et `issuer`, j'ai constaté qu'ils sont identiques. Cela signifie que l'autorité de certification est elle-même l'émettrice de son certificat.

La signature RSA est calculée selon la formule simplifiée :

`S = Enc(H(M))^d mod n`

où `H(M)` est l'empreinte des données du certificat, `Enc` représente l'encodage normalisé de la signature RSA, `d` l'exposant privé et `n` le module RSA.

Il s'agit d'un **certificat racine auto-signé**.

J'ai confirmé sa validité avec la commande `openssl verify -CAfile root-ca1.pem root-ca1.pem`, qui retourne `root-ca1.pem: OK`.

### Question 20

J'ai analysé le certificat de l'autorité racine Root Lorne avec la commande `openssl x509 -in certs/ca.cert.pem -noout -text`.

J'ai constaté que cette autorité utilise une **clé cryptographique à courbe elliptique (ECC) de 256 bits**, basée sur la courbe **prime256v1 (NIST P-256)**.

Le certificat est valide du 12 novembre 2025 au 7 novembre 2045, soit presque 20 ans.

Les champs `Subject` et `Issuer` sont identiques et désignent tous les deux `Root Lorne`. Les identifiants de clé du sujet et de l'autorité sont également identiques. Ces éléments indiquent qu'il s'agit d'un certificat racine auto-signé.

L'algorithme de signature utilisé est **ECDSA avec SHA-256** (`ecdsa-with-SHA256`).

L'extension `X509v3 Key Usage` autorise trois usages :
- **Digital Signature** : signature numérique.
- **Certificate Sign** : signature de certificats pour d'autres autorités ou serveurs.
- **CRL Sign** : signature des listes de révocation de certificats.

Enfin, l'extension `Basic Constraints` indique `CA:TRUE`, ce qui confirme que ce certificat appartient à une autorité de certification.

### Question 21

J'ai configuré le paramètre `dir` de la section `[ CA_default ]` avec la valeur `/home/etudiant/ca`.

La clé privée de mon autorité de certification intermédiaire est stockée dans le fichier `/home/etudiant/ca/private/intermediate.key.pem`.

Le certificat signé par Root Lorne est stocké dans `/home/etudiant/ca/certs/intermediate.cert.pem`.

### Question 22

J'ai choisi de générer une clé RSA de 3072 bits, protégée par un chiffrement AES-128.

Pour cela, j'ai utilisé la commande suivante :

`openssl genpkey -algorithm RSA -aes-128-cbc -out private/intermediate.key.pem -pkeyopt rsa_keygen_bits:3072`

J'ai utilisé mon identifiant universitaire comme passphrase afin de protéger la clé privée.

### Question 23

La présence d'une signature dans une demande de certificat (CSR) peut sembler incongrue puisque cette demande n'a pas encore été validée par une autorité de certification.

En réalité, cette signature est réalisée avec la clé privée correspondant à la clé publique présente dans la CSR.

Elle permet à l'autorité de certification de vérifier que le demandeur possède bien la clé privée associée à la clé publique qu'il souhaite faire certifier.

Cette signature constitue donc une preuve de possession de la clé privée, mais ne garantit pas à elle seule l'identité du demandeur.

### Question 24

Il est préférable de générer la clé privée directement sur la machine qui hébergera le serveur HTTPS, c'est-à-dire ma VM2 (`tls-serv-wiklacza`, 192.168.170.157).

Cela évite de transférer la clé privée sur le réseau et limite les risques de compromission.

J'ai donc généré la clé RSA de 2048 bits directement sur le serveur, dans le fichier `/etc/pki/tls/private/serveur_http.pem`.

Seule la demande de certificat (CSR), qui ne contient pas la clé privée, a été transmise à mon autorité de certification intermédiaire pour signature.

### Question 25

La troisième solution, qui consiste à faire confiance à l'autorité de certification racine, est la plus pertinente.

En effet, elle permet de valider automatiquement tous les certificats délivrés par les autorités intermédiaires reconnues par cette racine, sans devoir installer individuellement chaque certificat.

Cette solution facilite la gestion des certificats et permet de centraliser la confiance au niveau de Root Lorne.

Le serveur doit néanmoins transmettre les certificats intermédiaires nécessaires à la vérification de la chaîne.

### Question 26

J'ai ajouté la ligne suivante dans le fichier `/etc/hosts` de ma machine serveur :

`127.0.0.1 www.wiklacza.fr dev.wiklacza.fr`

Cette modification permet d'associer les noms de domaine présents dans mon certificat à l'adresse locale du serveur.

Le client HTTPS peut ainsi accéder au serveur en utilisant le nom `www.wiklacza.fr`, pour lequel le certificat a été délivré, plutôt que l'adresse IP `127.0.0.1`.