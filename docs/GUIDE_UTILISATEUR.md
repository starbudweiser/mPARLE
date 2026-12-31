# Guide d'utilisation de mPARLE

mPARLE traduit le texte sélectionné dans n'importe quelle appli du Mac. L'appli vit dans la barre de menus, sous une icône en forme de bulle. Elle demande macOS 26 sur un Mac Apple Silicon. Ce guide décrit la version 1.0.5.

## Installation et autorisations

1. Téléchargez le zip depuis les [releases GitHub](https://github.com/starbudweiser/mPARLE/releases), décompressez-le et placez mPARLE dans Applications.
2. Ouvrez l'appli et donnez l'autorisation de contrôler le Mac (voir ci-dessous). Elle sert à lire la sélection et à coller la traduction.
3. Pour la zone d'écran, accordez aussi l'enregistrement de l'écran à la première utilisation, puis relancez l'appli.

### Autoriser le contrôle du Mac

Avec macOS 27.3 ou plus récent, un petit panneau affiche les étapes. Cliquez sur « Ouvrir Réglages Système » : le volet « Ignorer les protections du système et des apps » s'ouvre et le panneau reste à côté.

1. Cliquez sur +, puis sur mPARLE sous « Demande récente ».
2. Choisissez « Ignorer les protections système ». « Choisir des apps » ne suffit pas : mPARLE lit la sélection dans n'importe quelle appli.
3. Validez chaque avertissement rouge, puis cliquez sur « Permettre d'ignorer les protections du système et des apps ».
4. Entrez votre mot de passe si macOS le demande.

Avant macOS 27.3, activez mPARLE dans Réglages Système > Confidentialité et sécurité > Accessibilité. Une autorisation donnée avant la mise à jour vers macOS 27.3 reste valable.

## Traduire une sélection

Sélectionnez un texte et tapez ⌥T. Une bulle apparaît près du curseur avec la langue détectée, la langue cible, le moteur et la durée.

| Bouton | Effet |
| --- | --- |
| Remplacer | Colle la traduction à la place de la sélection, dans un champ modifiable |
| Copier | Place la traduction dans le presse-papiers |
| Écouter | Lit la traduction à voix haute ; un second clic arrête |
| Meilleure qualité | Retraduit avec le moteur « qualité » |

Choisir une autre langue cible dans la bulle relance la traduction. La croix, Échap ou un clic ailleurs ferment la bulle.

Si le texte est déjà dans la langue cible, mPARLE traduit vers la langue alternative.

Quand une appli ne donne pas sa sélection directement, mPARLE envoie ⌘C, lit le texte, puis remet le presse-papiers comme avant. Remplacer fait de même avec ⌘V.

Le menu Services des applis propose aussi « Traduire avec mPARLE ». La bulle n'a alors pas de bouton Remplacer.

## Traduire une zone de l'écran

Tapez ⌥S, ou passez par le menu, puis tracez un rectangle autour du texte. Échap annule. Apple Vision lit le texte sur votre Mac et la traduction s'affiche dans la bulle. La capture temporaire est effacée après la lecture.

## Saisie rapide

⌥⇧T ouvre une fenêtre à deux colonnes. La traduction suit la frappe, après une courte pause, avec le moteur rapide. La langue source est détectée ou choisie à gauche. Le bouton central reprend la traduction comme nouveau texte, et inverse aussi les langues quand une langue source est choisie.

## Historique

Il est désactivé par défaut. Une fois activé, il garde les 300 dernières traductions dans un fichier non chiffré sur votre Mac. On l'ouvre depuis le menu, on y recopie une traduction et le bouton Effacer le vide.

## Moteurs et confidentialité

| Moteur | Où part le texte | Ce qu'il demande |
| --- | --- | --- |
| Apple (local) | Il reste sur le Mac | La paire de langues installée |
| Google | Envoyé à Google | Internet, sans clé |
| DeepL | Envoyé à DeepL | Internet et une clé API |
| Modèle local | Envoyé à l'adresse du serveur saisie | Un serveur compatible OpenAI (Ollama par exemple) et le nom du modèle |

Avec le moteur Apple, il arrive que la traduction sur le Mac soit impossible : paire de langues non installée, langue non reconnue, ou même langue en entrée et en sortie. mPARLE demande alors avant d'envoyer le texte à Google, dans la bulle comme dans la saisie rapide. « Envoyer à Google » vaut pour cette fois seulement. « Toujours » supprime la question, et vous pouvez la rétablir en désactivant « Envoyer à Google sans demander » dans les réglages. Fermer la bulle n'envoie rien. Choisir Google comme moteur dans les réglages vaut accord. Pour rester hors ligne, installez vos paires de langues (« Langues hors ligne »).

Si DeepL est le moteur « qualité » et qu'aucune clé n'est saisie, « Meilleure qualité » utilise Google sans poser la question et l'indique dans la bulle. La clé est conservée dans le Trousseau. Une clé terminée par `:fx` est envoyée au service gratuit de DeepL.

## Réglages

- Langue cible par défaut et langue alternative.
- Moteur rapide (Apple ou Google) et moteur « qualité » (DeepL, Google ou modèle local).
- Envoyer à Google sans demander, quand la traduction locale est impossible (désactivé par défaut).
- Raccourcis : cliquez sur un raccourci puis tapez la combinaison, avec au moins une touche ⌘, ⌥, ⌃ ou ⇧. Échap annule.
- Bouton Remplacer, historique, ouverture à la connexion, apparence (système, clair, sombre).
- État de l'autorisation de contrôler le Mac et téléchargement des langues hors ligne.
- Mises à jour : recherche quotidienne sur GitHub. Avec l'option activée, la nouvelle version est installée après vérification de sa signature, puis l'appli redémarre.

## Dépannage

| Message ou symptôme | Que faire |
| --- | --- |
| Aucun texte sélectionné | Sélectionnez à nouveau, ou utilisez ⌥S |
| Autorisation demandée | Voir « Autoriser le contrôle du Mac » |
| Autorisation d'enregistrement de l'écran demandée | Accordez-la, puis relancez mPARLE |
| Aucun texte lisible | Retracez un rectangle plus net autour du texte |
| Serveur de modèle local injoignable | Vérifiez que le serveur tourne, son adresse et le nom du modèle |
| Le raccourci ne répond pas | Choisissez une autre combinaison dans les réglages |

## Langues

L'interface existe en français, anglais, espagnol et italien. La traduction couvre 20 langues : allemand, anglais, arabe, chinois simplifié et traditionnel, coréen, espagnol, français, hindi, indonésien, italien, japonais, néerlandais, polonais, portugais, russe, thaï, turc, ukrainien et vietnamien.

## Licence

Licence MIT, en l'état et sans garantie. Appli inspirée de Mate Translate, sans lien avec ses auteurs. Le soutien est facultatif : [GitHub Sponsors](https://github.com/sponsors/starbudweiser).
