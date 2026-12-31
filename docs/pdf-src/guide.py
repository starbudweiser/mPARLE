"""mPARLE, document « Guide d'utilisation » (FR | EN)."""
from socle_pdf import *

d = Doc("guide", ("Guide d'utilisation", "User guide"), "cover-guide.jpg")
d.cover(("Traduire une sélection, une zone de l'écran ou un texte saisi, choisir son moteur et régler l'appli.",
         "Translate a selection, a screen area or typed text, choose an engine and set up the app."))
d.toc(art="toc-guide.jpg")

# 1 -------------------------------------------------------------------------------------------------------------------------------
S = ("Prise en main", "Getting started")
d.opener("1", S, ("Installer mPARLE, accorder les autorisations et faire une première traduction.",
                  "Install mPARLE, grant the permissions and run a first translation."), "start.jpg", ("Démarrer", "Start"))
d.add(title(("Démarrer", "Start"), ("Première traduction", "First translation")) +
      steps([("Téléchargez le zip depuis les releases GitHub du projet, décompressez-le et placez mPARLE dans le dossier Applications.",
              "Download the zip from the project's GitHub releases, unzip it and move mPARLE to the Applications folder."),
             ("Ouvrez l'appli. Une icône en forme de bulle apparaît dans la barre de menus. Un clic ouvre le menu.",
              "Open the app. A speech bubble icon appears in the menu bar. Click it to open the menu."),
             ("Au lancement, autorisez le contrôle du Mac en suivant les étapes affichées.",
              "At launch, allow control of the Mac by following the steps on screen."),
             ("Sélectionnez du texte dans n'importe quelle appli et tapez <kbd>⌥T</kbd>. La traduction s'affiche près du curseur.",
              "Select text in any app and press <kbd>⌥T</kbd>. The translation appears next to the cursor.")]) +
      h3(("Les autorisations", "Permissions")) +
      table((["Autorisation", "À quoi elle sert"], ["Permission", "What it is for"]),
            [(["Contrôle du Mac", "Lire la sélection et coller la traduction"], ["Control of the Mac", "Read the selection and paste the translation"]),
             (["Enregistrement de l'écran", "Seulement pour la zone d'écran (<kbd>⌥S</kbd>). Relancez l'appli après l'avoir accordée."], ["Screen Recording", "Only for screen areas (<kbd>⌥S</kbd>). Relaunch the app after granting it."])]) +
      note(("mPARLE demande macOS 26 sur un Mac Apple Silicon. L'interface suit la langue du système : français, anglais, espagnol ou italien.",
            "mPARLE requires macOS 26 on an Apple Silicon Mac. The interface follows the system language: French, English, Spanish or Italian.")),
      ("Démarrer", "Start"))

# 2 -------------------------------------------------------------------------------------------------------------------------------
d.opener("2", ("Traduire la sélection", "Translate a selection"),
         ("Un raccourci, une bulle près du curseur, sans quitter votre appli.",
          "One shortcut, a bubble next to the cursor, without leaving your app."), "bubble.jpg", ("La bulle", "The bubble"), right=True)
d.add(title(("La bulle", "The bubble"), ("Lire la traduction", "Read the translation")) +
      shot("bubble", ("La bulle sur une sélection non modifiable. En haut : la langue détectée, la langue cible, le moteur et la durée.",
                      "The bubble on a read-only selection. At the top: detected language, target language, engine and time taken.")) +
      table((["Bouton", "Effet"], ["Button", "What it does"]),
            [(["Remplacer", "Colle la traduction à la place de la sélection, dans un champ modifiable"], ["Replace", "Pastes the translation over the selection, in an editable field"]),
             (["Copier", "Place la traduction dans le presse-papiers"], ["Copy", "Puts the translation on the clipboard"]),
             (["Écouter", "Lit la traduction à voix haute ; un second clic arrête"], ["Listen", "Reads the translation aloud; click again to stop"]),
             (["Meilleure qualité", "Retraduit avec le moteur « qualité » des réglages"], ["Best quality", "Translates again with the “quality” engine set in settings"])]) +
      text("La liste de la langue cible retraduit aussitôt. La bulle se ferme avec la croix, la touche <kbd>Échap</kbd> ou un clic ailleurs.",
           "Picking another target language translates again right away. Close the bubble with the cross, <kbd>Esc</kbd> or a click elsewhere."),
      ("La bulle", "The bubble"))
d.add(title(("La bulle", "The bubble"), ("Sens, presse-papiers, Services", "Direction, clipboard, Services")) +
      h3(("Le sens de la traduction", "Translation direction")) +
      text("mPARLE détecte la langue du texte et traduit vers la langue cible. Si le texte est déjà dans la langue cible, il traduit vers la langue alternative.",
           "mPARLE detects the language of the text and translates into the target language. If the text is already in the target language, it uses the alternate language.") +
      h3(("Le presse-papiers", "The clipboard")) +
      text("Certaines applis ne livrent pas leur sélection directement. mPARLE envoie alors <kbd>⌘C</kbd>, lit le texte, puis remet le presse-papiers dans son état d'avant. Le bouton Remplacer procède de même avec <kbd>⌘V</kbd>.",
           "Some apps don't expose their selection directly. mPARLE then sends <kbd>⌘C</kbd>, reads the text and puts your clipboard back as it was. The Replace button works the same way with <kbd>⌘V</kbd>.") +
      h3(("Le menu Services", "The Services menu")) +
      text("Vous pouvez aussi sélectionner un texte et choisir <b>Traduire avec mPARLE</b> dans le menu Services de l'appli. La bulle ne propose alors pas Remplacer.",
           "You can also select text and choose <b>Translate with mPARLE</b> in the app's Services menu. The bubble then has no Replace button.") +
      note(("Le bouton Remplacer peut être masqué dans les réglages.", "The Replace button can be turned off in settings.")),
      ("La bulle", "The bubble"))

# 3 -------------------------------------------------------------------------------------------------------------------------------
d.opener("3", ("Écran et saisie", "Screen and typing"),
         ("Traduire un texte que l'on ne peut pas sélectionner, ou un texte que l'on écrit.",
          "Translate text you can't select, or text you type."), "screen.jpg", ("Écran et saisie", "Screen and typing"))
d.add(title(("Zone d'écran", "Screen area"), ("Lire une image", "Read an image")) +
      steps([("Tapez <kbd>⌥S</kbd>, ou choisissez « Traduire une zone de l'écran » dans le menu.",
              "Press <kbd>⌥S</kbd>, or choose “Translate screen area” in the menu."),
             ("Tracez un rectangle autour du texte. <kbd>Échap</kbd> annule.",
              "Draw a rectangle around the text. <kbd>Esc</kbd> cancels."),
             ("Le texte est lu sur votre Mac par Apple Vision, puis traduit dans la même bulle.",
              "Apple Vision reads the text on your Mac, and the translation appears in the same bubble.")]) +
      note(("La capture est un fichier temporaire, effacé dès que le texte est lu. Les lignes d'un même paragraphe sont réunies avant la traduction.",
            "The capture is a temporary file, deleted as soon as the text is read. Lines of a paragraph are joined before translation.")) +
      text("La première fois, macOS demande l'autorisation d'enregistrement de l'écran. Accordez-la dans Réglages Système, puis relancez mPARLE.",
           "The first time, macOS asks for the Screen Recording permission. Grant it in System Settings, then relaunch mPARLE."),
      ("Zone d'écran", "Screen area"))
d.add(title(("Saisie rapide", "Quick input"), ("Écrire et traduire", "Type and translate")) +
      shot("quick", ("La fenêtre de saisie rapide, ouverte avec ⌥⇧T.", "The quick input window, opened with ⌥⇧T.")) +
      bullets([("La traduction suit la frappe, après une courte pause, avec le moteur rapide.", "The translation follows your typing, after a short pause, using the fast engine."),
               ("La langue source est détectée, ou choisie dans la liste de gauche.", "The source language is detected, or picked from the list on the left."),
               ("Le bouton central reprend la traduction comme nouveau texte. Quand une langue source est choisie, il inverse aussi les deux langues.", "The middle button turns the translation into the new source text. When a source language is picked, it also swaps the two languages."),
               ("<b>Copier</b> place la traduction dans le presse-papiers.", "<b>Copy</b> puts the translation on the clipboard.")]),
      ("Saisie rapide", "Quick input"))
d.add(title(("Historique", "History"), ("Retrouver une traduction", "Find a translation again")) +
      shot("history", ("L'historique, ouvert depuis le menu (exemples fictifs).", "The history window, opened from the menu (made-up examples)."), width="92mm") +
      text("L'historique est désactivé par défaut. Activé, il garde les 300 dernières traductions dans un fichier non chiffré sur votre Mac. <b>Effacer</b> le vide.",
           "History is off by default. When on, it keeps the last 300 translations in an unencrypted file on your Mac. <b>Clear</b> empties it."),
      ("Historique", "History"))

# 4 -------------------------------------------------------------------------------------------------------------------------------
d.opener("4", ("Moteurs et confidentialité", "Engines and privacy"),
         ("Savoir où part le texte selon le moteur utilisé.",
          "Know where your text goes with each engine."), "engines.jpg", ("Moteurs", "Engines"), right=True)
d.add(title(("Moteurs", "Engines"), ("Quatre moteurs", "Four engines")) +
      table((["Moteur", "Où part le texte", "Ce qu'il demande"], ["Engine", "Where the text goes", "What it needs"]),
            [(["Apple (local)", "Il reste sur le Mac", "La paire de langues installée"], ["Apple (local)", "It stays on your Mac", "The language pair installed"]),
             (["Google", "Envoyé à Google", "Internet, sans clé"], ["Google", "Sent to Google", "Internet, no key"]),
             (["DeepL", "Envoyé à DeepL", "Internet et une clé API"], ["DeepL", "Sent to DeepL", "Internet and an API key"]),
             (["Modèle local", "Envoyé à l'adresse du serveur saisie", "Un serveur compatible OpenAI, comme Ollama, et le nom du modèle"], ["Local model", "Sent to the server address you enter", "An OpenAI-compatible server such as Ollama, and the model name"])]) +
      note(("<b>Accord avant Google.</b> Avec le moteur Apple, si la traduction sur le Mac est impossible (paire non installée, langue non reconnue, même langue en entrée et en sortie), mPARLE demande avant d'envoyer le texte à Google. « Envoyer à Google » vaut pour cette fois, « Toujours » supprime la question (réversible dans les réglages). Fermer la bulle n'envoie rien.",
            "<b>Your agreement before Google.</b> With the Apple engine, if translating on your Mac isn't possible (pair not installed, language not recognized, same source and target language), mPARLE asks before sending the text to Google. “Send to Google” applies once, “Always” stops the question (you can undo this in settings). Closing the bubble sends nothing.")) +
      text("Choisir Google comme moteur vaut accord. Avec DeepL sans clé, le bouton « Meilleure qualité » utilise Google sans demander et l'indique. La clé est conservée dans le Trousseau. Une clé terminée par <code>:fx</code> est envoyée au service gratuit de DeepL.",
           "Choosing Google as an engine counts as your agreement. With DeepL and no key, the “Best quality” button uses Google without asking and says so. The key is stored in the Keychain. A key ending in <code>:fx</code> goes to DeepL's free service."),
      ("Moteurs", "Engines"))

# 5 -------------------------------------------------------------------------------------------------------------------------------
d.chapter("5", ("Réglages", "Settings"))
d.add(title(("Réglages", "Settings"), ("Langues, moteurs, raccourcis", "Languages, engines, shortcuts")) +
      shot("settings-top", ("Pour changer un raccourci, cliquez dessus puis tapez la combinaison, avec au moins une touche ⌘, ⌥, ⌃ ou ⇧. Échap annule.",
                            "To change a shortcut, click it and type the combination, with at least one of ⌘, ⌥, ⌃ or ⇧. Esc cancels.")),
      ("Réglages", "Settings"))
d.add(title(("Réglages", "Settings"), ("Comportement et système", "Behavior and system")) +
      shot("settings-bottom", ("Remplacement, historique, ouverture à la connexion, apparence, langues hors ligne et mises à jour.",
                               "Replacement, history, open at login, appearance, offline languages and updates."), width="112mm") +
      text("Les mises à jour sont cherchées une fois par jour sur GitHub. Avec l'option activée, la nouvelle version s'installe et l'appli redémarre, après vérification de sa signature.",
           "Updates are checked once a day on GitHub. With the option on, the new version is installed and the app restarts, after its signature is verified."),
      ("Réglages", "Settings"))

# 6 -------------------------------------------------------------------------------------------------------------------------------
d.chapter("6", ("Dépannage", "Troubleshooting"))
d.add(title(("Dépannage", "Troubleshooting"), ("Messages fréquents", "Common messages")) +
      table((["Message ou symptôme", "Que faire"], ["Message or symptom", "What to do"]),
            [(["Aucun texte sélectionné", "Sélectionnez à nouveau le texte, ou utilisez <kbd>⌥S</kbd>."], ["No text selected", "Select the text again, or use <kbd>⌥S</kbd>."]),
             (["mPARLE demande une autorisation", "Suivez les étapes affichées. Avant macOS 27.3 : Réglages Système › Confidentialité › Accessibilité."], ["mPARLE asks for a permission", "Follow the steps on screen. Before macOS 27.3: System Settings › Privacy › Accessibility."]),
             (["Autorisez mPARLE (écran)", "Autorisez l'enregistrement de l'écran, puis relancez l'appli."], ["Allow mPARLE (screen)", "Allow Screen Recording, then relaunch the app."]),
             (["Aucun texte lisible", "Retracez un rectangle plus net autour du texte."], ["No readable text", "Draw a tighter rectangle around the text."]),
             (["Serveur de modèle local injoignable", "Vérifiez que le serveur tourne, son adresse et le nom du modèle."], ["Local model server unreachable", "Check that the server is running, its address and the model name."]),
             (["Le raccourci ne répond pas", "Une autre appli l'utilise peut-être : choisissez-en un autre dans les réglages."], ["The shortcut does nothing", "Another app may be using it: pick another one in settings."])]) +
      h3(("Langues proposées", "Available languages")) +
      text("Allemand, anglais, arabe, chinois (simplifié et traditionnel), coréen, espagnol, français, hindi, indonésien, italien, japonais, néerlandais, polonais, portugais, russe, thaï, turc, ukrainien et vietnamien.",
           "Arabic, Chinese (simplified and traditional), Dutch, English, French, German, Hindi, Indonesian, Italian, Japanese, Korean, Polish, Portuguese, Russian, Spanish, Thai, Turkish, Ukrainian and Vietnamese."),
      ("Dépannage", "Troubleshooting"))

# 7 -------------------------------------------------------------------------------------------------------------------------------
d.chapter("7", ("Licence et soutien", "License and support"))
d.add(title(("Licence et soutien", "License and support"), ("Libre et gratuit", "Free and open source")) +
      identity("mPARLE fait partie du DESKTOP MAC TOOLKIT.", "mPARLE is part of the DESKTOP MAC TOOLKIT.") +
      text(["mPARLE est publié sous <b>licence MIT</b>, en l'état et sans garantie. Le code source est sur <b>github.com/starbudweiser/mPARLE</b>.",
            "L'appli s'inspire de Mate Translate, sans lien avec ses auteurs."],
           ["mPARLE is released under the <b>MIT license</b>, as is and without warranty. The source code is at <b>github.com/starbudweiser/mPARLE</b>.",
            "The app was inspired by Mate Translate and is not affiliated with its authors."], tags=True) +
      note(("<b>♥ Soutenir le projet</b> : facultatif, sans contrepartie. Lien dans la fenêtre « À propos » : github.com/sponsors/starbudweiser.",
            "<b>♥ Support the project</b>: optional, no reward expected. Link in the “About” window: github.com/sponsors/starbudweiser.")) +
      stats([("4", ("moteurs", "engines")), ("20", ("langues de traduction", "translation languages")), ("4", ("langues d'interface", "interface languages")), ("1.0.5", ("version décrite ici", "version described here"))]),
      ("Licence", "License"))
