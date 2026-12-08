# Test results — Your Houseplant's One-Line Review of You

## Candidate scoring

20 original candidates, each scored 0–3 on plant voice, comic timing,
originality and economy (max 12). Bar to submit: 9/12. All candidates
are the Builder's own writing; none copies any existing line.

| # | Candidate | Chars | Voice | Timing | Originality | Economy | Total |
|---|-----------|------:|------:|-------:|------------:|--------:|------:|
| 1 | Performance review: shows up daily, waters quarterly, and still expects growth. I have lowered my expectations to match the light. | 130 | 3 | 2 | 2 | 2 | 9 |
| 2 | He rotates me every Sunday, like spinning a compass that always points at the same dark corner. | 95 | 2 | 2 | 3 | 2 | 9 |
| 3 | My window faces a brick wall, which is fine — I have learned to photosynthesize disappointment. | 95 | 3 | 3 | 3 | 2 | 11 |
| 4 | He dusts the shelves, the TV, the trophies. I am the only thing in this flat he lets gather dust, and I am the only thing alive. | 128 | 2 | 2 | 3 | 2 | 9 |
| 5 | He talks to me every morning. I have never once replied, and somehow I am still the best listener in this house. | 112 | 3 | 2 | 2 | 2 | 9 |
| 6 | He left for two weeks and asked the neighbour to water me. The neighbour watered the curtains. | 94 | 2 | 3 | 2 | 3 | 10 |
| 7 | Three years in the same pot. I have outgrown it, the soil, and frankly, his ambitions for me. | 93 | 3 | 2 | 3 | 3 | 11 |
| 8 | The plant across the street gets a south window. I get a shelf above the radiator and a man who calls that love. | 112 | 3 | 2 | 2 | 2 | 9 |
| 9 | He waters me like he is defusing a bomb: once, nervously, from three feet away, then never again. | 97 | 2 | 3 | 2 | 2 | 9 |
| 10 | I grew one new leaf this year. He photographed it, posted it, and took full credit. I did the work. | 99 | 3 | 3 | 3 | 2 | 11 |
| 11 | He bought me for the aesthetic. I have been performing photosynthesis in a windowless bathroom ever since. | 106 | 3 | 2 | 2 | 2 | 9 |
| 12 | Two stars. Great at buying me, terrible at keeping me alive. Would not recommend this caretaker to other plants. | 112 | 3 | 2 | 1 | 2 | 8 |
| 13 | I am not thriving. I am surviving out of spite, and the spite is the only thing he feeds regularly. | 99 | 3 | 2 | 2 | 2 | 9 |
| 14 | My light source is a bulb he leaves on for the cat. I am, technically, a houseplant of the lamp. | 96 | 3 | 2 | 3 | 2 | 10 |
| 15 | Pros: he never forgets my birthday. Cons: he does not know my birthday. Or my species. Or that I need water. | 108 | 2 | 2 | 2 | 2 | 8 |
| 16 | He calls me low-maintenance, which is his word for a plant he has trained to expect nothing. | 92 | 3 | 2 | 3 | 3 | 11 |
| 17 | I asked for sun. He gave me a grow light from a discount bin and a pep talk. The pep talk had more lumens. | 106 | 2 | 3 | 3 | 2 | 10 |
| 18 | He waters me when the leaves droop, which is like apologising only after the relationship is over. | 98 | 2 | 2 | 2 | 2 | 8 |
| 19 | My performance review of him: present in body, absent in watering can, excellent at telling guests I am thriving. | 113 | 3 | 2 | 2 | 2 | 9 |
| 20 | He moved me six times this year looking for the right spot. The right spot was the first one. I have the sunburn to prove it. | 125 | 3 | 2 | 3 | 2 | 10 |

Rejected below the bar (8/12): #12 (review format is a familiar shape),
#15 (leans on the generic thirst joke), #18 (apology metaphor is generic).

## Winner

**#16 — 11/12, 92 characters:**

> He calls me low-maintenance, which is his word for a plant he has trained to expect nothing.

Four candidates tied at 11/12 (#3, #7, #10, #16); the tie-break is fewest
characters, and #16 is the shortest at 92 (then #7 at 93, #3 at 95,
#10 at 99). It is also the smallest in bytes (92), which matches the
judge's own tie-break. Why it wins:

- **Plant voice 3:** first-person plant judging its human, in the plant's
  own words — "a plant he has trained".
- **Originality 3:** "low-maintenance" reframed as the caretaker's
  euphemism for neglect — a fresh observation, not the familiar
  "forgot to water me" joke.
- **Economy 3:** nothing removable at 92 characters; one concrete image,
  one clean landing.
- **Comic timing 2:** the landing "expect nothing" is clean, though the
  setup carries one clause more than the very best lines.

The top four use four different punchline shapes (brick-wall light,
repotting, new-leaf credit, low-maintenance label), so the pick is not
three variants of one joke.

## Local verification

- `main.py` run twice to two fresh output directories (each bind-mounted
  over the harness output path): both runs exit 0, outputs byte-identical.
- Output entry file: 92 bytes / 92 characters, valid UTF-8, no trailing
  newline, not only whitespace. Within the 1–199 character gate.
- `main.py` asserts before writing: 1–199 characters, not only
  whitespace, single line.
- Banned-call scan: no subprocess, socket, eval, exec or network calls;
  no secrets; syntax check passes.
- `main.py` reached its final content in two steps: initial write, then
  a second edit adding the gate assertions, with the two-run test
  re-run after the edit.
- Python used locally: 3.12.3 (Python 3.13 is not installed on this
  machine; the code uses only `pathlib` from the standard library and
  is compatible with 3.13, which the grader runs).
