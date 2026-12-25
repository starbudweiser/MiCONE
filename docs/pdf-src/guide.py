"""MiCONE, document « Guide d'utilisation » (FR | EN)."""
from socle_pdf import *


def fenetre(name, marks, items, width="66mm"):
    """Capture repérée à gauche, légende à côté."""
    f, e = legend(items)
    def one(lang, leg):
        return (f'<div class="side"><div style="width:{width};flex:none">{marked(lang_file(name, lang), marks)}</div>'
                f'<div style="flex:1">{leg}</div></div>')
    return bi2(one("fr", f), one("en", e))


d = Doc("guide", ("Guide d'utilisation", "User guide"), "cover-guide.jpg")
d.cover(("Ouvrir une image, régler l'icône, l'enregistrer en .ICNS ou la poser sur un dossier, et créer une image avec une IA.",
         "Open an image, tune the icon, save it as .ICNS or set it on a folder, and create an image with AI."))
d.toc(art="toc-guide.jpg")

# 1
S = ("Prise en main", "Getting started")
d.opener("1", S, ("MiCONE pose votre image sur le fond d'icône de macOS et fabrique le fichier .ICNS complet.",
                  "MiCONE places your image on the macOS icon background and builds the full .ICNS file."), "start.jpg", S)

d.add(title(S, ("Installer et ouvrir une image", "Install and open an image")) +
      steps([("<b>Installer.</b> Téléchargez <code>MiCONE.zip</code> depuis la dernière version sur GitHub, décompressez-le et placez <code>MiCONE.app</code> dans Applications. macOS 14 Sonoma ou plus récent.",
              "<b>Install.</b> Download <code>MiCONE.zip</code> from the latest GitHub release, unzip it and move <code>MiCONE.app</code> to Applications. macOS 14 Sonoma or later."),
             ("<b>Ouvrir une image.</b> Cliquez sur « Ouvrir une image… » (<kbd>⌘O</kbd>), glissez le fichier dans la fenêtre ou déposez-le sur l'icône du Dock.",
              "<b>Open an image.</b> Click “Open an image…” (<kbd>⌘O</kbd>), drag the file into the window or drop it on the Dock icon."),
             ("<b>Régler.</b> L'aperçu se met à jour à chaque changement, en grand puis en 128, 64, 32 et 16 px.",
              "<b>Adjust.</b> The preview updates with every change, large and then at 128, 64, 32 and 16 px."),
             ("<b>Créer le .ICNS.</b> Choisissez l'emplacement. MiCONE propose le dossier de l'image et son nom.",
              "<b>Create the .ICNS.</b> Choose where to save it. MiCONE suggests the image's folder and name.")]) +
      h3(("Formats acceptés", "Supported formats")) +
      text("PNG, JPG, JPEG, WEBP, SVG, HEIC, TIFF, GIF, BMP et ICNS. L'image d'origine n'est pas modifiée.",
           "PNG, JPG, JPEG, WEBP, SVG, HEIC, TIFF, GIF, BMP and ICNS. The original image is not modified."),
      S)

d.add(title(("Fenêtre", "Window"), ("La fenêtre principale", "The main window")) +
      fenetre("main", [(31, 9), (31, 21), (31, 40), (31, 57), (31, 70), (31, 85), (62, 8), (62, 50), (93, 2.4)],
              [("Ouvrir une image ou en créer une avec une IA.", "Open an image or create one with AI."),
               ("Type d'icône (application ou dossier) et fond.", "Icon type (application or folder) and background."),
               ("Motif : placement, taille, décalage, marges, détourage.", "Artwork: fit, size, offset, margins, cut-out."),
               ("Effets : reflet verre et ombres.", "Effects: glass highlight and shadows."),
               ("PNG 1024 px en option, puis « Créer le .ICNS ».", "Optional 1024 px PNG, then “Create the .ICNS”."),
               ("Envoi vers iCONIQ : nom et collection.", "Send to iCONIQ: name and collection."),
               ("Grand aperçu de l'icône.", "Large icon preview."),
               ("Tailles réelles : 128, 64, 32 et 16 px.", "Actual sizes: 128, 64, 32 and 16 px."),
               ("À propos et réglages.", "About and settings.")]),
      ("Fenêtre", "Window"))

# 2
S = ("Réglages de l'icône", "Icon settings")
d.opener("2", S, ("Deux types d'icônes : application, en carré arrondi, ou dossier façon Finder.",
                  "Two icon types: application, a rounded square, or a Finder-style folder."), "folder.jpg", S, right=True)

d.add(title(("Réglages", "Settings"), ("Fond, motif et effets", "Background, artwork and effects")) +
      table((["Réglage", "Effet"], ["Setting", "What it does"]),
            [(["Fond", "Sombre (macOS 27), Graphite, Nuit, Clair ou couleur personnalisée"], ["Background", "Dark (macOS 27), Graphite, Night, Light or a custom colour"]),
             (["Aplat de couleur", "Une seule couleur, sans dégradé"], ["Solid colour", "A single colour, no gradient"]),
             (["Motif", "Contenir dans la forme, ou remplir la forme (photo)"], ["Artwork", "Fit inside the shape, or fill the shape (photo)"]),
             (["Taille", "De 20 à 100 % (72 % par défaut), en mode « Contenir »"], ["Size", "20 to 100% (72% by default), in “Fit” mode"]),
             (["Décalage vertical", "De −20 à +20 %, en mode « Contenir »"], ["Vertical offset", "−20 to +20%, in “Fit” mode"]),
             (["Marges transparentes", "Les retire avant de placer l'image"], ["Transparent margins", "Trims them before placing the image"]),
             (["Détourage automatique", "Retire la plaque d'une icône, ou isole le sujet avec Vision d'Apple, sinon efface le fond relié aux bords. Tout se fait sur le Mac."],
              ["Automatic cut-out", "Removes an icon plate, or isolates the subject with Apple Vision, otherwise erases the background touching the edges. Everything runs on your Mac."]),
             (["Reflet verre", "Filet clair sur le bord et lumière en haut"], ["Glass highlight", "Light rim and top light"]),
             (["Ombres", "Ombre douce sous le motif (mode « Contenir ») et ombre portée autour de l'icône"], ["Shadows", "Soft shadow under the artwork (“Fit” mode) and drop shadow around the icon"])]),
      ("Réglages", "Settings"))

d.add(title(("Dossier", "Folder"), ("Une icône de dossier", "A folder icon")) +
      shot_side("dossier",
                "<p>Choisissez « Dossier » dans « Type d'icône ».</p><p>Couleurs : Bleu, Graphite, Nuit, Clair ou personnalisée.</p><p>Avec « Motif gravé dans le dossier », l'image devient une gravure dans la couleur du dossier. Une silhouette simple donne le meilleur résultat.</p><p>« Appliquer à un dossier… » pose l'icône sur le dossier que vous choisissez.</p>",
                "<p>Pick “Folder” under “Icon type”.</p><p>Colours: Blue, Graphite, Night, Light or custom.</p><p>With “Symbol engraved in the folder”, the image becomes an engraving in the folder's colour. A simple silhouette works best.</p><p>“Apply to a folder…” sets the icon on the folder you choose.</p>",
                width="72mm"),
      ("Dossier", "Folder"))

d.add(title(("Sorties", "Output"), ("Enregistrer et envoyer", "Save and send")) +
      h3(("Le fichier .ICNS", "The .ICNS file")) +
      text("Il contient toutes les tailles de 16 à 1024 px. Cochez « Enregistrer aussi le .PNG 1024 px » pour obtenir l'image en plus. Après l'export, « Afficher dans le Finder » montre le fichier.",
           "It holds every size from 16 to 1024 px. Tick “Also save the 1024 px .PNG” to get the image too. After the export, “Show in Finder” reveals the file.") +
      h3(("Envoyer à iCONIQ", "Send to iCONIQ")) +
      text("iCONIQ est la bibliothèque d'icônes du DESKTOP MAC TOOLKIT. Donnez un nom, choisissez une collection puis cliquez sur « Envoyer à iCONIQ ». Sans choix, l'icône arrive dans la collection « MiCONE ». Renvoyer une icône issue de la même image la met à jour sur place. Rien n'est envoyé automatiquement, et iCONIQ doit être installé.",
           "iCONIQ is the icon library of the DESKTOP MAC TOOLKIT. Enter a name, pick a collection and click “Send to iCONIQ”. Without a choice, the icon lands in the “MiCONE” collection. Sending an icon made from the same image again updates it in place. Nothing is sent automatically, and iCONIQ must be installed.") +
      note(("Vos réglages sont gardés d'un lancement à l'autre.", "Your settings are kept from one launch to the next.")),
      ("Sorties", "Output"))

# 3
S = ("Créer avec une IA", "Create with AI")
d.opener("3", S, ("Décrivez une icône, puis affinez-la en conversant avec le service d'image de votre choix.",
                  "Describe an icon, then refine it by chatting with the image service you choose."), "ai.jpg", S)

d.add(title(S, ("Les services", "The services")) +
      shot_side("ia",
                "<p>Ouvrez la fenêtre avec « Créer avec une IA… » (<kbd>⌘N</kbd>).</p><p><b>IA gratuite</b> (Pollinations) : sans inscription. Sans clé, un petit logo est incrusté et une image au plus toutes les 45 s.</p><p><b>Hugging Face</b> : clé gratuite.</p><p><b>Google Gemini</b> et <b>OpenAI</b> : votre clé API.</p><p>Styles : 3D brillant, plat minimaliste, glyphe blanc, ou flat vectoriel avec la case dédiée.</p>",
                "<p>Open the window with “Create with AI…” (<kbd>⌘N</kbd>).</p><p><b>Free AI</b> (Pollinations): no sign-up. Without a key, a small logo is added and you get at most one image every 45 s.</p><p><b>Hugging Face</b>: free key.</p><p><b>Google Gemini</b> and <b>OpenAI</b>: your API key.</p><p>Styles: glossy 3D, flat minimalist, white glyph, or flat vector with its own checkbox.</p>",
                width="68mm"),
      S)

d.add(title(("Conversation", "Chat"), ("Affiner l'image", "Refine the image")) +
      steps([("<b>Décrire.</b> Écrivez votre demande et envoyez avec <kbd>⌘↩</kbd>.", "<b>Describe.</b> Type your request and send it with <kbd>⌘↩</kbd>."),
             ("<b>Retoucher.</b> « Retoucher la dernière image » reprend le fil. Gemini et OpenAI modifient l'image ; les deux autres services rejouent toute la conversation avec la même graine. Décochée, la case repart d'une image neuve.",
              "<b>Edit.</b> “Edit the last image” keeps the thread. Gemini and OpenAI modify the image; the other two services replay the whole conversation with the same seed. Unticked, you start a new image."),
             ("<b>Utiliser.</b> « Utiliser cette image » l'enregistre dans <code>~/Pictures/MiCONE</code> et la charge dans la fenêtre principale.",
              "<b>Use.</b> “Use this image” saves it to <code>~/Pictures/MiCONE</code> and loads it into the main window.")]) +
      h3(("Clés et données", "Keys and data")) +
      bullets([("Les clés API sont rangées dans le Trousseau macOS, jamais dans un fichier. Une clé collée sélectionne son service.", "API keys are stored in the macOS Keychain, never in a file. A pasted key selects its service."),
               ("Une clé Claude (Anthropic) est refusée : Claude ne génère pas d'images.", "A Claude (Anthropic) key is refused: Claude does not generate images."),
               ("Vos demandes partent vers le service choisi. « Traduire ma demande en anglais » les envoie d'abord à Google Traduction.", "Your requests go to the service you chose. “Translate my request into English” first sends them to Google Translate."),
               ("« Voir le prompt envoyé » montre le texte exact transmis.", "“Show the prompt sent” displays the exact text sent.")]),
      ("Conversation", "Chat"))

# 4
S = ("Aller plus loin", "Going further")
d.chapter("4", ("Ligne de commande", "Command line"))
d.add(title(S, ("La ligne de commande", "The command line")) +
      text("Le programme de l'appli fonctionne aussi sans fenêtre :", "The app's program also runs without a window:") +
      bi2(*["<pre>MiCONE.app/Contents/MacOS/MiCONE --cli image.png</pre>"] * 2) +
      table((["Option", "Effet"], ["Option", "What it does"]),
            [([f"<code>{o}</code>", fr], [f"<code>{o}</code>", en]) for o, fr, en in [
                ("--sortie DIR", "Dossier de sortie (sinon celui de l'image)", "Output folder (default: next to the image)"),
                ("--fond sombre", "sombre, graphite, nuit, clair ou perso", "sombre, graphite, nuit, clair or perso"),
                ("--couleur #rrggbb", "Couleur du fond perso", "Custom background colour"),
                ("--taille 72", "Taille du motif en %", "Artwork size in %"),
                ("--remplir", "Remplir la forme", "Fill the shape"),
                ("--sans-verre", "Sans reflet verre", "No glass highlight"),
                ("--dossier", "Icône de dossier", "Folder icon"),
                ("--fond-dossier nuit", "bleu, graphite, nuit, clair ou #rrggbb", "bleu, graphite, nuit, clair or #rrggbb"),
                ("--grave / --sans-grave", "Avec ou sans gravure", "Engraved or not"),
                ("--detourer", "Retirer le fond", "Remove the background"),
                ("--appliquer DIR", "Poser l'icône sur un dossier (une seule image)", "Set the icon on a folder (one image only)"),
                ("--png", "Écrire aussi le PNG", "Also write the PNG")]]),
      S)

d.chapter("5", ("Réglages, mises à jour et licence", "Settings, updates and license"))
d.add(title(("Réglages", "Settings"), ("Mises à jour et apparence", "Updates and appearance")) +
      bullets([("Le bouton ⚙ donne accès à « Rechercher les mises à jour… », à l'installation automatique (activée par défaut), au lancement d'iCONIQ après l'envoi et à l'apparence : Sombre ou Clair sable.",
                "The ⚙ button offers “Check for Updates…”, automatic installation (on by default), launching iCONIQ after sending, and the appearance: Dark or Sand."),
               ("La recherche a lieu au lancement, une fois par jour au plus. MiCONE vérifie la somme SHA-256 et la signature Developer ID avant de se remplacer.",
                "The check runs at launch, at most once a day. MiCONE verifies the SHA-256 and the Developer ID signature before replacing itself."),
               ("Aucune installation tant qu'une image est chargée : la mise à jour est alors proposée. Après une installation automatique, la relance ne prend pas le focus si vous n'étiez pas sur l'appli.",
                "Nothing is installed while an image is loaded: the update is offered instead. After an automatic installation, the relaunch does not take focus if you were not using the app."),
               ("L'interface existe en français, anglais, espagnol et italien, selon la langue du Mac (anglais sinon).", "The interface comes in English, French, Spanish and Italian, following the Mac's language (English otherwise).")]) +
      h3(("Licence", "License")) +
      identity("MiCONE fait partie du DESKTOP MAC TOOLKIT.", "MiCONE is part of the DESKTOP MAC TOOLKIT.") +
      text("Publié sous licence MIT, fourni en l'état, sans garantie. Signalez un problème dans les Issues du dépôt GitHub. Le soutien est facultatif : github.com/sponsors/starbudweiser.",
           "Released under the MIT license, provided as is, without warranty. Report problems in the GitHub repository's Issues. Support is optional: github.com/sponsors/starbudweiser."),
      ("Réglages", "Settings"))
