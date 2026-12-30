<div align="center">

<img src="window/encre.svg" width="112" alt="The icon of encre: a red drop with two lines of text">

# encre

**A Markdown editor for the terminal, ready in 2 milliseconds.**

[![Version](https://img.shields.io/github/v/tag/MaxDbll/encre?label=version&color=e8324c&labelColor=151212)](https://github.com/MaxDbll/encre/tags)
[![License](https://img.shields.io/github/license/MaxDbll/encre?label=license&color=e8324c&labelColor=151212)](LICENSE)
[![Written in Blood](https://img.shields.io/badge/written%20in-Blood-e8324c?labelColor=151212)](https://github.com/anomalyco/blood)
![Platform: Linux and macOS](https://img.shields.io/badge/platform-Linux%20%7C%20macOS-e8324c?labelColor=151212)

</div>

encre opens before you notice, shows your Markdown formatted while you write it, and uses the shortcuts you already know. It is written in [Blood](https://github.com/anomalyco/blood).

*Encre* is French for ink. "Sang d'encre", blood of ink, is what you make when you worry: this editor is here so you don't.

![In a terminal, encre opens weekend.md; Ctrl+Space inserts a picture picked from a folder, then Ctrl+E hides the Markdown marks](docs/demo.gif)

## Why encre

- **Instant.** 1.7 ms from launch to text on screen, against 4.0 ms for `vi` and 5.4 ms for `nano` on the same machine.
- **Nothing to learn.** Ctrl+S, Ctrl+Z, Shift to select, a mouse that works, and a menu bar when you want one.
- **Markdown as you mean it.** Headings, bold, code and pictures show formatted, with the marks in grey. Ctrl+E hides the marks and draws the tables and to-do boxes; only the line you are on then shows its own.
- **Your files stay yours.** Plain text, no account, and nothing is downloaded unless you click.
- **Code too.** Syntax colours for more than twenty languages.

With the marks hidden:

![encre showing a Markdown file with a to-do list, a table, code and a picture](docs/encre.png)

Without a file:

![encre without a file: a red drop and the first shortcuts](docs/welcome.png)

## What encre is not

An IDE. There is no code completion, no plugins and no tabs. One window holds one file, and Ctrl+Tab goes back to the previous one.

## Install

### Linux, ready to run

Nothing to compile, and no need for Blood. One program of 2 MB that needs no library, for any Linux on a 64-bit PC (x86-64):

```sh
mkdir -p ~/.local/share ~/.local/bin
curl -fL https://github.com/MaxDbll/encre/releases/latest/download/encre-linux-x86_64.tar.gz | tar -xz -C ~/.local/share
ln -sf ~/.local/share/encre/encre ~/.local/share/encre/encre-window ~/.local/bin/
```

Then:

```sh
encre notes.md          # in the terminal you are in
encre-window notes.md   # in its own window, without a title bar (needs Kitty)
```

If the command is not found, `~/.local/bin` is not in your `PATH`: open a new session, or add it there.

To update, run the same lines again. To remove encre, delete `~/.local/share/encre` and the two links in `~/.local/bin`.

### macOS, or from the source

You need [Blood](https://github.com/anomalyco/blood) 0.0.26. encre runs on Linux and on macOS (tried on Apple silicon).

```sh
git clone https://github.com/MaxDbll/encre
cd encre
blood build -o ./encre
mkdir -p ~/.local/bin
ln -sf "$PWD/encre" "$PWD/encre-window" ~/.local/bin/
```

### What some features need

Pictures need Kitty or Ghostty. On Wayland, copy and paste use `wl-clipboard`; macOS has what it takes. Pictures from the web are loaded with `curl`.

## Menus

Move the mouse to the top row, or press F2 (F10 works too, where the terminal does not keep it). The bar goes away by itself.

![The File menu](docs/menus.png)

## Shortcuts

F1 shows the main ones inside encre, with its version. `encre --version` prints it too. The **Help** menu also leads to this page and to a new issue on GitHub, and tells the version, the license and where the settings are.

### Files

| Keys | Action |
|---|---|
| Ctrl+N, Ctrl+O, Ctrl+R | new text, open a file, recent files |
| Ctrl+Tab | back to the previous file |
| Ctrl+S, Ctrl+Shift+S | save, save under another name |
| Ctrl+Q or Ctrl+W | quit |

To save under a name, type it and pick the folder with the arrows, Tab or the mouse. A path works too, `~/notes/idea` for example, and notes get `.md` by themselves.

encre asks before it leaves a text with unsaved changes. A file opens again where the cursor was.

### Editing

| Keys | Action |
|---|---|
| Ctrl+Z, Ctrl+Y or Ctrl+Shift+Z | undo, redo |
| Ctrl+C, Ctrl+X, Ctrl+V | copy, cut, paste (the whole line when nothing is selected) |
| Ctrl+←/→, Ctrl+Backspace/Delete | jump over a word, delete a word |
| Shift + a move | select (Ctrl+Shift+←/→ by word) |
| Ctrl+A, Ctrl+L, Ctrl+D | select all, the line, the word and then its next occurrence |
| Alt+↑/↓, Alt+Shift+↑/↓ | move lines, duplicate lines |
| Ctrl+Shift+K, Ctrl+/ or Ctrl+: | delete lines, comment lines |
| Tab, Shift+Tab | indent or unindent the selected lines |
| Ctrl+F, then Enter or F3, Shift+F3 | find, next, previous |
| Ctrl+H, or Tab while finding | replace: Enter does one and shows the next, Ctrl+A does them all |
| Ctrl+G, Ctrl+P | go to a line, go to a heading |

### Markdown

| Keys | Action |
|---|---|
| Ctrl+Space | insert a table, to-do box, code block, quote, heading, link… |
| Ctrl+B, Ctrl+I | bold, italic |
| Ctrl+T, or a click on the box | tick a to-do |
| Enter, Tab in a list | continue the list (an empty item ends it), make a sub-item |
| Tab, Shift+Tab in a table | next and previous cell; columns line up again, and a row is added after the last |
| Ctrl+Space, then `image` | pick a picture from your folders; type `~/` or `/` to jump |
| Ctrl+V with a picture, or a dropped picture file | insert it; a copied picture is saved beside the text |
| Ctrl+Space then Enter in a table, or a right click | add, delete, move or align its rows and columns, or format it |
| Alt+←/→ (Option on a Mac) on a picture | make it smaller or larger; the width is kept in the text, as `![name\|400](photo.png)` |
| A click under a web picture | load it |
| Ctrl+click on a link, or Alt+Enter in it | open it: a website in your browser, a note or a heading in encre |
| Ctrl+E | show or hide the marks, as `#` and `**` |

### Mouse

Click, drag, double-click for a word, triple-click for a line, Shift+click, wheel. Click the title to switch between the file name and its full path. Click the file type at the top right, or press Ctrl+Shift+L, to change it. A text without a name is Markdown.

## Settings

Everything is in the **View** menu: where the line, column and file type show, which of them show, the line numbers, the hint at the start, the Markdown marks, and the language of the interface (English or French). encre follows the language of your system until you choose.

The choices are kept in `~/.config/encre/config`, which you can also edit:

```
infos = top
show = line total column type
numbers = on
hint = on
marks = on
language = en
```

- `infos`: `top`, `bottom` or `hidden`
- `show`: leave a word out to hide it; `total` is the number of lines
- `numbers`: `on` or `off`, the line numbers on the left
- `hint`: `on` shows the main keys at the bottom when encre starts, until the first key or click
- `marks`: `on` keeps `#`, `**` and the others in sight, in grey; with `off`, only the line you are on shows them
- `language`: `en` or `fr`

The last 10 files, with the place of the cursor, are kept in `~/.local/state/encre/recents`. "Clear this list" in the recent files (Ctrl+R) empties it.

The colours of `encre-window` are in `window/kitty.conf`, after blood-lang.org. In any other terminal, encre uses the colours of that terminal.

## Development

```sh
blood check
blood test
bench/startup.py FILE WORD 30 ./encre vi nano   # time to open; WORD is on the first screen of FILE
```

To release a version, change its number in `package.blood` and in `VERSION` (`editor.blood`), a test checks that they match, then tag the commit: `git tag -a vX.Y.Z -m "encre X.Y.Z"`. New features raise the middle number, fixes alone the last one. `./release.sh` then builds the archive for Linux (it needs Podman the first time), to attach to the release on GitHub.

| File | Content |
|---|---|
| `doc.blood` | the text and its history, without anything of the terminal |
| `editor.blood` | the state, edits, keys and mouse |
| `screen.blood` | cutting lines into rows, and drawing |
| `files.blood` | opening, saving, folders and recent files |
| `menus.blood` | the menu bar, the lists and the page of shortcuts |
| `settings.blood` | what the menus choose, and its file |
| `markdown.blood` | help with writing Markdown, and the insert menu |
| `links.blood` | following links, and the list of headings |
| `pictures.blood` | pictures under the text |
| `colours.blood` | syntax colours, Markdown included |
| `main.blood` | the terminal loop |

## License

[MIT](LICENSE)
