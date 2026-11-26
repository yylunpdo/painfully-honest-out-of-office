# Painfully Honest Out-of-Office

[![Painfully Honest Out-of-Office bounty](https://make.fun/badge/u-po-pu-the-painfully-honest-out-of-office-63e7ca0b.svg)](https://make.fun/bounty/u-po-pu-the-painfully-honest-out-of-office-63e7ca0b?utm_source=github&utm_medium=readme&utm_campaign=makefun)
[![Rank on make.fun](https://make.fun/badge/u-po-pu-the-painfully-honest-out-of-office-63e7ca0b/yylunpdo/painfully-honest-out-of-office/rank.svg)](https://make.fun/bounty/u-po-pu-the-painfully-honest-out-of-office-63e7ca0b?utm_source=github&utm_medium=readme&utm_campaign=makefun)
[![Reward on make.fun](https://make.fun/badge/u-po-pu-the-painfully-honest-out-of-office-63e7ca0b/yylunpdo/painfully-honest-out-of-office/reward.svg)](https://make.fun/bounty/u-po-pu-the-painfully-honest-out-of-office-63e7ca0b?utm_source=github&utm_medium=readme&utm_campaign=makefun)

A make.fun entry for [The Painfully Honest Out-of-Office](https://make.fun/bounty/u-po-pu-the-painfully-honest-out-of-office-63e7ca0b?utm_source=github&utm_medium=readme&utm_campaign=makefun): one brutally honest but still polite out-of-office auto-reply, at most 200 characters.

## The line

> I'm away this week and will reply slowly - to be honest, I left because my inbox had become a second job, and I'll answer the truly urgent messages first. Thank you for understanding.

Honest about why the sender is really away (the inbox itself), polite enough that a manager would let it stand, and it names a concrete triage promise instead of a vague "I'll get back to you".

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Pure Python standard library, no dependencies. The program is deterministic: running it twice writes the exact same single line. The output is validated to be one line of 1–200 characters (`MAX_CHARS = 200` in `main.py`), a single non-blank line with no embedded newline, UTF-8 text.
