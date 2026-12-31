"""mPARLE, document « Présentation » (FR | EN)."""
from socle_pdf import *

d = Doc("presentation", ("Présentation", "Overview"), "cover-presentation.jpg")
d.cover(("Traduire le texte sélectionné dans n'importe quelle appli du Mac, avec un raccourci.",
         "Translate the selected text in any Mac app, with one shortcut."))
d.toc(art="toc-presentation.jpg")

d.opener("1", ("Pourquoi mPARLE", "Why mPARLE"),
         ("Copier un passage, ouvrir un site de traduction, coller, revenir : mPARLE remplace ce détour par une bulle près du curseur.",
          "Copy a passage, open a translation site, paste, come back: mPARLE replaces that detour with a bubble next to the cursor."),
         "why.jpg", ("Présentation", "Overview"))
d.add(title(("Présentation", "Overview"), ("Ce que fait mPARLE", "What mPARLE does")) +
      cards([("La sélection", "<kbd>⌥T</kbd> traduit le texte sélectionné. Depuis la bulle, on le remplace, on le copie ou on l'écoute.",
              "Selections", "<kbd>⌥T</kbd> translates the selected text. From the bubble you can replace it, copy it or listen to it."),
             ("La zone d'écran", "<kbd>⌥S</kbd> lit le texte d'une image, d'une vidéo en pause ou d'un bouton, puis le traduit.",
              "Screen areas", "<kbd>⌥S</kbd> reads text in an image, a paused video or a button, then translates it."),
             ("La saisie rapide", "<kbd>⌥⇧T</kbd> ouvre une petite fenêtre où la traduction suit la frappe.",
              "Quick input", "<kbd>⌥⇧T</kbd> opens a small window where the translation follows your typing."),
             ("Au choix du moteur", "Apple sur le Mac, Google, DeepL avec votre clé, ou un modèle que vous faites tourner vous-même.",
              "Your choice of engine", "Apple on your Mac, Google, DeepL with your own key, or a model you run yourself.")]) +
      shot("bubble", ("La bulle de traduction.", "The translation bubble."), width="100mm"),
      ("Présentation", "Overview"))

d.opener("2", ("Comment ça marche", "How it works"),
         ("Sélectionner, taper le raccourci, lire.", "Select, press the shortcut, read."),
         "how.jpg", ("Fonctionnement", "How it works"), right=True)
d.add(title(("Fonctionnement", "How it works"), ("En quatre étapes", "In four steps")) +
      steps([("<b>Sélectionner</b> un texte dans une page, un mail ou un document.", "<b>Select</b> text in a web page, an email or a document."),
             ("<b>Taper</b> <kbd>⌥T</kbd>. La langue est détectée.", "<b>Press</b> <kbd>⌥T</kbd>. The language is detected."),
             ("<b>Lire</b> la traduction près du curseur.", "<b>Read</b> the translation next to the cursor."),
             ("<b>Agir</b> : remplacer, copier, écouter ou demander une meilleure qualité.", "<b>Act</b>: replace, copy, listen or ask for better quality.")]) +
      shot("quick", ("La saisie rapide.", "Quick input."), width="112mm"),
      ("Fonctionnement", "How it works"))

d.opener("3", ("En bref", "At a glance"),
         ("La fiche technique et les limites à connaître.", "The facts and the limits to know about."),
         "engines.jpg", ("En bref", "At a glance"))
d.add(title(("En bref", "At a glance"), ("Fiche technique", "Facts and limits")) +
      table((["Sujet", "Détail"], ["Topic", "Detail"]),
            [(["Version", "1.0.5, licence MIT, gratuite"], ["Version", "1.0.5, MIT license, free"]),
             (["Système", "macOS 26, Apple Silicon"], ["System", "macOS 26, Apple Silicon"]),
             (["Présence", "Barre de menus"], ["Where it lives", "Menu bar"]),
             (["Interface", "français, anglais, espagnol, italien ; clair, sombre ou comme le système"], ["Interface", "French, English, Spanish, Italian; light, dark or follow the system"]),
             (["Traduction", "20 langues"], ["Translation", "20 languages"]),
             (["Autorisations", "contrôle du Mac ; enregistrement de l'écran pour <kbd>⌥S</kbd>"], ["Permissions", "control of the Mac; Screen Recording for <kbd>⌥S</kbd>"])]) +
      h3(("À savoir", "Good to know")) +
      bullets([("Le moteur Apple travaille hors ligne une fois la paire de langues installée. Sinon, mPARLE demande avant de passer par Google.", "The Apple engine works offline once the language pair is installed. Otherwise mPARLE asks before using Google."),
               ("Google et DeepL reçoivent le texte à traduire.", "Google and DeepL receive the text to translate."),
               ("L'historique est désactivé par défaut et reste sur le Mac.", "History is off by default and stays on your Mac.")]),
      ("En bref", "At a glance"))

d.chapter("4", ("Licence et soutien", "License and support"))
d.add(title(("Licence et soutien", "License and support"), ("Libre et gratuit", "Free and open source")) +
      identity("mPARLE fait partie du DESKTOP MAC TOOLKIT.", "mPARLE is part of the DESKTOP MAC TOOLKIT.") +
      text(["mPARLE est publié sous <b>licence MIT</b>, en l'état et sans garantie. Le code source est sur <b>github.com/starbudweiser/mPARLE</b>."],
           ["mPARLE is released under the <b>MIT license</b>, as is and without warranty. The source code is at <b>github.com/starbudweiser/mPARLE</b>."], tags=True) +
      note(("<b>♥ Soutenir le projet</b> : facultatif, sans contrepartie : github.com/sponsors/starbudweiser.",
            "<b>♥ Support the project</b>: optional, no reward expected: github.com/sponsors/starbudweiser.")),
      ("Licence", "License"))
