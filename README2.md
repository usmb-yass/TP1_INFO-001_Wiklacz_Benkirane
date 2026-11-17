# TP TLS — Réponses aux questions 10 à 27

### Question 10

J'ai chiffré « Bonjour de WIKLACZ » avec la clé publique de mon voisin :

`openssl pkeyutl -encrypt -pubin -inkey pub.benkirya.pem -in clair.txt -out cipher.bin`

Le fichier `cipher.bin` obtenu fait 128 octets, ce qui correspond à une clé RSA de 1024 bits.

### Question 11

Les trois fichiers chiffrés sont différents, même si le message est identique. C'est normal : le remplissage PKCS#1 v1.5 introduit de l'aléatoire lors du chiffrement.

### Question 12

L'option `-showcerts` affiche les certificats envoyés par le serveur. J'en ai récupéré trois : Université Grenoble Alpes, GEANT TLS RSA 1 et HARICA TLS RSA Root CA 2021.

### Question 13

X.509 définit le format des certificats numériques.

Le sujet du certificat est celui de l'Université Grenoble Alpes :

- `C=FR` : pays.
- `ST=Auvergne-Rhône-Alpes` : région.
- `L=Saint-Martin-d'Hères` : ville.
- `O=Université Grenoble Alpes` : organisation.
- `CN=*.univ-grenoble-alpes.fr` : nom commun.

Le certificat a été délivré par GEANT TLS RSA 1.

### Question 14

`s` signifie *subject*, le titulaire du certificat. `i` signifie *issuer*, l'autorité qui l'a signé.

### Question 15

Le certificat contient une clé publique RSA de 2048 bits et utilise SHA-256 avec RSA pour sa signature.

Son `CN` est `*.univ-grenoble-alpes.fr`. L'extension `SAN` contient `*.univ-grenoble-alpes.fr` et `univ-grenoble-alpes.fr`.

Il est valide du 20 octobre 2026 au 7 mai 2027. Le lien `.crl` permet de consulter la liste des certificats révoqués.

### Question 16

Le certificat a été signé par GEANT TLS RSA 1.

Avec RSA, la formule simplifiée est :

`S = Enc(SHA256(M))^d mod n`

`d` est l'exposant privé de la CA et `Enc` représente l'encodage de signature. La vérification s'effectue avec la clé publique de la CA.

### Question 17

Le sujet est `C=GR, O=Hellenic Academic and Research Institutions CA, CN=GEANT TLS RSA 1`.

Le certificat contient une clé publique RSA de 3072 bits et a été signé par HARICA TLS RSA Root CA 2021.

### Question 18

Les certificats successifs permettent de vérifier les signatures de la chaîne.

J'ai utilisé :

`openssl verify -CAfile /etc/pki/tls/certs/ca-bundle.crt -untrusted chain.pem cert0.pem`

Résultat : `cert0.pem: OK`.

Le dernier certificat envoyé (`cert2.pem`) est une version de HARICA TLS RSA Root CA 2021 signée par RootCA 2015. Mon système possède également une version auto-signée de HARICA 2021 dans son magasin de confiance.

### Question 19

Dans le certificat racine extrait (`root-ca1.pem`), les champs `subject` et `issuer` sont identiques. Il s'agit d'un certificat auto-signé.

La signature RSA suit le principe :

`S = Enc(H(M))^d mod n`

La vérification avec OpenSSL retourne `root-ca1.pem: OK`.

### Question 20

Root Lorne utilise une clé elliptique de 256 bits sur la courbe `prime256v1` (P-256).

Son certificat est valide du 12 novembre 2025 au 7 novembre 2045. Les champs `subject` et `issuer` sont identiques : il est auto-signé avec ECDSA et SHA-256.

Les usages autorisés sont `Digital Signature`, `Certificate Sign` et `CRL Sign`.

### Question 21

J'ai défini `dir = /home/etudiant/ca`.

La clé privée est stockée dans `private/intermediate.key.pem` et le certificat dans `certs/intermediate.cert.pem`, sous ce répertoire.

### Question 22

J'ai généré une clé RSA de 3072 bits, protégée par AES-128 :

`openssl genpkey -algorithm RSA -aes-128-cbc -out private/intermediate.key.pem -pkeyopt rsa_keygen_bits:3072`

### Question 23

La CSR contient déjà une signature alors qu'elle n'est pas encore certifiée. Cette signature prouve que le demandeur possède la clé privée correspondant à la clé publique fournie. Elle ne prouve cependant pas son identité.

### Question 24

J'ai généré la clé privée directement sur `tls-serv-wiklacza` pour éviter de la transférer.

Elle est stockée dans `/etc/pki/tls/private/serveur_http.pem`. Seule la CSR a été envoyée à ma CA.

### Question 25

Faire confiance à Root Lorne permet de valider les certificats des CA intermédiaires qu'elle a signées, puis ceux de leurs serveurs.

Cela évite d'ajouter chaque certificat séparément. Le serveur doit toutefois fournir les certificats intermédiaires nécessaires.

### Question 26

J'ai ajouté cette ligne dans `/etc/hosts` :

`127.0.0.1 www.wiklacza.fr dev.wiklacza.fr`

Elle permet d'accéder au serveur avec le nom présent dans son certificat, sans utiliser de serveur DNS.

### Question 27

J'ai développé TLS Inspector, un client HTTPS en Python utilisant `ssl` et `http.client`.

L'application permet d'inspecter les certificats, d'analyser les connexions TLS et de lancer automatiquement huit tests de sécurité. La vérification des certificats et du nom d'hôte reste activée.

#### Scénarios de tests

| Test | Objectif | Résultat attendu | Résultat obtenu |
|---|---|---|---|
| 1. Connexion HTTPS | Vérifier une connexion valide | Connexion acceptée | HTTP 200, TLS 1.3, `TLS_AES_256_GCM_SHA384` |
| 2. Routage HTTPS | Vérifier l'accès à `/admin/` | Réponse de Web2 | HTTP 200, page Web2 |
| 3. Mauvais nom d'hôte | Vérifier le contrôle du nom | Connexion refusée | `IP address mismatch` |
| 4. Autorité inconnue | Vérifier la chaîne de confiance | Connexion refusée | `unable to get local issuer certificate` |
| 5. Trafic TLS | Vérifier le chiffrement HTTP | Contenu HTTP illisible | 15 paquets capturés, sans contenu HTTP en clair |
| 6. Certificat expiré | Vérifier les dates de validité | Connexion refusée | À confirmer sur VM2 |
| 7. Certificat auto-signé | Vérifier le refus d'un certificat non reconnu | Connexion refusée | À confirmer sur VM2 |
| 8. Mauvaise autorité | Vérifier le refus d'une chaîne non fiable | Connexion refusée | À confirmer sur VM2 |

#### Vérification du chiffrement

J'ai utilisé la commande suivante pendant une requête vers `/admin/` :

`sudo tcpdump -i lo -nn -s0 -A 'tcp port 443'`

La capture a enregistré 15 paquets. Le nom du serveur est visible dans la négociation TLS, mais pas le contenu HTTP de la réponse.

La connexion utilise TLS 1.3 avec `TLS_AES_256_GCM_SHA384`.

#### Tests complémentaires

Les tests 6 à 8 utilisent des certificats temporaires pour simuler un certificat expiré, un certificat auto-signé non reconnu et un certificat signé par une autorité non fiable.

Ils permettent de vérifier que le client refuse ces connexions sans modifier les certificats de mon infrastructure.

#### Conclusion

Les cinq premiers tests ont réussi. Ils montrent que le client vérifie l'identité du serveur, contrôle la chaîne de certification et chiffre les échanges HTTP.

Les trois tests supplémentaires complètent les vérifications liées aux certificats. Leurs résultats doivent encore être relevés sur la VM2.