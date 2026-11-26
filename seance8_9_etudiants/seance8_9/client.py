import json
import os
import re
import urllib.request
from pathlib import Path

ADRESSE = "http://127.0.0.1:8000"
FIN = 151645
LEXIQUE = set(Path(__file__).with_name("lexique.txt").read_text(encoding="utf-8").split())


def lire_reglages(chemin="../seance7/reglages.json"):
    with open(chemin, encoding="utf-8") as fichier:
        return json.load(fichier)


def plier(mot):
    return mot


def canonicaliser(texte):
    return texte


def demander(texte, type_demande, modele="moteur", n_max=400):
    reglage = lire_reglages()[type_demande]
    #parce que la requete est envoyer au moteur etle moteur peut contenir plusieurs modeles, on doit donc specifier le modele a utiliser
    corps = {"model": modele,
    "messages": [{"role": "user", "content": canonicaliser(texte)}],
    "max_tokens": n_max,
    "temperature": reglage["temperature"],
    "top_p": reglage["p_noyau"],
    #
    "seed": 0,
    #STOP TOKEN IDS pour que quand le moteur veut terminer il ecris FIN nn pas .
    "stop_token_ids": [FIN]}
    requete = urllib.request.Request(
        #le formulaire v1/chat/completions est celui qui est utilisé pour les chat completions, c'est le formulaire qui est utilisé pour les chat completions
        #v1/completions est le formulaire qui est utilisé juste pour les completons et au lieu de message il donne prompt
    ADRESSE + "/v1/chat/completions", data=json.dumps(corps).encode("utf-8"),
    headers={"Content-Type": "application/json",
    "Authorization": "Bearer " + os.environ["CLE_ILIACODE"]})


    #url open est une fonction qui permet d'ouvrir une url et de lire le contenu de la page web, ici on l'utilise pour envoyer la requete au moteur et recuperer la reponse
    #300 SECONDES pour le timeout, c'est le temps maximum que l'on attend pour recevoir une reponse du moteur, si le moteur ne repond pas dans ce delai, on a une erreur
    with urllib.request.urlopen(requete, timeout=300) as reponse:
        #reponse: la reponse du serveur
        #la forme de reponse est un dictionnaire qui contient plusieurs informations, dont le contenu de la reponse du moteur
        #template de reponse:
        '''
        {
            "id": "chatcmpl-7aW8J8J8J8J8J8J8J8J8J8J8J8J8",
            "object": "chat.completion",
            "created": 1677652280,
            "model": "moteur",
            "choices": [
                {
                    "index": 0,
                    "message": {
                        "role": "assistant",
                        "content": "Bonjour ! Comment puis-je vous aider aujourd'hui ?"
                    },
                    "finish_reason": "stop" #stop signifie que le moteur a terminé sa reponse, ici on peut donc recuperer le contenu de la reponse du moteur
                    #ou bien length signifie que le moteur a atteint la limite de tokens, ici on ne peut pas recuperer le contenu de la reponse du moteur
                }
            ]
        }
        '''





        #choices: est une liste de choix que le moteur peut renvoyer, ici on prend le premier choix, c'est celui qui est le plus probable
        choix = json.loads(reponse.read())["choices"][0]
    return choix["message"]["content"], choix["finish_reason"] == "stop"
