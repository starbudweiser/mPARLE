# mPARLE user guide

mPARLE translates the selected text in any Mac app. It lives in the menu bar, behind a speech bubble icon, and requires macOS 26 on an Apple Silicon Mac. This guide describes version 1.0.5.

## Installation and permissions

1. Download the zip from the [GitHub releases](https://github.com/starbudweiser/mPARLE/releases), unzip it and move mPARLE to Applications.
2. Open the app and give it permission to control the Mac (see below). It is used to read the selection and paste the translation.
3. For screen areas, also grant Screen Recording the first time, then relaunch the app.

### Allow control of the Mac

On macOS 27.3 or later, a small panel shows the steps. Click "Open System Settings": the "System & App Protection Override" pane opens and the panel stays beside it.

1. Click +, then mPARLE under "Recently Requested".
2. Choose "Override System Protections". "Choose Apps" is not enough: mPARLE reads the selection in any app.
3. Accept each red warning, then click "Allow System & App Protection Override".
4. Enter your password if macOS asks for it.

Before macOS 27.3, turn mPARLE on in System Settings > Privacy & Security > Accessibility. A permission given before updating to macOS 27.3 stays valid.

## Translate a selection

Select some text and press ⌥T. A bubble appears next to the cursor with the detected language, the target language, the engine and the time taken.

| Button | What it does |
| --- | --- |
| Replace | Pastes the translation over the selection, in an editable field |
| Copy | Puts the translation on the clipboard |
| Listen | Reads the translation aloud; click again to stop |
| Best quality | Translates again with the "quality" engine |

Picking another target language in the bubble translates again. The cross, Esc or a click elsewhere closes it.

If the text is already in the target language, mPARLE translates into the alternate language.

When an app doesn't expose its selection directly, mPARLE sends ⌘C, reads the text and puts your clipboard back as it was. Replace does the same with ⌘V.

The Services menu of your apps also has "Translate with mPARLE". The bubble then has no Replace button.

## Translate a screen area

Press ⌥S, or use the menu, then draw a rectangle around the text. Esc cancels. Apple Vision reads the text on your Mac and the translation appears in the bubble. The temporary capture is deleted once read.

## Quick input

⌥⇧T opens a two-column window. The translation follows your typing, after a short pause, using the fast engine. The source language is detected or picked on the left. The middle button turns the translation into the new source text, and also swaps the languages when a source language is picked.

## History

It is off by default. When on, it keeps the last 300 translations in an unencrypted file on your Mac. Open it from the menu to copy a translation again. The Clear button empties it.

## Engines and privacy

| Engine | Where the text goes | What it needs |
| --- | --- | --- |
| Apple (local) | It stays on your Mac | The language pair installed |
| Google | Sent to Google | Internet, no key |
| DeepL | Sent to DeepL | Internet and an API key |
| Local model | Sent to the server address you enter | An OpenAI-compatible server (Ollama, for instance) and the model name |

With the Apple engine, translating on your Mac sometimes isn't possible: the language pair isn't installed, the language isn't recognized, or the source and target are the same language. mPARLE then asks before sending the text to Google, both in the bubble and in Quick input. "Send to Google" applies to that one time. "Always" stops the question, and you can bring it back by turning off "Send to Google without asking" in settings. Closing the bubble sends nothing. Choosing Google as an engine in settings counts as your agreement. To stay offline, install your language pairs ("Offline languages").

If DeepL is the "quality" engine and no key is entered, "Best quality" uses Google without asking and says so in the bubble. The key is stored in the Keychain. A key ending in `:fx` goes to DeepL's free service.

## Settings

- Default target language and alternate language.
- Fast engine (Apple or Google) and "quality" engine (DeepL, Google or local model).
- Send to Google without asking, when local translation isn't possible (off by default).
- Shortcuts: click one, then type the combination, with at least one of ⌘, ⌥, ⌃ or ⇧. Esc cancels.
- Replace button, history, open at login, appearance (system, light, dark).
- Status of the permission to control the Mac, and offline language downloads.
- Updates: a daily check on GitHub. With the option on, the new version is installed after its signature is verified, and the app restarts.

## Troubleshooting

| Message or symptom | What to do |
| --- | --- |
| No text selected | Select it again, or use ⌥S |
| Permission requested | See "Allow control of the Mac" |
| Asked to allow Screen Recording | Grant it, then relaunch mPARLE |
| No readable text | Draw a tighter rectangle around the text |
| Local model server unreachable | Check that the server is running, its address and the model name |
| The shortcut does nothing | Pick another combination in settings |

## Languages

The interface comes in French, English, Spanish and Italian. Translation covers 20 languages: Arabic, simplified and traditional Chinese, Dutch, English, French, German, Hindi, Indonesian, Italian, Japanese, Korean, Polish, Portuguese, Russian, Spanish, Thai, Turkish, Ukrainian and Vietnamese.

## License

MIT License, as is and without warranty. Inspired by Mate Translate, not affiliated with its authors. Support is optional: [GitHub Sponsors](https://github.com/sponsors/starbudweiser).
