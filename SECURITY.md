# Security

This page covers encre in the terminal (`encre`), encre in its own window (`encreui`), the installers and the updates.

## Report a flaw

Please do not open a public issue. Report it privately, on GitHub: [Report a vulnerability](https://github.com/MaxDbll/encre/security/advisories/new).

Say which version you have (`encre --version`), your system, and how to see the flaw. A small file that shows it helps a lot.

## Versions

Fixes go into the next version. Only the [last one](https://github.com/MaxDbll/encre/releases/latest) gets them.

## Good to know

- encre is written in Blood, which its authors call pre-alpha.
- The installers and the updates compare each archive with the SHA-256 published beside it, over HTTPS. This finds a damaged download. The programs are not signed.
- By itself, encre only asks GitHub for the number of its last version, once a day. It installs it alone only if you chose so, and you can turn both off. Pictures from the web load when you click.
- encre keeps a copy of the text you have not saved, not encrypted, in your own folder ([where](README.md#unsaved-text)). It goes away when you save or choose not to. Pictures pasted in a text without a file are kept there too, until you leave the text. One that could not be written beside its file stays, with the path of that file, as long as the file links to it.
- encre starts other programs to copy and paste, to load pictures from the web, to open a link, a picture or a PDF, and to update itself.
