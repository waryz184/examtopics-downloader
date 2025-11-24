# Exam Topics Downloader (Docker Assistant)

Ce projet permet de télécharger facilement les questions d'examen depuis le site ExamTopics (qui est payant pour l'accès complet) en utilisant un conteneur Docker automatisé.

Un script Python interactif (`run.py`) est fourni pour simplifier l'utilisation, compatible avec Windows, macOS et Linux.

## 📋 Prérequis

Avant de commencer, assurez-vous d'avoir installé les outils suivants sur votre machine :

1.  **Docker** : Nécessaire pour lancer le conteneur qui effectue le téléchargement.
    *   [Installer Docker Desktop](https://www.docker.com/products/docker-desktop/)
2.  **Python 3** : Nécessaire pour lancer le script d'automatisation.
    *   [Installer Python](https://www.python.org/downloads/)

## 🚀 Installation

1.  Clonez ce dépôt ou téléchargez les fichiers dans un dossier de votre choix.
2.  Ouvrez votre terminal (Invite de commande, PowerShell, ou Terminal).
3.  Placez-vous dans le dossier du projet :
    ```bash
    cd chemin/vers/examtopics-downloader
    ```

## 💻 Utilisation

Le script `run.py` s'occupe de tout : il lance Docker avec les bons paramètres, gère le téléchargement et récupère les fichiers pour vous.

1.  **Lancer le script** :
    ```bash
    python3 run.py
    ```
    *(ou `python run.py` selon votre installation)*

2.  **Suivre les instructions** :
    *   Le script vous demandera l'URL de la certification ou son nom.
    *   *Exemple URL* : `https://www.examtopics.com/exams/google/adwords-fundamentals/`
    *   *Exemple Nom* : `devops` (il vous demandera ensuite le fournisseur, par défaut "google").

3.  **Récupérer les fichiers** :
    *   Une fois terminé, deux fichiers seront créés dans votre dossier actuel :
        *   `[nom]_output.md` : Le fichier contenant toutes les questions et réponses.
        *   `[nom]_links.txt` : La liste des liens vers les discussions.

## ⚙️ Fonctionnement

Voici ce qui se passe en arrière-plan lorsque vous lancez le script :

1.  **Analyse** : Le script Python analyse votre entrée pour déterminer le fournisseur (ex: `google`, `cisco`) et l'examen recherché.
2.  **Docker** : Il lance un conteneur Docker officiel (`ghcr.io/thatonecodes/examtopics-downloader`) de manière isolée.
3.  **Scraping** :
    *   Le conteneur tente de récupérer les questions.
    *   **Note** : L'option `-no-cache` est activée par défaut dans ce script pour forcer la récupération des données en direct depuis le site, ignorant le cache GitHub qui peut être incomplet.
4.  **Extraction** : Une fois le travail du conteneur terminé, le script copie les fichiers générés depuis le conteneur vers votre machine hôte.
5.  **Nettoyage** : Le conteneur Docker est automatiquement supprimé pour ne pas encombrer votre système.

## 📂 Structure du Projet

*   `run.py` : Le script principal d'automatisation (Python).
*   `README.md` : Ce fichier d'aide.
*   `src/` : Contient le code source original du projet (Go) pour référence ou débogage avancé.

## ⚠️ Avertissement

Ce outil est destiné à des fins éducatives et d'archivage personnel. L'utilisation de scripts de scraping peut être contraire aux conditions d'utilisation de certains sites web. Utilisez-le de manière responsable.

---
*Basé sur le travail original de [thatonecodes](https://github.com/thatonecodes/examtopics-downloader).*
