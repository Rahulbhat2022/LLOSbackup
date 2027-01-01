# Handoff: The Source, Core Rulebook

State on 1 January 2027. Read this first, then `Rulebook.md`.

## The goal

One cohesive rulebook for a homebrew d10 dice-pool game, to be **printed as a book**. The website (`../website/`) is the main rules source, and the older campaign drafts fill gaps.

- **On hold:** classes, subclasses, and backgrounds. Do not add them until Rahul says so.
- **Dropped:** ether rules. The system is becoming more general and less tied to one campaign.

## Files

| File | What it is |
|---|---|
| `Rulebook.md` | **The only place to edit text.** Rahul edits it live in Obsidian, so re-read it before every change and make small, exact edits. |
| `Rules Audit.md` | Contradictions (C codes), gaps (M codes), and loopholes (L codes). Section 0 lists what is settled. |
| `Audit details/` | The four original audit reports. They are older than the rulings below and still mention ether. |
| `latex/build.py` | Turns `Rulebook.md` into chapters and PDFs. |
| `latex/codex.sty` | All styling. |
| `latex/codex.tex` | The main LaTeX file. |
| `latex/chapters/` | Rewritten on every build. Never edit by hand. |
| `latex/The Source print.pdf` | Without notes, 69 pages. |
| `latex/The Source draft.pdf` | With notes, 74 pages. |

## Building

```
cd latex
python3 build.py
```

It takes roughly 20 to 30 seconds and reports pages, errors, and missing characters. The last build had 0 errors and 0 missing characters. After a layout change, look at the pages too: the report does not catch overlaps or nearly empty pages.

**Notes in the Markdown**

| Callout | Meaning | In the print PDF |
|---|---|---|
| `[!todo]` | Flavor or example to write | Hidden |
| `[!question]` | Open question | Hidden |
| `[!warning]` | Conflict or gap, with an audit code | Hidden |
| `[!info] From the drafts` | A real rule, still to be confirmed | Plain text |
| `[!scene]` | Short fiction | Shown |
| `[!sidebar] Title` | Framed note | Shown |
| `> **Example.**` | Example box. It cannot split across columns, so keep it short. | Shown |

**Things that have gone wrong before**

- A stray character at the very start of `codex.sty` causes "Missing \begin{document}".
- The large first letter spans 3 lines. In a part opening, the first paragraph must be at least that long, or the letter overlaps the next one.

## Style

- Gold for ordinary rules, blue for magic. Small suns mark the page numbers. There is no large art, by request.
- Title font: CinzelDecorative-Bold, chosen by Rahul. First letters: Konanur. Each is one line near the top of `codex.sty`.
- The flavor follows one party of five around a campfire, with a sixth bowl for a dead friend. Names: **Siobhan** (she), **Victor**, **Jack**, **John** (a paladin), and **Artyom** (all he). The friend has no name.
- Plain, warm writing with short sentences. Examples use the same characters and must follow the current rules.
- Part Two's opening shows the friend's death: held down, unable to react, killed by one poor blow. That story was written by Claude. Rahul has not commented on it yet.

## Rules Rahul has settled

**The roll**
- DC 2 to 10. Tens explode and can chain. Ones subtract, but never from a ten. Totals can go negative, which is a critical failure. All d10 rolls work this way except initiative.
- Contested checks: each side uses its most relevant skill. On a tie, the one attempting fails. The difference can become damage.

**Skills and advancement**
- Skills are not tied to attributes.
- Costs: attribute (new level)², skill × 2, art × 3, one step at a time. A session generally grants 1 to 3 PP.

**Turns and initiative**
- A round is 6 seconds. First movement is free, 10 meters.
- Initiative: 2d10 + Agility or Wits. Enemies win ties. Allies decide, then the higher Agility goes first, then a d10 each.
- Checks in combat: instinctive ones are free, active ones cost 1 action.
- Help: one ally adds dice equal to their points in the skill.

**Surprise and hiding**
- Each hidden character readies one attack or spell, and rolls initiative when they unleash it. Together, all of them hit an unaware enemy. Those who wait keep the action but may lose that advantage.
- Unaware creatures cannot take reactions, unless they have the Attentive feature.
- Hide needs cover level 1. Enemies become Distracted and must find you before they can target you, or attack blindly at a much higher DC.

**Defense**
- Dodge and Block are declared before the roll to hit. Damage and defense use DC 6.
- Dodge combines with nothing. Block combines only with Brace. Brace costs 0 AP.
- Strengthen Psyche rolls Composure or Resolve, + Focus. It stands alone, and it is the only reaction that works on mental, psychic, and fear effects.
- Other ways out: a fitting attribute + skill against a spell or effect. It usually costs a reaction and cannot be combined with Brace.
- Riposte is removed.

## Claude's suggestions, not yet confirmed

- **The skill list.** 26 skills, most renamed so they do not match D&D. Old and new names are in the note under the skill tables. Rahul has not settled on a list.
- **Situational reactions** cost 0.5 AP and work only against spells and effects, not weapons.
- **Hiding** rolls Agility + Sneaking. Searching rolls Wits + Awareness, and a tie keeps you hidden. Blind attacks have +3 DC, on top of Distracted.
- **Weapon class "Reach"** is a placeholder name.

## Questions waiting for Rahul

1. What are features like Attentive called? Ideas: Knacks (Claude's pick), Scars, Marks, Threads, Edges, Instincts.
2. Does Attentive do more than allow reactions while unaware?
3. If you wait during surprise, do you join the order in the same round or the next one?
4. The older rule lets you attack an unaware creature as a free action. Remove it? It may give a free extra attack.
5. What does Grappled do? Suggested: the same as Restrained.
6. What ends hiding, apart from being found? Suggested: leaving cover, attacking, or casting.
7. Is a hidden character's enemy Distracted against everyone, or only against them?
8. Should Awareness be a mental skill instead of a social one?
9. When does the difference in a contested check become damage?
10. Saves against charm and fear still use Resolve + Focus. Should Composure work there too?

## What to do next

**Biggest missing rules**
1. Wound capacity (C1). Every damage number depends on it.
2. Starting attributes and skills (M4).
3. Treating a wound without magic (M14). Wound Care is the natural skill.
4. Rest and recovery (M15), and regaining spell points (M18). The Rest heading is empty in print.
5. The casting roll and the threshold DC (M19, M20).
6. Undefined conditions (M28).

**Writing**
- The full round of combat example in chapter 5, the most important one left.
- "Spending it all" in chapter 4, and the flavor at the start of chapter 3.
- The rest are marked `[!todo]` in `Rulebook.md`.

**Offered, not approved**
- Fixing grammar in Rahul's own paragraphs in the opening and chapters 1 and 2.
- Updating the website. It still has the old initiative, skill names, Strengthen Psyche attribute, and unaware rules, and it lacks Hiding, Help, and Other ways out. Its shield-against-spells rule also differs from the book.

**Later**
- Recalculate the audit percentages, which use the old dice.
- Confirm or remove the rules marked "From the drafts".
- Before printing: tidy nearly empty pages (the cover table in chapter 4 sits alone), add bleed for the printer, and check the license for the decorative first letters, which does not mention printed books.

## Git and website

- **The rulebook, LaTeX, and website changes from these sessions are not committed.** Commit only when asked. `latex/fonts/` and the new PDFs are untracked and must be included, or the build will not work elsewhere.
- `website/rules.js` has three small approved changes about Strengthen Psyche and Block. They are local, and Rahul has to deploy them.
