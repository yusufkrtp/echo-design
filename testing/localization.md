# Localization

Echo ships in Turkish and English. Turkish is the **source language**: the
key of every string is the Turkish text exactly as written in the game, and
English lives in a translation catalogue (a standard PO file). Turkish has
no catalogue of its own, so a Turkish player always sees the source text,
and the fallback language is Turkish.

## Workflow

1. Write the Turkish text in the game, marked for translation. Translate
   the **template**, then format: the template `LEVEL %d` is looked up
   first and the number filled in after. Never translate after formatting.
2. Percentages, decimals and uppercase go through small locale helpers
   (`%20` in Turkish, `20%` in English).
3. Sentences built from fragments with Turkish suffixes get one whole
   template each, so English can reorder.
4. Data tables (cards, boss rewards, maps, tutorial, ...) keep the Turkish
   text in the data and translate it at display time. Each table is marked
   with a comment that names its text fields, so the extractor sees it.
5. Run the extractor: it rewrites the template catalogue and merges it into
   the English catalogue (keeps existing translations and their notes, adds
   new strings empty, marks removed ones obsolete).
6. Translate the new English entries. Keep the same `%d` / `%s` / `%%`
   specifiers.
7. Run the smoke check (see below).

## The untranslated-string check

The smoke check has a localization suite. It swaps in a catalogue where
every string translates to "X", then looks at what the game displays. It
fails on:

- any display string that still has Turkish letters (it was never marked
  for translation, or it bypasses the translation call);
- mismatched format specifiers between a Turkish string and its English
  entry;
- a plural entry with an empty form, or a form whose specifiers differ from
  the source.

## Language setting

The language is read from the saved settings, falling back to the phone's
language (Turkish -> Turkish, anything else -> English). Settings > Game >
Language switches it; in the menu the screen is reloaded so text built at
runtime refreshes. Riddles have their own catalogue, which the extractor
skips.

## Context and plurals

- Same Turkish text, different English: the entry gets a context label, so
  one Turkish word can map to two English ones. Speaker names in dialogue
  are extracted automatically with their own context.
- Counts that can be 1 use plural entries with two English forms (one, and
  everything else). Turkish uses the same text for both forms. Context on
  plural entries is not supported.
