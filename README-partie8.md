
## test 1 - contacter serveur en HTTPS en faisant confiance à Root Lorne.

on vérifie que le certificat présenté par le serveur http est valide jusqu'à Root Lorne.

Avec verify=ROOT_CA_PATH, requests demande à OpenSSL de vérifier :
  que le certificat du serveur est signé par le certificat intermédiaire ;
  que le certificat intermédiaire est signé par Root Lorne ;
  que Root Lorne correspond bien au certificat contenu dans certs/root-ca-lorne.pem ;
  que le certificat du serveur est encore valide à la date actuelle ;
  que le nom www.benkirya.fr figure dans le SAN du certificat ;
  que les contraintes de base du certificat sont respectées.





