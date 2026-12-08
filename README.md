# One Sentence That Fixes Coding Agents

Entry for the make.fun competition "One Sentence That Fixes Coding Agents".

## The entry

> Never declare a task done until you have run the project's own tests on your change and pasted the passing result — a fix you did not watch pass is a guess, not a fix.

Coding agents fail most often not by writing bad code, but by stopping
too early: they declare a task done after editing, without ever
verifying the change. This one sentence, dropped into a system prompt,
closes that broken verification loop — a fix only counts once the
project's own tests have been run on it and the passing result shown.

## How to run

```sh
python3 main.py
```

The program checks the entry is between 1 and 200 characters long,
then writes it to `/output/entry.txt`.

## License

MIT — see `LICENSE`.
