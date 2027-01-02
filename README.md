<div align="center">

<img src="window/encre.svg" width="112" alt="The icon of encre: a red drop with two lines of text">

# encre

**A Markdown editor in its own window. The same one runs in a terminal, ready in 2 milliseconds.**

[![Version](https://img.shields.io/github/v/tag/MaxDbll/encre?label=version&color=e8324c&labelColor=151212)](CHANGELOG.md)
[![License](https://img.shields.io/github/license/MaxDbll/encre?label=license&color=e8324c&labelColor=151212)](LICENSE)
[![Written in Blood](https://img.shields.io/badge/written%20in-Blood-e8324c?labelColor=151212)](https://github.com/anomalyco/blood)
![Platform: Linux, macOS and Windows](https://img.shields.io/badge/platform-Linux%20%7C%20macOS%20%7C%20Windows-e8324c?labelColor=151212)

</div>

encre opens your notes in a window of its own, with the files of their folder beside them if you like. It shows your Markdown formatted while you write it, pictures and tables included, and uses the shortcuts you already know. The same editor runs in a terminal, with the same keys and menus. It is written in [Blood](https://github.com/anomalyco/blood).

*Encre* is French for ink. "Sang d'encre", blood of ink, is what you make when you worry: this editor is here so you don't.

![Someone types a note in the window of encre: a heading, a sentence with words in bold and two to-do items. Each takes its form as it is typed, and the cursor glides from letter to letter. Then a menu opens, they type "image", pick hills.png in a list, and the picture shows in the note. The files of ~/notes are at the left](docs/window.gif)

Ctrl+Space opens the menu that inserts the picture.

## Why encre

- **Instant.** Its window opens before those of GNOME Text Editor, Zed, Obsidian and VS Code. In a terminal, the text is there 2.3 ms after launch, against 3.3 ms for `nano` and 3.4 ms for `vi`. [Measured with encre 0.4.0](#speed).
- **Nothing to learn.** Ctrl+S, Ctrl+Z, Shift to select, a mouse that works, [a menu under the right button](#editing), and a menu bar when you want one.
- **Markdown as you mean it.** Headings, bold, code and pictures show formatted, with the marks in grey. Ctrl+E hides the marks and draws to-do boxes, alerts such as `> [!NOTE]` in their colour, and footnotes as a small ¹. In both modes, tables line up and a divider is a line, and they show their Markdown when the cursor or selection enters them.
- **Your folder beside the text.** F4 shows [its files](#the-folder-panel), in the window: open, create, rename, drag or bin them there.
- **Links that follow.** When you move or rename a note or a picture in that panel, encre offers to correct the links to it in your other notes.
- **Long notes too.** F5 shows [the headings](#the-headings-beside-the-text) at the right of the text, in the window, and [a table of contents](#a-table-of-contents) stays right at each save.
- **Your files stay yours.** Plain text, no account. Pictures from the web load only when you click, and all encre asks by itself is [the number of its last version](#updates), once a day, if you let it.
- **A crash loses little.** encre keeps a copy of what you have not saved, and [brings it back](#unsaved-text) the next time.
- **Code too.** Syntax colours for more than twenty languages.

## In the terminal

`encre notes.md` opens a note in the terminal you are in. Pictures show there in Kitty and Ghostty.

![In a terminal, encre opens weekend.md; Ctrl+Space inserts a picture picked from a folder, a right click makes the selected words bold, Ctrl+E hides the Markdown marks, and a click ticks a box](docs/demo.gif)

The folder panel, the headings at the right and the colour themes are for the window only.

## What encre is not

An IDE. There is no code completion, no plugins and no tabs. One window holds one file, and Ctrl+Tab goes back to the previous one.

## Contents

- [Install](#install): [the window](#the-window), [the folder panel](#the-folder-panel), [the headings](#the-headings-beside-the-text), [searching the folder](#searching-the-folder), [updates](#updates), [remove it](#remove-it), [from the source](#from-the-source), [what some features need](#what-some-features-need)
- [Speed](#speed)
- [Menus](#menus)
- [Shortcuts](#shortcuts): [files](#files), [editing](#editing), [Markdown](#markdown), [a table of contents](#a-table-of-contents), [mouse](#mouse)
- [Settings](#settings): [unsaved text](#unsaved-text), [a file changed elsewhere](#a-file-changed-elsewhere)
- [Development](#development)
- [License](#license)

## Install

One line, without a password. It installs for you alone: the commands `encre` and `encreui`, and an icon.

**Linux and macOS**, in a terminal:

```sh
curl -fsSL https://raw.githubusercontent.com/MaxDbll/encre/main/install.sh | sh
```

**Windows**, in PowerShell:

```powershell
irm https://raw.githubusercontent.com/MaxDbll/encre/main/install.ps1 | iex
```

Then, in a new terminal:

```sh
encreui notes.md   # in its own window
encre notes.md     # in the terminal you are in
```

On macOS, a text also opens from the Finder: right-click it, then **Open With → encre**, or drop it on the icon of encre in the Dock. It takes the window when that one is empty, else a new one. encre does not make itself the default for any file; to choose it for a double click, use **Get Info → Open with** in the Finder.

| | Needs | Where the icon is |
|---|---|---|
| Linux | a 64-bit PC (x86-64); for the window, a system from 2022 or later (glibc 2.35) | the applications menu |
| macOS | macOS 15, Apple silicon | `~/Applications` |
| Windows | Windows 10 or 11, 64-bit | the Start menu |

The installer checks each download against its SHA-256 sum. The programs are not signed.

### The window

`encreui` is the same editor without a terminal: same keys, same menus, same settings, and pictures everywhere. It has no title bar, only the buttons of your system; drag its top row to move it. Ctrl++ and Ctrl+- change the size of its text, and so does Ctrl with the wheel; Ctrl+0 goes back to the usual size. The wheel and the touchpad move the text smoothly, and it always stops on a whole row. The bar at the right of the text shows when the mouse comes to it: drag it, or click above or below it, to go through a long text.

In the window on macOS, Cmd does what Ctrl does here, and encre writes its shortcuts the Mac way, as `⇧⌘S`; a few keep the Control key, as `⌃H` and `⌃Space`. Cmd+click opens a link.

On Linux, `encre-window` opens the terminal version in a bare Kitty window instead.

### The folder panel

In the window, F4 or the button beside the ≡ shows the files of the folder at the left of the text, and hides them again. encre starts without it, and keeps your last choice.

![The window of encre: the folder panel at the left, with the files of ~/notes, and a note with a picture, to-do boxes, an alert and a table. Small strokes at the right stand for its headings](docs/window.png)

One click opens a file, or unfolds a folder in place. encre first asks what to do with unsaved changes. After F4, the arrows go round the list, → and ← unfold and fold, Enter opens the file, and Escape goes back to the text. Names that start with a dot are left out. In a window under 70 columns, the panel lies over the text until you choose a file.

A right click on a file or a folder renames it, moves it to the bin, or makes a new document or a new folder there; the + at the top makes a document in the folder shown. After F4, the keys are N for a document, Shift+N for a folder, R and Delete (or ⌫ on macOS). The name is typed in the list: Enter accepts it and Escape gives it up. A new document gets `.md` unless you write another extension. encre never writes over a name that exists. When you rename the open file, or a folder it is in, the window follows it, with its unsaved changes. encre then offers to put the links to it right, as after a drag, below.

Drag a file or a folder onto a folder to move it there, onto a file to put it beside that one, or onto the name at the top or the empty part to put it in the folder shown. The folder that would take it stands out. One that is folded unfolds when you wait on it, and the list scrolls near its ends. Escape or the right button gives up. The open text follows, with its unsaved changes. Nothing goes to another disk, or over a name that exists. To undo a move, drag it back.

When you drag a Markdown note, open or not, encre puts its pictures and links right: an address written from its old folder gets a new path, still relative, and leads to the same file, folder or note. The bottom bar says how many changed. Nothing else of the text does, nor does an address that leads nowhere, a full path, a website or code. The file is written at once; an open note that was saved stays saved, and your unsaved changes stay unsaved. If the links cannot be written, the note goes back where it was; if another program changed the file meanwhile, it moves with its links as they are.

After a drag, encre looks in the other Markdown notes of the folder shown, and of its folders, for links to what moved: a note, a folder, a picture or any file. For a folder, it also looks at the links of its own notes to what is outside. If some no longer lead there, the bottom bar asks once: `japon.md has moved: update 4 links in 3 notes? (y)es, (n)o`. No other note is written before you answer; N or Escape leaves the links as they are. Any other key or a click closes the question and does its usual work. If you typed or clicked before the question could show, encre does not ask: the bar tells how many notes still lead to the old place. In both cases Ctrl+Space in a Markdown note has **Update the links to japon.md**, until it is done or something else moves. If you drag it back, encre asks again and gives the addresses back.

After a rename in the panel it does the same: `japon.md is now tokyo.md: update 3 links in 3 notes? (y)es, (n)o`. Links of the renamed note to itself count too, and nothing in it changes without your yes. Only the address changes, and in it only the name: the text of a link stays, even when it is the old name, so `[japon](japon.md)` becomes `[japon](tokyo.md)`. A link that already led nowhere under the new name is left alone. When only capitals change, encre asks on a disk that tells them apart, as on Linux; elsewhere the links still lead there. Give the old name back, and encre asks again.

Each note is read again just before it is written, and the bar names one that could not be written; the others are done. Hidden folders, `node_modules`, notes over 5 MB and notes outside the folder shown are left alone. encre says so when it could not look at everything. Links stay as they are when you bin, or save under another name. **Rename the picture**, in the Ctrl+Space menu, updates the open text only.

encre asks before the bin, and never deletes for good. A folder goes there whole, with all that is in it, and the question tells how many files that is; when the bin cannot take it, all stays in its place. A link to a folder goes alone. Your home folder, the bin, the folders that hold them and the folder that the panel shows stay as they are.

Drag its right edge, which shows a line under the mouse, to make it wider or narrower, from 14 columns to half of the window. encre keeps that width; a double click on the edge gives the usual one back.

`encreui ~/notes` opens a folder, and so does **File → Open a folder…**: the panel then shows for that time only.

### The headings beside the text

In the window, F5 or **View → Headings** shows the headings of a Markdown note at the right of its text: a small stroke for each, shorter for the deeper ones, with the one where you are in colour. Move the mouse over them to read them, and click one to go there; the wheel goes through a long list. encre starts without them, and keeps your last choice. They need about 50 columns of text.

![The headings of a note open under the mouse at the right of the window](docs/headings.png)

### Searching the folder

**Edit → Find in the folder…** searches the folder shown and its subfolders when it contains the open text or when the text has no file. Otherwise it starts from the text's folder. Ctrl+O uses the same folder for name matches.

### Updates

Once a day, encre asks GitHub for the number of its last version, after your text is on the screen. When there is a new one, a line at the bottom says so, once, and **Help → Install encre X.Y.Z** puts it in place for the next time you open it.

**Updates**, in the [settings](#settings), changes that: *Tell me* (as above), *Install them* by itself, or *Do nothing*. `encre --update` does it from the terminal, and so does the line that installed encre.

The [changelog](CHANGELOG.md) tells what each version brings. Only a copy put in place by the installer looks for updates by itself. The one you build does not.

### Remove it

```sh
sh ~/.local/share/encre/install.sh --uninstall
```

On Windows:

```powershell
powershell -ExecutionPolicy Bypass -File "$env:LOCALAPPDATA\Programs\encre\install.ps1" -Uninstall
```

Your settings stay.

### From the source

You need [Blood](https://github.com/anomalyco/blood) 0.0.29.

```sh
git clone https://github.com/MaxDbll/encre
cd encre
blood build -o ./encre
mkdir -p ~/.local/bin
ln -sf "$PWD/encre" ~/.local/bin/
```

The window is in `desktop`. `release.sh` and `release.ps1` show how to build it on each system.

### What some features need

In a terminal, pictures need Kitty or Ghostty; the window shows them everywhere. Copy and paste in the terminal use `wl-clipboard` on Wayland and the system clipboard on macOS and Windows. The window can paste copied pictures on macOS, Windows and Wayland (with `wl-clipboard`). Pictures from the web and updates use `curl`, which macOS and Windows have.

On Linux, the window takes the letters and emoji that its font lacks from the other fonts of your computer, which it finds with `fc-match` (Fontconfig). Install *Noto Sans CJK* for Chinese, Japanese and Korean. A thin box stands for what no font has.

Emoji show in their colours when the computer has a colour font, such as *Noto Color Emoji*, and `pango-view`, which is in the package `pango` on Fedora and Arch and `pango1.0-tools` on Debian and Ubuntu. Without them, emoji are in one colour: *Noto Emoji*, the one-colour font, has the best ones.

## Speed

encre 0.4.0 on one PC (Ryzen 7 5800X, GeForce RTX 3060, Fedora 45), each editor without the user's settings. Medians; the best figures are in bold.

**In the terminal**, against nano 9.2 and `vi` (Vim 9.2, the minimal one):

| | encre | nano | vi |
|---|---:|---:|---:|
| Open a small file | **2.3 ms** | 3.3 ms | 3.4 ms |
| Open 10 MB | 22 ms | 51 ms | **14 ms** |
| Open 100 MB | 191 ms | 467 ms | **102 ms** |
| Find a word at the end of 100 MB | **14 ms** | 431 ms | 75 ms |
| Go to the end of 100 MB | 0.28 ms | 0.26 ms | **0.21 ms** |
| Replace 130,000 words | 66 ms | 103 ms | **52 ms** |
| Save 10 MB | **14 ms** | 27 ms | 31 ms |
| Show a letter typed | 0.22 ms | **0.04 ms** | 0.08 ms |
| Memory, with 100 MB open | 180 MB | 205 MB | **111 MB** |

**In its window**, with a short note:

| | Open the note | Show a letter typed | Memory |
|---|---:|---:|---:|
| **encre** | **267 ms** | 11 ms | 80 MB |
| GNOME Text Editor 51.0 | 405 ms | 12 ms | **71 MB** |
| Zed 1.33.0 | 480 ms | 10 ms | 274 MB |
| Obsidian 1.16.2 | 730 ms | **9 ms** | 410 MB at most |
| VS Code 1.151.1 | 1373 ms | **9 ms** | 1267 MB |

Some of these editors do far more than encre, which is part of the difference. The two scripts are in [`bench/`](bench), to try on your machine.

## Menus

Click the ≡ at the left of the top row, or press F2 (F10 works too, where the terminal does not keep it). The menu bar shows in its place; Escape, or a click elsewhere, closes it. **Menu bar**, in the [settings](#settings), keeps the bar in sight, or shows it when the mouse is on the top row.

In the window, rest the mouse on the ≡ or the folder panel button to see its shortcut.

The **View** menu has what changes often: the Markdown marks, the line numbers, the full path and the file type, and in the window the folder panel, the headings, the text size and the colours. **View → Settings…** opens [all the settings](#settings).

Ctrl+Shift+P finds any command of the menus, and any setting, by its name. **View → Colours** changes those of the window: Encre dark or light, Catppuccin, Tokyo Night or Nord.

![The View menu over Encre light, then Catppuccin, Tokyo Night and Nord](docs/themes.png)

## Shortcuts

F1 shows the main ones inside encre, with its version. `encre --version` prints it too. The **Help** menu also leads to this page, to the release notes and to a new issue on GitHub, looks for a new version, and tells the version, the license and where the settings are.

### Files

| Keys | Action |
|---|---|
| Ctrl+Shift+P | all the commands: type a few letters of one (where the terminal does not tell it from Ctrl+P, press Ctrl+P then `>`) |
| Ctrl+N, Ctrl+O, Ctrl+R | new text, open a file, recent files |
| Ctrl+Tab | back to the previous file |
| F4 | show or hide the files of the folder, in the window |
| F5 | show or hide the headings of the note at the right of its text, in the window |
| Ctrl+, (Cmd+, on macOS) | the settings, in the window |
| Ctrl+S, Ctrl+Shift+S | save, save under another name |
| Ctrl+Q or Ctrl+W | quit |

In Ctrl+O, type part of a name to open a file from the folder or its subfolders. Words can match the name or its folder, in any order, with or without accents.

To save under a name, type it and pick the folder with the arrows, Tab or the mouse. A path works too, `~/notes/idea` for example, and notes get `.md` by themselves.

encre asks before it leaves a text with unsaved changes. A file opens again where the cursor was.

### Editing

Right-click the text to open its menu, or Control-click in the macOS window. A click inside the selection keeps it. A click elsewhere puts the cursor under the mouse. Cut and Copy appear when text is selected. Paste appears in the window and in terminals where encre can read the system clipboard.

On a Markdown selection, the menu also offers Bold, Italic and Link. On a link, it offers Open the link and Copy the address. In Markdown, More… opens the Ctrl+Space menu.

![The menu of a right click on two selected words: Copy, Cut, Paste, Select all, Bold, Italic, Link and More](docs/menu.png)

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
| Ctrl+F, then Enter or F3, Shift+F3 | find, next, previous; the bottom tells how many there are |
| Ctrl+F twice, or Ctrl+Shift+F where supported | find in the folder and its subfolders. Enter opens the selected match, and F3 finds the next one in that file. On macOS, use Cmd+F twice in the window or the Edit menu |
| Ctrl+H, or Tab while finding | replace: Enter does one and shows the next, Ctrl+A does them all |
| Ctrl+G, Ctrl+P | go to a line, go to a heading |

### Markdown

| Keys | Action |
|---|---|
| Ctrl+Space | insert a table, to-do box, code block, quote, alert, heading, link, footnote, table of contents… |
| Ctrl+Space, then `alert` | choose Note, Tip, Important, Warning or Caution: around the line or the selected lines, or for the whole quote the cursor is in. In an alert, it changes its type |
| Ctrl+Space, then `footnote` | put `[^1]`, or the next free number, at the cursor and go write the note at the end of the text. One Ctrl+Z takes both back |
| Ctrl+Space, then `contents` | insert a table of contents after the line: links to the titles of the note, which encre [keeps right](#a-table-of-contents) at each save |
| Ctrl+Space, then `link` | type or paste the address, then press Enter to use the selection or the address as the link text |
| Enter, Tab, Shift+Tab in a link or picture | Enter and Tab select the address, then move after the link. Shift+Tab from the address selects the text |
| Alt+Shift+F (Cmd+Shift+F in the window on macOS), or Edit → Format | format the whole text: tables lined up, one empty line around titles, no stray blanks. What the text means stays, and one Ctrl+Z gives it back |
| Ctrl+B, Ctrl+I | bold, italic |
| Ctrl+T, or a click on the box | tick a to-do |
| Enter, Tab in a list | continue the list (an empty item ends it), make a sub-item |
| Tab, Shift+Tab in a table | next and previous cell; columns line up again, and a row is added after the last. A table edited in any other way lines up in the file once the cursor is past the line under it, or above it: one Ctrl+Z takes only that back |
| Enter in a table cell | line up the columns and select the cell below in the same column, or leave the table after an empty line |
| Shift+Enter in a table cell | insert `<br>` at the cursor or after the selected cell's text (requires a terminal that reports Shift+Enter, or the window) |
| Ctrl+Space, then `image` | pick a picture from your folders; type `~/` or `/` to jump |
| Ctrl+Space then Enter on a local picture | rename the file, update its links, and save the text if it already has a file |
| Ctrl+Space or a right click on a picture from another folder | `Copy next to the file`: a copy goes beside the text under a free name, and the link leads there. The first picture stays |
| Ctrl+V (Cmd+V on macOS) with a copied picture, or drop a picture file | insert the picture. A clipboard paste takes text first, or saves the picture as a PNG beside the Markdown file. Without a file yet, encre keeps the picture [until you save](#unsaved-text) |
| Ctrl+Space then Enter in a table, or a right click | add, delete, move or align its rows and columns, or format it |
| Alt+←/→ (Option on a Mac) on a picture | make it smaller or larger; the width is kept in the text, as `![name\|400](photo.png)` |
| A click under a web picture | load it |
| Ctrl+click on a link (Cmd+click in the macOS window), or Alt+Enter in it | open it in your browser or in encre. In the window, the pointer is a hand while you hold the modifier over a link |
| Ctrl+E | show or hide the marks, as `**` and `>`. The `#` of titles stay |

### A table of contents

Ctrl+Space, then `contents`, `toc` or `plan`, inserts a list of links to the titles of the note, under the comment `<!-- toc -->`. The links work in encre and on GitHub, also for two titles with the same words. The name of the note (its only `#` title, at the top), the title right above the list and titles of level 5 and 6 are left out.

When you save, encre writes the list again if a title changed. Ctrl+Z takes back the list alone, and encre then leaves it as it is until a title changes again. Inserting one with the cursor in the list makes it again at once.

Without that comment, encre never touches a list of links. Remove the line to keep a list as it is.

### Mouse

Click, drag, double-click for a word, triple-click for a line, Shift+click, wheel. Click the title to switch between the file name and its full path. Click the file type, at the top right in a terminal and at the bottom right in the window, or press Ctrl+Shift+L, to change it. A text without a name is Markdown.

## Settings

**View → Settings…** opens a page with all of them, in four groups. In the window, Ctrl+, opens it too (Cmd+, on macOS).

| Group | Settings |
|---|---|
| Text | font, text size, text width, line spacing, Markdown marks, line numbers |
| Appearance | colours, menu bar, folder panel, headings, smooth motion, full path |
| Info shown | where the line, column, file type and number of words show, and which of them |
| General | language of the interface (English or French), updates, hint at start |

In a terminal, the font, the size, the width, the line spacing, the colours, the folder panel, the headings and the smooth motion have no row: they are the terminal's, or for the window only. encre follows the language of your system until you choose.

A choice applies at once and the page stays open, with some of your text in sight, so that you can change several in a row.

| Keys | Action |
|---|---|
| a few letters | narrow the page to the settings with that name, in English or in French |
| ↑/↓, or the wheel | go from one to the next |
| Space, Enter or a click on a box | turn it on or off (once you have typed something, Space goes on with it) |
| ←/→ | the previous or the next value |
| Enter or a click on a choice | its list; Escape or ← comes back to the page |
| Escape | empty the search, then close the page; a click outside closes it at once |

**Font** lists the fixed-width fonts installed on your computer. Type a few letters to narrow the list. The window uses the new font as soon as you choose it. *The system's* is the first choice and the default. Italic text takes the italic of the font; on Linux, when it has none, its own letters are made to lean.

The choices are kept in `~/.config/encre/config` (on Windows, `%APPDATA%\encre\config`), which you can also edit:

```
infos = top
window-infos = bottom
show = line total column type
words = on
bar = burger
numbers = on
hint = on
marks = on
glide = on
size = 14
width = 120
spacing = airy
colours = dark
folder = off
headings = off
language = en
updates = tell
```

- `infos`: where the line, the column and the others show in a terminal: `top`, `bottom` or `hidden`
- `window-infos`: the same for the window, at the bottom until you choose
- `show`: leave a word out to hide it; `total` is the number of lines
- `bar`: the menu bar: `burger` for a ≡ that opens it, `always`, or `hover` to show it when the mouse is on the top row
- `numbers`: `on` or `off`, the line numbers on the left
- `hint`: `on` shows the main keys at the bottom when encre starts, until the first key or click
- `marks`: `on` keeps `#`, `**` and the others in sight, in grey; with `off`, only the line you are on shows them, and titles keep their `#`
- `glide`: `on` lets the cursor glide, the folder panel slide open and shut, and the text scroll smoothly in the window
- `words`: `on` shows how many words the text has, and the selection of it; not for code, nor past 20 MB
- `colours`: the colours of the window: `system` for light or dark as your system goes, `dark`, `light`, `catppuccin`, `tokyo-night` or `nord`; a terminal keeps its own
- `folder`: `on` shows the panel of the folder when the window opens
- `folder-width`: how many columns this panel has, from 14 to 400, but half of the window at most; without this line, 28, or a third of a small window
- `headings`: `on` shows the headings of a note at the right of its text, in the window
- `size`: the size of the text in the window, from 8 to 32
- `font`: an installed fixed-width family for the window, for example `font = Liberation Mono`. Omit this line to use the system font. If the saved family is unavailable, the window uses the system font until that family is available again.
- `width`: how many characters a line of Markdown has at most in the window, from 40 to 400, or `full`; the text is in the middle, and code keeps all the width
- `spacing`: the room between the lines in the window: `tight`, `airy` or `wide`
- `language`: `en` or `fr`
- `updates`: `tell`, `install` or `off`

The last 10 files, with the place of the cursor, are kept in `~/.local/state/encre/recents` (on Windows, `%LOCALAPPDATA%\encre\recents`). The last 5 folders are in `folders`, beside it. Ctrl+R lists them under the files: choosing one shows it in the folder panel, or lists its files in a terminal. The panel goes back to a folder you chose, other than your home folder, for every file under it, subfolders too. "Clear this list" there empties both.

The colours of `encre-window` are in `window/kitty.conf`, after blood-lang.org. In any other terminal, encre uses the colours of that terminal.

### Unsaved text

encre copies the text you have not saved two seconds after your last key, and every ten seconds while you keep typing (less often for a text of tens of megabytes). After a crash or a power cut, open the same file again: the text is back, and Ctrl+Z returns to the file as it was. A text without a name comes back when you open encre without a file.

The copies are in `~/.local/state/encre/unsaved` (on Windows, `%LOCALAPPDATA%\encre\unsaved`), readable by you alone on Linux and macOS. A copy goes away when you save, or when you choose not to.

A picture pasted in a text without a file waits in the same folder, readable by you alone too, and comes back with the text. The first save writes it beside the file, as `notes-image-1.png` for `notes.md`, and corrects its link. The kept picture goes away when you leave the text, so Ctrl+Z still shows it until then. If it cannot be written beside the file, encre says so, saves the text, and keeps the picture as long as the file links to it.

### A file changed elsewhere

When another program changes the open file, as a sync, git or another editor does, encre shows the new text within about three seconds and tells you so. Ctrl+Z gives the former text back.

If you have unsaved changes, encre leaves your text alone and says that the file changed. Ctrl+S then asks: keep your text, which replaces the one on disk, or take the one on disk, and Ctrl+Z brings yours back. If the file is gone, its text stays in the window as unsaved, and Ctrl+S puts the file back.

File → Reload from disk takes the text on disk at once.

## Development

```sh
blood check
blood test
bench/startup.py FILE WORD 30 ./encre vi nano   # time to open; WORD is on the first screen of FILE
bench/terminal.py ./encre                       # against nano and vi; needs pyte
bench/window.py dist/encre/encre-desktop        # against other windows, on Linux; needs gamescope, xdotool and numpy
```

GitHub builds and tries the three systems at each push. The trials install encre, then update it from inside.

To release a version, change its number in `package.blood`, `desktop/package.blood` and `VERSION` (`editor.blood`), add its lines to `CHANGELOG.md`, then tag the commit and push the tag: `git tag -a vX.Y.Z -m "encre X.Y.Z"`. New features raise the middle number, fixes alone the last one. GitHub then prepares a draft release with the three archives, and nobody is told about it until you publish it. `./release.sh` (Linux and macOS) and `release.ps1` (Windows) build the archive of one system; on Linux, the first time needs Podman or apt.

<details>
<summary>What each file has</summary>

| File | Content |
|---|---|
| `doc.blood` | the text and its history, without anything of the terminal |
| `editor.blood` | the state, edits, keys and mouse |
| `screen.blood` | cutting lines into rows, and drawing |
| `files.blood` | opening, saving, folders and recent files |
| `side.blood`, `desktop/side.blood`, `desktop/drag.blood` | the panel of the folder, its drawing in the window, and what one drags there |
| `unsaved.blood` | the copies of what is not saved |
| `disk.blood` | the open file changed by another program |
| `menus.blood` | the menu bar, the lists and the page of shortcuts |
| `shortcuts.blood` | how shortcuts are written in the window on macOS |
| `settings_page.blood` | the page of settings |
| `settings.blood` | what the menus choose, and its file |
| `update.blood` | new versions |
| `markdown.blood` | help with writing Markdown, and the insert menu |
| `tables.blood` | drawn Markdown tables and their source positions |
| `format.blood` | formatting a whole Markdown text |
| `outline.blood`, `desktop/titles.blood` | the headings at the right of the text, and their drawing |
| `contents.blood` | a table of contents in a note, and the anchors of titles |
| `links.blood` | following links, and the list of headings |
| `seek.blood` | searching the folder, its names and its text |
| `moving.blood` | the links of a note that one drags to another folder |
| `mending.blood` | the links of the notes to what one dragged or renamed |
| `pictures.blood` | pictures under the text |
| `colours.blood` | syntax colours, Markdown included |
| `session.blood` | what goes on beside the keys: pictures from the web, other programs, files from the Finder |
| `paths.blood`, `windows.blood` | paths, and what is particular to Windows |
| `main.blood` | the terminal loop |
| `desktop/` | the window; its colours are in `themes.blood`, its menus in `sheets.blood`, what is particular to macOS in `mac.blood` |
| `install.sh`, `install.ps1` | the installers |

</details>

## License

[MIT](LICENSE)
