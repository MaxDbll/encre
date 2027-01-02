# Changelog

What each version brings. The programs are on the [releases page](https://github.com/MaxDbll/encre/releases).

## Next

- **The Ctrl+Space menu stays in one place**: its first line no longer jumps to the other side of the cursor while you type. The list of `Image file…` and the one of the table open on that same line, near the cursor, and the list of pictures no longer covers the folder panel when the text has room for it.
- A deep folder is cut on the left in the list of pictures, so that `Image from` always shows.

## 0.12.0 (2027-01-01)

- **Right-click the text** in the window or terminal for editing actions. A selection offers Cut and Copy and, in Markdown, Bold, Italic and Link. Right-click a link to open it or copy its address. Tables and pictures from another folder still offer their own actions.
- **Less empty room at the bottom of the window**: one more line of text and of the folder panel shows as soon as it fits.
- **A larger triangle before the folders** of the folder panel. It turns smoothly as a folder opens or closes.

## 0.11.0 (2027-01-01)

- **A table of contents** in a note: Ctrl+Space or the Insert menu writes links to its titles, and encre keeps them right at each save. Ctrl+Z takes back the list alone. The links work on GitHub too.
- **A link to the second of two titles with the same words**, as `#notes-1`, now goes to that one. Links to titles follow the names GitHub gives them.
- **Larger checkboxes** in the window, in notes with the Markdown marks hidden, in the View menu and in Settings. They follow the text size and use the colour of the theme, and the pointer is a hand over those of a note.
- **With Ctrl down (Cmd on macOS), the pointer is a hand over a link**, in the window: a click opens it.
- **Drag the scroll bar** at the right of the text, in the window, to go through a long note fast. It shows when the mouse comes to it, and a click above or below it brings it there.
- **The headings of a note at the right of its text**, in the window: F5 or the View menu shows a small stroke for each, with the one where you are in colour. Under the mouse they become the headings themselves, and a click goes to one. Hidden until you ask for them.
- **Create, rename and bin folders from the folder panel**, as files: a right click, or Shift+N, R and Delete after F4. The open text follows a folder that is renamed, with its unsaved changes, and so do the recent files and folders. A folder goes to the bin of your system whole, after a question that tells how many files are in it.
- **Drag files and folders in the folder panel** to move them to another folder. The open text follows, with its unsaved changes, and encre never writes over a name that exists. A click there now acts as the button goes up.
- **The pictures and links of a note follow it** when you drag it to another folder: encre gives their relative addresses a new path, in the file and in the open text, and says how many.
- **The links of the other notes follow too**, when you drag a note, a folder or a picture in the folder panel: encre finds those that no longer lead there, asks once, and puts them right on a yes. If you went on typing, it does not ask, and Ctrl+Space keeps the offer.
- **Links follow a new name too**: after you rename a note, a folder or any file in the folder panel, encre asks the same question and gives the links the new name. Their text stays as you wrote it.
- **A save puts back the folder of a file too**, when both are gone from the disk.

## 0.10.0 (2027-01-01)

- Search the folder from Edit or with Ctrl+F twice, then open a match on its line.
- Type part of a file or folder name in Ctrl+O to find notes in subfolders.
- Ctrl+R lists the last folders too, under the recent files. The panel goes back to the one you chose for every file under it.
- **A file changed by another program** (a sync, git, another editor) shows its new text by itself. When you have unsaved changes, encre lets you choose between the two texts.
- The programs are about 10 % smaller, built with Blood 0.0.29.

## 0.9.0 (2026-12-31)

- **The text scrolls smoothly** in the window with the wheel, and follows the fingers on a touchpad where the system tells their moves (not on X11). Smooth motion in the settings turns it off, with the glide of the cursor and of the folder panel.
- **Shortcut hints on hover** for the ≡ (F2) and the folder panel button (F4) in the window.
- **The files of the folder beside the text**, in the window: F4, the button beside the ≡ or the View menu slides them in and out, and a click opens one. The text wraps for its new width as the slide starts. Folders unfold in place. A file from the recent ones shows its own folder, unless the list already has it. `encreui FOLDER` and File → Open a folder… show another folder. Drag its edge to change its width, which encre keeps; a double click gives the usual one back. Hidden until you ask for it.
- **Create, rename and bin files from the folder panel**: a right click, the + at its top, or N, R and Delete after F4. The name is typed in the list, never writes over another file, and the open text follows its own.
- **Italic leans in the window** with the system's font too, bold or not. The window uses the italic of the font when it has one. On Linux, the letters of a font without italic are made to lean.
- **A divider is a line** with the Markdown marks shown too. `---` shows when the cursor or the selection is on it.
- **Alerts and footnotes** are drawn when the marks are hidden: `> [!NOTE]` and the four others of GitHub show their name and colour, `[^1]` a small ¹. With the marks shown, the marks themselves take these colours.
- **Insert an alert or a footnote** with Ctrl+Space or the Insert menu. An alert goes around the line, the selected lines or the quote at the cursor. A footnote takes the next free number, and the cursor goes to the end of the text to write it.
- **Titles keep their `#`** when the marks are hidden, in grey, so that their level stays in sight.
- **Marks inside marks.** `**bold with *italic***`, and code and links inside bold, italic or struck text, show as they do on GitHub.
- **The wheel goes past a tall picture**, in the window and in a terminal. It could stay stuck on one.

## 0.8.0 (2026-12-31)

- **Shortcuts written the Mac way** in the window on macOS: `⌘N`, `⇧⌘S`, `⌥⏎` in the menus, the page of shortcuts and the messages. Those that macOS keeps for itself with Cmd are shown with the Control key, as `⌃H`. Cmd+click opens a link.
- **Every letter and emoji shows in the window on Linux** when a font of the computer has it, as in a terminal: Chinese, Korean, Thai, 🙂 or 🇫🇷, in the text, the title, the menus and the panels. Emoji are in their colours with `pango-view` and a colour font, and in one colour without. A thin box stands for what no font has.

## 0.7.0 (2026-12-31)

- **A text pointer** in the window, over the text and while dragging to select it.
- **Markdown tables** line up in both marks modes and show their source while you edit or select them. One you have edited lines up in the file once the cursor leaves it, and Ctrl+Z takes that back alone.

## 0.6.4 (2026-12-31)

- **A bigger ≡** in the window, easier to see. It follows the size of the text.
- **Enter in Markdown** moves down a table column and past the last row, or through a link or picture. Shift+Enter inserts a line break in a table cell.

## 0.6.3 (2026-12-31)

- **All the settings on one page**: View → Settings…, or Ctrl+, in the window (Cmd+, on macOS). It stays open while you change several, with the text beside it, and a few letters find one. The View menu keeps what changes often.
- **Choose the font of the window**: Font, in the settings, lists the fixed-width fonts installed on the computer. The system's comes first and stays the usual one.
- **A ≡ for the menus** at the left of the top row: a click shows the menu bar. Menu bar, in the settings, keeps the bar always visible, or shows it under the mouse as before.
- **Change several settings in a row**: a choice in the settings or in the View menu applies at once and leaves them open.
- **Format a whole Markdown text** with Alt+Shift+F or Edit → Format: tables lined up, one empty line around titles, no stray blanks. Code, HTML and what the text means stay as they are, and one Ctrl+Z gives it all back.
- **Copy a picture next to the file**: Ctrl+Space or a right click on a picture from another folder copies it beside the text under a free name, and corrects the link.
- **Signs typed with Option on macOS**, such as `|`, `[`, `{`, `~` and `\` on a French keyboard, are now written in the window, and so are accents typed with a dead key. Format is Cmd+Shift+F there.
- **Alt with a letter** no longer writes that letter in the window.

## 0.6.2 (2026-12-31)

- **Paste a picture before you save**: Ctrl+V shows it at once in a text without a file. The first save puts it beside the file, and it comes back with the text after a crash.
- **A save that was refused** because the file exists no longer hides the unsaved text after a crash: open that file to get it back.
- **Open a text from the Finder** on macOS, with "Open With" or a drop on the icon of encre in the Dock. It takes an empty window, or gets a new one: a text in progress stays where it is.
- **Menus go on floating** in the window after you open another file.

## 0.6.1 (2026-12-30)

- **Ctrl+V inserts a copied picture** in the window on macOS (Cmd+V too) and Windows, as on Linux.
- **Help → Release notes** opens what each version brings.

## 0.6.0 (2026-12-30)

In the window:

- **Text in a column** in the middle for Markdown, 120 characters wide or as you choose (View → Text width).
- **Line spacing**: tight, airy or very airy (View → Line spacing).
- **Menus that float**, with round corners, over the text.
- **A scroll bar** that shows while the text moves.
- **A cursor you can see** on the red of a title.
- **Colours as your system goes**, light or dark (View → Colours).
- **A main colour for each theme**: titles, links, cursor, menus and selected text are mauve in Catppuccin, blue in Tokyo Night and Nord, red in Encre.
- **Ctrl+V inserts a copied picture**, as in the terminal (Linux with Wayland, needs `wl-clipboard`).

Everywhere:

- **Links** ask for their address first (Ctrl+Space, then Link), and take their text from it or from the selection.
- **Tab in a link** or a picture goes to its address, then out of it. Shift+Tab goes back to the text.
- **Rename a picture** with Ctrl+Space on its line: its file changes name, its links follow and the text is saved.
- **A line under a new table** at the end of a text, to go on writing.

## 0.5.0 (2026-12-30)

- **Unsaved text comes back** after a crash or a power cut: open the same file again.
- **Five colour themes** in the window: Encre dark, Encre light, Catppuccin, Tokyo Night and Nord (View → Colours).
- **All the commands** with Ctrl+Shift+P, then a few letters.
- **Text size** in the window: Ctrl and `+`, `-` or `0`, or Ctrl and the wheel.
- **Counts**: the words of the text and of the selection, and the results of a search.

## 0.4.0 (2026-12-30)

- **A window**: `encreui` is the same editor without a terminal, with pictures everywhere and a cursor that glides.
- **Windows**: encre runs there, in the terminal and in its window.
- **An installer** for Linux, macOS and Windows, in one line.
- **Updates**: encre tells you when there is a new version, and Help → Install puts it in place.
- **A Help menu**: shortcuts, guide, a problem to report, updates and About.

## 0.3.0 (2026-12-30)

- **Replace**: Ctrl+H, or Tab while finding; one at a time or all at once.
- **Links**: Ctrl+click or Alt+Enter opens a website, a file or another note, at the heading the link names.
- **Headings**: Ctrl+P lists them.

## 0.2.0 (2026-12-30)

- **A program ready to run** on Linux, without Blood.
- **Tables**: add, move and remove rows and columns, and format them.
- **Pictures**: pick one from your folders with Ctrl+Space.
- **Save as** shows the folders, and pasting works in the lists.
- **Markdown marks** show in grey; Ctrl+E hides them.
- **macOS**: copy and paste with other applications.

## 0.1.0 (2026-12-29)

- The first version: a Markdown editor for the terminal, with menus, recent files, and French and English.
