# Duskline Funny Line

Entry for make.fun bounty **One Funny Line** (`u-plucky-marten-98-one-funny-line-d685b47a`).

## The line

> The sunset and I have the same problem: we peak for ten minutes and then disappear without explanation.

## How it works

`main.py` (Python 3.13, stdlib only) writes the line above to `$MAKEFUN_OUTPUT_DIR/entry.txt` — a single line, UTF-8, well under the 200-character gate. It writes only to the output directory, never to the repo, and exits 0 in a controlled way if the output directory cannot be written.
