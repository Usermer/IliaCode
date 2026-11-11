# Le choix du moteur d'ILIACode

## La machine

- GPU :
- mémoire G :  15,2        Go
- cache prévu : 4 demandes de 8 192 tokens, soit 32 768 tokens
- part fixe : 1,5 Go
- N_max :       7,61   Mds
- classe de moteur retenue :

## La grille

Une ligne par candidat. N, la mémoire 2N et l'étiquette de licence se
lisent sur la page du moteur, la licence complète dans son fichier LICENSE.
D/N et HumanEval viennent du cours.

| candidat | D/N | N | mémoire 2N | tient ? | licence, étiquette | licence, fichier LICENSE | HumanEval | verdict |
|---|---|---|---|---|---|---|---|---|
| mistralai/Codestral-22B-v0.1 | non publié  | 22,2 Mds |  | non commerciale  |  |  |  | écarté, taille |
| Qwen/Qwen2.5-Coder-3B | 7 605 |  3,09 Mds | 6,18 Mds |  | recherche seule  |  |  | écarté, licence  |
| 01-ai/Yi-Coder-9B | 716 | 8,8 Mds | 17,6 Mds|  | apache-2.0 |  |  | classé 2e |
| Qwen/Qwen2.5-Coder-7B | 3 092 | 7,6 Mds  | 15,2 Mds |  | apache-2.0 |  | 53,7 | retenu |
| Qwen/Qwen2.5-Coder-1.5B | 15 260   | 1,54 Mds | 3,08 Mds |  | apache-2.0 |  |61,6  | témoin |

## La décision

- moteur retenu :Qwen/Qwen2.5-Coder-7B
- témoin : Qwen/Qwen2.5-Coder-1.5B
- pourquoi, en trois phrases : Ils sont retenus par élimination successive : la licence et la mémoire écartent des candidats, puis la qualité départage ceux qui restent

## La mesure interne

Bits par caractère du moteur retenu sur le test de la séance 2.

| bloc | bits par caractère |
|---|---|
| code |  |
| anglais |  |
| français |  |
| darija |  |
