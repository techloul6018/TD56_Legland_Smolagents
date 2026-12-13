# Guide – faire le TD 5&6 (smolagents) pas à pas

Le TD a deux parties :
- **Partie 1** : faire tourner des agents smolagents (notebook `TD56_smolagents.ipynb`). Rien à rendre, mais c'est la pratique qui prépare la partie 2.
- **Partie 2 (obligatoire, notée)** : le cours Hugging Face *AI Agents*, **Unit 1**, pour obtenir le **certificat « Fundamentals »**, à déposer sur Moodle **dans les 2 jours** qui suivent la séance.

Durée totale : environ 20 min pour la partie 1 (hors lecture), 1 h 30 à 3 h pour la partie 2.

💡 La partie 1 n'a **pas de rendu**, et la partie 2 (la seule notée) ne demande **aucun crédit d'inférence** : ce sont des lectures et des quiz.

---

## 0. Prérequis (5 min)
- Un compte Google (pour Colab).
- Un compte Hugging Face : <https://huggingface.co/join> (le même servira pour le certificat).
- **Un GPU T4 Colab (gratuit)** pour le backend par défaut du notebook. Les deux options :
  - `BACKEND = "local"` (**défaut, gratuit**) : le modèle `Qwen/Qwen3-4B-Instruct-2507` tourne sur le GPU de Colab, sans aucun crédit.
  - `BACKEND = "hf"` : le modèle tourne chez un fournisseur via Hugging Face. C'est plus rapide et plus fort (`openai/gpt-oss-120b`), mais **payant** : il faut des crédits *Inference Providers*, sinon erreur `402`.

## 1. Créer le token Hugging Face (2 min)
1. Va sur <https://huggingface.co/settings/tokens> puis **+ Create new token**.
2. Type **Fine-grained**, donne-lui un nom (par ex. `td56-colab`).
3. Coche **« Make calls to Inference Providers »** (section *Inference*). C'est la seule permission nécessaire. (Avec le backend `"local"`, le token sert seulement à télécharger le modèle.)
4. **Create token**, puis copie la valeur (`hf_...`). Elle n'est affichée qu'une fois.

⚠️ Ne colle **jamais** le token dans une cellule de code ni dans un fichier poussé sur GitHub : le dépôt est public.

## 2. Ouvrir le notebook, activer le GPU, donner le token (3 min)
1. Ouvre le notebook : <https://colab.research.google.com/github/techloul6018/TD56_Legland_Smolagents/blob/main/TD56_smolagents.ipynb>
   (rouvre toujours ce lien : une copie enregistrée dans ton Drive ne reçoit pas les corrections).
2. **Exécution → Modifier le type d'exécution → GPU T4 → Enregistrer**, avant d'exécuter la première cellule.
3. Barre de gauche, icône **🔑 Secrets**, puis **+ Ajouter un secret** :
   - Nom : `HF_TOKEN`
   - Valeur : ton token `hf_...`
   - Active le bouton **« Accès au notebook »**.
4. *Exécution → Tout exécuter* fonctionne, mais lis plutôt cellule par cellule.

## 3. Ce que tu dois voir, cellule par cellule

| Section | Résultat attendu |
|---|---|
| Version Python | `3.12...` (≥ 3.8) |
| `%pip install` | Installation silencieuse, environ 30 s |
| Token | `Authenticated on Hugging Face as: <ton pseudo>`. S'il demande le token dans un champ, c'est que le secret n'est pas accessible (voir § 5). |
| Choix du modèle | Backend `"local"` : téléchargement d'environ 8 Go la première fois (1 à 3 min), puis `Qwen/Qwen3-4B-Instruct-2507 loaded on Tesla T4 in float16`. Backend `"hf"` : liste des fournisseurs qui servent le modèle. |
| **Step 6** – premier agent | Avec le modèle local, chaque step prend 10 à 30 s. **Step 1** : une *Thought* (« I need to find the capital of France… »), du code qui appelle `web_search(...)`, puis l'*Observation* (résultats Wikipedia, Britannica…). **Step 2** : `final_answer("Paris")`. Sous chaque step : durée et tokens entrée/sortie. |
| `show_run(agent)` | Le même déroulé relu depuis la mémoire de l'agent, avec le total de tokens. Note-le : c'est l'argument « un agent coûte cher pour une question simple ». |
| **Example 1** | 3 phrases sur Paul Bocuse, après 1 ou 2 recherches |
| **Example 2** – multi-agent | `visualize()` affiche l'arbre *manager → web_search_agent → outils*. Pendant le run, le code du manager appelle `web_search_agent(task="...")` : c'est la délégation. Résultat : 5 points sur les tendances IA, avec des URL. C'est la cellule la plus longue (plusieurs minutes avec le modèle local). Un modèle 4B peut s'y reprendre à plusieurs fois, voire atteindre *max steps* : c'est normal, regarde dans `show_run` comment il se corrige. |
| **Bonus** – `@tool` | Les deux `print` affichent l'heure de Paris et une erreur pour `Mars/Olympus`, **sans appeler le LLM**. Puis l'agent répond pour Tokyo en appelant ton outil. |

## 4. Choisir le backend (et pourquoi `InferenceClientModel()` du PDF échoue)
- **`InferenceClientModel()` sans argument** (le code du PDF) utilise le modèle par défaut de smolagents, `Qwen/Qwen3-Next-80B-A3B-Thinking`, que **plus aucun fournisseur ne sert**. Résultat : erreur `400 … model_not_supported`, même avec un bon token. Les modèles du PDF (`Qwen2.5-Coder-1.5B/32B-Instruct`) sont dans le même cas.
- **Avec un modèle servi** (`openai/gpt-oss-120b`), la requête passe, mais elle est **facturée**. Un compte sans crédits reçoit `402 Payment Required … Purchase pre-paid credits`. Pour l'utiliser, achète quelques crédits (<https://huggingface.co/settings/billing>) ou prends PRO, puis mets `BACKEND = "hf"`.
- **Sinon, `BACKEND = "local"` (défaut)** : gratuit, sur le GPU de Colab. Il est plus lent et moins fiable qu'un gros modèle, mais montre exactement les mêmes mécanismes d'agent. C'est suffisant pour le TD.
- Le modèle est créé **une seule fois** (variable `model`) et partagé par tous les agents. Ne relance pas la cellule de chargement sans redémarrer la session, sinon le GPU se remplit.

## 5. Dépannage

| Erreur | Cause | Solution |
|---|---|---|
| Le notebook demande le token dans un champ | Secret absent, mal nommé ou sans « Accès au notebook » | Vérifie le nom exact `HF_TOKEN` et le bouton d'accès, ou colle le token dans le champ (il reste masqué) |
| `401 Unauthorized` | Le token n'a pas la permission *Inference Providers* | Recrée un token en cochant la bonne case (§ 1) |
| `402 Payment Required` … *Purchase pre-paid credits* (ou *exceeded your monthly included credits*) | Backend `"hf"` sans crédits *Inference Providers*. **Ce n'est pas le token.** | `BACKEND = "local"` (gratuit), ou achète des crédits / PRO (§ 4) |
| `AssertionError: No GPU …` | Session sans GPU | *Exécution → Modifier le type d'exécution → GPU T4*, puis relance depuis le début |
| `CUDA out of memory` | Modèle chargé deux fois (cellule de chargement relancée) | *Exécution → Redémarrer la session*, puis relance depuis le début |
| Pas de GPU disponible / quota GPU Colab atteint | Le GPU gratuit de Colab est limité dans le temps | Réessaie plus tard, ou utilise le backend `"hf"` avec des crédits |
| `400 Bad request` … *The requested model '…' is not supported by any provider you have enabled* (`model_not_supported`) | **Ce n'est pas le token** (sinon ce serait une 401). Le routeur HF ne trouve aucun fournisseur qui sert ce modèle. C'est le cas du modèle par défaut de smolagents (`InferenceClientModel()` → `Qwen/Qwen3-Next-80B-A3B-Thinking`) et de ceux du PDF (`Qwen2.5-Coder-1.5B/32B-Instruct`), qui ne sont plus servis (vérifié le 13/12/2026). | Utilise un modèle servi via `HF_MODEL_ID` (le notebook utilise `openai/gpt-oss-120b` et affiche ses fournisseurs), ou le backend `"local"`. Si la liste n'est pas vide mais que l'erreur persiste, active l'un des fournisseurs listés sur <https://huggingface.co/settings/inference-providers>. |
| `No results found!` ou erreur de recherche | DuckDuckGo limite les requêtes automatiques | Relance un peu plus tard, ou `WebSearchTool(engine="bing")` |
| *Reached max steps* | L'agent n'a pas conclu dans le nombre d'étapes prévu (fréquent avec les petits modèles) | Formule une tâche plus précise, augmente `max_steps`, ou prends un modèle plus gros |

## 6. Partie 2 – le certificat (obligatoire)
1. Va sur <https://huggingface.co/learn/agents-course/unit0/introduction> et inscris-toi au cours avec **ton** compte HF. L'Unit 0 explique l'organisation et le certificat.
2. Suis l'**Unit 1** dans l'ordre : agent, LLM, messages et tokens spéciaux, outils, cycle *Thought → Action → Observation*, premier agent smolagents.
   - Le notebook de la partie 1 t'a déjà fait pratiquer tout ça.
   - L'outil `get_current_time_in_timezone` du bonus est celui du cours.
3. Passe les **quiz**, puis le **quiz final de l'Unit 1** (il faut un score élevé, de l'ordre de 80 %). Tu peux le repasser.
4. Récupère le **certificat « Fundamentals »** depuis le lien donné à la fin de l'Unit 1 (connexion HF, puis ton nom), et télécharge-le.
5. Dépose-le sur Moodle dans **« TD5&6-Group - TD HuggingFace 🤗 Certificate Deliverable »** avant la date limite. Tu peux aussi l'ajouter à LinkedIn.

Le second certificat (avancé) n'est **pas** demandé.

## 7. Ce qu'il faut savoir expliquer
- **Agent** : un programme où le LLM décide de l'étape suivante (quel outil, avec quels arguments, quand s'arrêter). Boucle *Thought → Action → Observation* jusqu'à `final_answer`.
- **`CodeAgent`** écrit ses actions en **Python** (plusieurs appels d'outils, boucles, variables dans un seul snippet). **`ToolCallingAgent`** produit des appels d'outils structurés en **JSON** (le format natif de *tool calling* des LLM).
- **Outil** : une fonction avec type hints et docstring (`Args:`). La docstring est ce que le LLM lit pour savoir quand et comment l'appeler.
- **Multi-agent** : le code du PDF crée `web_search_agent` mais ne le donne jamais au manager (aucune délégation). Il faut un `name`, une `description` et `managed_agents=[...]`. Avantage : chaque agent garde un contexte court et spécialisé.
- **Quand ne pas utiliser d'agent** :
  - workflow fixe et prévisible : code déterministe (fiable, rapide, gratuit) ;
  - requête variable, multi-sources : agent.
  - Un agent coûte de la latence, des tokens (tout l'historique est renvoyé à chaque step) et du non-déterminisme. Il exécute aussi du code écrit par le modèle, d'où l'intérêt d'un sandbox.

## 8. Partie optionnelle : agent réseaux sociaux
`socialMediaAgent_colab.ipynb` est la version corrigée du notebook du prof (liste des corrections en tête du notebook).
- Elle tourne sur Colab avec le même secret `HF_TOKEN` et le même choix de backend (`BACKEND = "local"` par défaut, GPU T4 requis).
- Elle fait la recherche web, rédige un post LinkedIn et un post X, puis le manager analyse le tout.
- **`DRY_RUN = True` par défaut** : les posts sont seulement affichés, rien n'est publié. Laisse-le ainsi : la publication réelle demande Chrome en local, n'a pas été testée, et l'automatisation de comptes peut enfreindre les conditions d'utilisation de LinkedIn et X.
