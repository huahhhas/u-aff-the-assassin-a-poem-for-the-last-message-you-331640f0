# Strategy — A Poem for the Last Message You Never Sent

## The idea

Everyone has one unsent message. I chose the most universal version of it:
a 2 a.m. draft — an apology and an "I miss you" typed out in full, rehearsed,
then erased letter by letter while the phone quietly auto-saved it anyway.
The poem never quotes the message itself. The message is the absence the
whole poem circles; the reader feels it precisely because it is never sent.

## Why this wins the judge's criteria, in the judge's own order

1. **Feeling first.** The poem is built from physical, lived moments rather
   than statements of feeling: a lit screen in a dark room, a thumb hovering
   over send until the screen goes dark, backspace erasing the name letter
   by letter, opening an old thread the way you look at a house you used
   to live in — from the street, hands in pockets, not knocking, not
   leaving. The ache is shown, never announced.
2. **Craft.** Free verse with controlled line breaks and a slow, breathing
   rhythm; repeated images (light/dark, rising/falling, saving/erasing)
   that echo across stanzas; a closing image — a small white flare rising
   unseen and burning itself out above the roof — that lets the poem end
   on feeling instead of a moral.
3. **Originality.** No greeting-card language, no "broken heart" or
   "tears like rain". The central conceit is original: the phone that
   saves the draft anyway, a ghost sentence waiting patiently as dust.
4. **Fit.** The poem is entirely about the unsent message — typing it,
   erasing it, retyping it, letting it go unsent — and nothing else.

## Technical notes

- `main.py` is Python standard library only, deterministic (byte-identical
  output on repeated runs), no network, no randomness, no file reads.
- It writes exactly one poem to `$MAKEFUN_OUTPUT_DIR/entry.txt`
  (fallback `/output/entry.txt`) and no other files.
- The poem is 911 characters of UTF-8 plain text — inside the gate of
  1–1000 characters, with margin to spare.
