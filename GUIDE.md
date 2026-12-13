# Guide – faire le TD 5&6 (smolagents) pas à pas

Le TD a deux parties :
- **Partie 1** : faire tourner des agents smolagents (notebook `TD56_smolagents.ipynb`). Rien à rendre, mais c'est la pratique qui prépare la partie 2.
- **Partie 2 (obligatoire, notée)** : le cours Hugging Face *AI Agents*, **Unit 1**, pour obtenir le **certificat « Fundamentals »**, à déposer sur Moodle **dans les 2 jours** qui suivent la séance.

Durée totale : environ 10 min pour la partie 1 (hors lecture), 1 h 30 à 3 h pour la partie 2.

---

## 0. Prérequis (5 min)
- Un compte Google (pour Colab).
- Un compte Hugging Face : <https://huggingface.co/join> (le même servira pour le certificat).
- **Pas besoin de GPU** : le modèle tourne sur les serveurs Hugging Face. Le runtime CPU de Colab suffit.

## 1. Créer le token Hugging Face (2 min)
1. Va sur <https://huggingface.co/settings/tokens> puis **+ Create new token**.
2. Type **Fine-grained**, donne-lui un nom (par ex. `td56-colab`).
3. Coche **« Make calls to Inference Providers »** (section *Inference*). C'est la seule permission nécessaire.
4. **Create token**, puis copie la valeur (`hf_...`). Elle n'est affichée qu'une fois.

⚠️ Ne colle **jamais** le token dans une cellule de code ni dans un fichier poussé sur GitHub : le dépôt est public.

## 2. Ouvrir le notebook et donner le token à Colab (2 min)
1. Ouvre le notebook : <https://colab.research.google.com/github/techloul6018/TD56_Legland_Smolagents/blob/main/TD56_smolagents.ipynb>
2. Barre de gauche, icône **🔑 Secrets**, puis **+ Ajouter un secret** :
   - Nom : `HF_TOKEN`
   - Valeur : ton token `hf_...`
   - Active le bouton **« Accès au notebook »**.
3. *Exécution → Tout exécuter* fonctionne, mais lis plutôt cellule par cellule (voir § 4 sur les crédits).

## 3. Ce que tu dois voir, cellule par cellule

| Section | Résultat attendu |
|---|---|
| Version Python | `3.12...` (≥ 3.8) |
| `%pip install` | Installation silencieuse, environ 30 s |
| Token | `Authenticated on Hugging Face as: <ton pseudo>`. S'il demande le token dans un champ, c'est que le secret n'est pas accessible (voir § 5). |
| Choix du modèle | `openai/gpt-oss-120b is served by: [...]` (une dizaine de fournisseurs), puis `smolagents' default model, served by: nobody`. **Si la liste est vide, l'`assert` t'arrête avant de dépenser quoi que ce soit** : change `MODEL_ID`. |
| **Step 6** – premier agent | **Step 1** : une *Thought* (« I need to find the capital of France… »), du code qui appelle `web_search(...)`, puis l'*Observation* (résultats Wikipedia, Britannica…). **Step 2** : `final_answer("Paris")`. Sous chaque step : durée et tokens entrée/sortie. |
| `show_run(agent)` | Le même déroulé relu depuis la mémoire de l'agent, avec le total de tokens. Note-le : c'est l'argument « un agent coûte cher pour une question simple ». |
| **Example 1** | 3 phrases sur Paul Bocuse, après 1 ou 2 recherches |
| **Example 2** – multi-agent | `visualize()` affiche l'arbre *manager → web_search_agent → outils*. Pendant le run, le code du manager appelle `web_search_agent(task="...")` : c'est la délégation. Résultat : 5 points sur les tendances IA, avec des URL. C'est la cellule la plus longue (1 à 3 min) et la plus coûteuse. |
| **Bonus** – `@tool` | Les deux `print` affichent l'heure de Paris et une erreur pour `Mars/Olympus`, **sans appeler le LLM**. Puis l'agent répond pour Tokyo en appelant ton outil. |

## 4. Crédits d'inférence : à surveiller
- Chaque *step* d'agent est un appel payant à *Inference Providers*. Un compte gratuit n'a qu'un **petit crédit mensuel**. Vérifie ton solde sur <https://huggingface.co/settings/billing>.
- Le modèle utilisé (`openai/gpt-oss-120b`, réglé une seule fois dans `MODEL_ID`) est un modèle de raisonnement : il produit pas mal de tokens.
- Pour économiser, exécute **chaque cellule d'agent une seule fois**. Si tu manques de crédit, priorise *Step 6* puis *Example 2* (le multi-agent), qui sont les plus intéressants.
- Si le crédit est épuisé (`You have exceeded your monthly included credits`) :
  - mets dans `MODEL_ID` un modèle plus léger et servi (vérifie avec `live_providers("...")`), par ex. `meta-llama/Llama-3.3-70B-Instruct` ;
  - ou attends le mois suivant.

## 5. Dépannage

| Erreur | Cause | Solution |
|---|---|---|
| Le notebook demande le token dans un champ | Secret absent, mal nommé ou sans « Accès au notebook » | Vérifie le nom exact `HF_TOKEN` et le bouton d'accès, ou colle le token dans le champ (il reste masqué) |
| `401 Unauthorized` | Le token n'a pas la permission *Inference Providers* | Recrée un token en cochant la bonne case (§ 1) |
| `402` / *exceeded your monthly included credits* | Plus de crédit | Voir § 4 |
| `400 Bad request` … *The requested model '…' is not supported by any provider you have enabled* (`model_not_supported`) | **Ce n'est pas le token** (sinon ce serait une 401). Le routeur HF ne trouve aucun fournisseur qui sert ce modèle. C'est le cas du modèle par défaut de smolagents (`InferenceClientModel()` → `Qwen/Qwen3-Next-80B-A3B-Thinking`) et de ceux du PDF (`Qwen2.5-Coder-1.5B/32B-Instruct`), qui ne sont plus servis (vérifié le 13/12/2026). | Utilise un modèle servi via `MODEL_ID` (le notebook utilise `openai/gpt-oss-120b`) et vérifie-le avec `live_providers(...)`. Si la liste n'est pas vide mais que l'erreur persiste, active l'un des fournisseurs listés sur <https://huggingface.co/settings/inference-providers>. |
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
- Elle tourne sur Colab avec le même secret `HF_TOKEN`.
- Elle fait la recherche web, rédige un post LinkedIn et un post X, puis le manager analyse le tout.
- **`DRY_RUN = True` par défaut** : les posts sont seulement affichés, rien n'est publié. Laisse-le ainsi : la publication réelle demande Chrome en local, n'a pas été testée, et l'automatisation de comptes peut enfreindre les conditions d'utilisation de LinkedIn et X.
