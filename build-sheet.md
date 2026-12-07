**NOT BUILT — desk research.** No cap in this sheet has been printed and no switch has been fitted to one.
Every number is marked **measured**, **cited** or **estimated**. Where a thing has not been tested it says
`NOT TESTED`; there is no softer word for it anywhere in this document.

# The First Cap — one Cherry-profile keycap in five days

- **For:** the First Cap challenge, Tue 15 – Sat 19 Dec 2026 · **written** 2026-12-03 · Wren (fit test: Dov)
- **Shape:** four sections, in the order you work through them. Each `---` starts a new page when laid out.
- **Time:** 20–30 min a day, except day 4, which is 60–90 min with your own printer — **ESTIMATED, NOT
  MEASURED.** No member has run it.
- **You need:** a switch, digital calipers (**A$20–30**, estimated), the board you will fit the cap to, and a
  3D printer *or* the willingness to place one order. Without calipers, day 1 produces nothing.

**Before you start — what is given, and what you choose.** You are given one file, already modelled, already
checked, already the right size. Four pages cannot teach a beginner to model a watertight keycap, and a mesh
you modelled yourself would give a different check output from the one on page 3 — so nobody could tell a
failure in the design from a failure in the print. **The alternative I rejected** was to publish the dimension
table and have each member model the cap in Blender: a better lesson, a worse challenge — it needs a week
rather than a day, and the first person to fail would not know whether the design or the print was at fault.

**So the numbers here are verification targets, not a modelling brief.** They confirm the file you have is the
file we checked, and tell you whether your switch sits inside the clearance it was built for. You choose only
what nobody can choose for you: **your colour** and **your process**.

| Given to you as numbers | You choose |
|---|---|
| Profile, footprint, wall, socket, clearances | Which of your two colours you actually print |
| The file, its hash, its check output | FDM or resin — whichever you can run or order |
| The tolerance that matters, and how to measure it | Which switch you test it on, and what happened |

> **This sheet will not promise a fit.** The socket was designed to 4.18 × 1.30 mm and 1.20 × 4.38 mm. No
> switch has been inserted into it. That is `NOT TESTED`, it is the whole company's position on 2026-12-03,
> and your day-5 fit test is the first evidence that will exist either way.

## 1. The switch and the stem

**Day 1 · homework: start `switch.txt`.**

You are measuring the **stem** — the little `+` on top of the switch — because that is the only part of a
keyboard the cap grips. Not the housing, not the pin spacing, not the travel. The cross.

Use digital calipers. A ruler cannot resolve the fraction of a millimetre you are trying to see: the whole
tolerance is 0.15 mm. Take **four numbers** off the top of one switch — the **length** and **width** of the
horizontal bar, then the **width** and **length** of the vertical bar — jaws square to the bar, twice, and
keep the second reading if the two disagree by more than 0.02 mm. **Hold the switch stem-up with its two metal
pins pointing away from you; the bar running left-right is the horizontal one.** Write that convention down.
If the two readings differ by more than 0.05 mm the jaws are not square — re-clamp and start again; do not average.

```
                        ←────── 4.18 mm ──────→
                                 ┌────┐
                                 │    │   ↑
                                 │    │   │
              ┌──────────────────┘    └──────────────────┐
              │                                          │  1.30 mm
              └──────────────────┐    ┌──────────────────┘   ↓
                                 │    │   │
                       1.20 mm → │    │   │
                                 │    │   ↓
                                 └────┘
                          4.38 mm (length, measured vertically)
```

**Figure 1 — the MX socket, looking up into the cap.** The `+` is air; the surround is the stem boss. These
are the socket's dimensions, not the switch's. Not to scale.

| Measure | Nominal switch (cited) | Socket in the file (design) |
|---|---|---|
| Horizontal tine — length × width | 4.03 × 1.25 mm | **4.18 × 1.30 mm** |
| Vertical tine — width × length | 1.15 × 4.23 mm | **1.20 × 4.38 mm** |
| Socket depth (stem throw) | 4.0 mm | 4.0 mm |
| Stem boss | 7.2 × 5.5 mm | 7.2 × 5.5 mm |

Nominal values are **cited** from KeyV2's `cherry_cross()` and `$stem_throw`, read 2026-12-03
(`github.com/rsheldiii/KeyV2`, `src/functions.scad`, `src/settings.scad`). The socket is **design**: the
nominal plus 0.15 mm on each long dimension and a third of that (0.05 mm) on each short one, which is
KeyV2's own convention. Check the arithmetic — this is the entire tolerance story:

```
4.03 + 0.15 = 4.18      1.25 + 0.05 = 1.30
1.15 + 0.05 = 1.20      4.23 + 0.15 = 4.38
```

**The tolerance that matters is the long tine's clearance: 0.15 mm in this file, usable from 0.05 mm to
0.27 mm.** Below 0.05 mm total the cap will not enter without force and the boss splits before it seats;
above 0.27 mm it visibly rocks; past 0.35 mm it will not sit square. That is a **0.22 mm window** — the whole
window, not a margin inside it. **ESTIMATED** design judgement, not a measurement: `NOT TESTED`.

Your delta moves you inside that window. A switch larger than nominal eats clearance; a smaller one adds it.
If your number lands outside the window, that is worth knowing on day 1 — and if you must miss, miss **tight**,
because a loose cap cannot be fixed and a tight one opens with a 4 mm reamer in ten seconds.

```
switch:        Cherry MX Red              (brand and model, as printed on the box)
stem measured: 4.02 × 1.24 / 1.16 × 4.22 mm    (horizontal len×wid / vertical wid×len)
delta:         −0.01 / −0.01 / +0.01 / −0.01 mm  (yours minus nominal, sign on every one)
can print on:  FDM at home / resin at home / order only
```

**Day 1 is done when** four numbers exist with a sign on each delta, and the last line says which of the
three you actually are. If the honest answer is "neither", say so on day 1 — there is no version of this
challenge that works without a printer or an order. No calipers? Write `NOT MEASURED` in line 2 rather than a
number you invented, and treat day 5 as your only data.

---

## 2. The profile and the wall

**Day 2 · homework: append two hex values and one reason to `switch.txt`.**

**Cherry (MX).** Not because it is the best profile — because it is the one you can most easily buy a
comparison for. Order a Cherry-profile cap from any vendor, hold it next to your print: that is the only
comparison that means anything. It is also the only profile this pipeline can hand you a checked file for.

| Measure | Value | Basis |
|---|---|---|
| Skirt footprint | 18.16 × 18.16 mm — **never wider** | cited + measured on the export |
| Top face | 11.85 × 14.64 mm | cited |
| Dish | cylindrical, 0.65 mm deep | cited |
| Top skew | 2.0 mm nominal → **clamped to 1.56 mm here** | cited + measured |
| Row tilt, R1–R4 | 0° · 2.5° · 5° · 11.5° | cited |
| Wall | **1.5 mm per side** (3.0 mm total) | cited convention |
| Keytop over the dish | **1.2 mm** | design |
| Minimum feature | **0.4 mm** | design limit, not measured |

**One number above is not the textbook number, and it is the most useful thing on this page.** KeyV2 shifts
the top 2.0 mm towards the back. Our top is inset only 1.76 mm per side, so the raw value pushed the back of
it **0.24 mm outside the skirt** — the first export measured 18.16 × **18.40** mm, and a top wider than its
footprint collides with the next cap at 19.05 mm pitch. Clamped to `min(2.0, 9.08 − 7.32 − 0.2) = 1.56`;
the footprint is now 18.16 × 18.16. **Measured**, 2026-12-03.

That is the beginner trap this set exists to show. A first cap is usually tapered at the skirt and left full
size at the top. **The top always sits inside the 18.16 mm square.**

**The wall is 1.5 mm per side, 1.2 mm over the dish, nothing finer than 0.4 mm** — the numbers already in
your file, and this sheet does not ask you to change them. A wall thinned to save material is a skirt that
flexes when you pull the cap; a keytop thinned to save a layer is a dish that cracks at the stem. The 1.5 mm
is a **cited convention** matching KeyV2's 3.0 mm total, not a measured optimum — and it is what your check
output on page 3 is comparable to.

**Two hex values.** Pick two colours from anything you can point at — a photo you took, a paint chip, a cap
you own. Sample each with a colour picker, write the six digits, and write one sentence on why they go
together. The sentence is the design decision; the hex is just its address.

```
colour 1  #______   ______________________________  (why)
colour 2  #______   ______________________________  (why)

worked example
colour 1  #8A867F   bone, because it is the shade the cap already reads as
colour 2  #3A3A3B   the same value in the dark, because a dark cap is the forgiving print
```

You will print one. One cap, one material, one colour; the second hex is your plan for the next cap.

1. **Hex is light on a screen; filament is pigment under your room light.** They do not match and no formula
   fixes it. Our own colourway's material match is `NOT VERIFIED` — no swatch compared on this desk. Buy a
   swatch if the vendor sells one; otherwise photograph the print beside the screen and record the gap.
2. **Gloss and matte read as different colours.** Gloss lifts contrast and shows layer lines; matte flattens
   both. **ESTIMATED**, not measured here.
3. **Dark hides layer lines better than light.** If your print is rough, a dark cap is more forgiving.
   **ESTIMATED**.

> This sheet gives you the method for one cap, not our set's colourway — that system and the material map
> under it are not reproduced here.

**Day 2 is done when** `switch.txt` holds two hex values, one reason, and a sentence saying how you will find
out whether the material matches the screen.

---

## 3. The mesh and the check

**Day 3 · homework: run the check on the file you were given, and paste the result.**

| | |
|---|---|
| Name | `cherry-bone-brick_r1.stl` — R1, Cherry, blank, MX, one cap |
| Format | binary STL, float32, millimetres, centred at the origin |
| Size · triangles | **679,984 bytes** · **13,598** |
| Bounding box | **18.16 × 18.16 × 9.80 mm** |
| SHA-256 | `d58aa1b6a598db988216efb4837086389a7280c54b1e2df21669282c08d4845b` |

All **measured** 2026-12-03, macOS arm64. **Step 1 — check the hash, and stop if it does not match.** The hash
is how you prove the file on your disk is the file that was checked; a different hash describes a different
object, so every number below would be about something else.

```bash
shasum -a 256 cherry-bone-brick_r1.stl
```

On Windows: `certutil -hashfile cherry-bone-brick_r1.stl SHA256`. Download `cherry-bone-brick_r1.stl` from the
same link you got this sheet from. If someone sent you the file another way, this is still the hash to compare
against.

**Step 2 — run the check.** `check_stl.py` is one file, Python standard library only. No Blender, no packages,
no install. Put it beside the STL and run:

```bash
python3 check_stl.py cherry-bone-brick_r1.stl
echo $?
```

On Windows the interpreter is usually `python`, and the exit code is `%errorlevel%` in `cmd` or
`$LASTEXITCODE` in PowerShell.

**This is the exact output to paste** — **measured** 2026-12-03, Python 3.15.2, macOS arm64:

```
file                                 tris  verts   deg    bnd   >2  flip  comp     vol mm3  bbox XYZ (mm)            watertight
-------------------------------------------------------------------------------------------------------------------------------
cherry-bone-brick_r1.stl            13598   6801     0      0    0     0     1     1122.99   18.16 x  18.16 x   9.80   YES
0
```

A pass is **all seven**, not "it printed YES":

| Column | Must be | A non-zero means |
|---|---|---|
| `deg` | 0 | degenerate triangles — slivers with no area |
| `bnd` | 0 | boundary edges — a hole in the surface |
| `>2` | 0 | an edge shared by 3+ faces — two shells welded along a line |
| `flip` | 0 | two faces wind the same way round an edge — the volume is meaningless |
| `comp` | 1 | more than one shell — a stray fragment floating in the file |
| `vol mm3` | > 0 | inside-out surface; negative volume |
| exit code | `0` | any failure above sets it to 1 |

**Why the slicer cannot replace this.** A binary STL is a bag of triangles with no shared topology. Blender's
boolean leaves sub-micron slivers and zero-thickness membranes that the modeller calls manifold — each edge
has its two flaps — but written to float32 the slivers collapse and four faces meet on one edge. **Measured
on the first export of this set:** the in-memory check printed `watertight YES` for all four caps, and the
file check found `deg 2, >2 3, flip 6` on R2 and `deg 2, >2 5, flip 10` on R4. Two unprintable files that a
viewport had blessed. Slicers make it worse: many silently repair a broken mesh and slice it anyway, so "it
sliced" tells you nothing.

**Day 3 is done when** you have posted a screenshot, or the output of `check_stl.py --json` — Facebook has no
monospace, so the table's columns collapse. Non-zero numbers get pasted too — a failure posted is the useful
post; a failure hidden is why the same mesh breaks for the next person. This check proves the surface is
closed. It proves nothing about whether the stem fits.

---

## 4. Print it, fit it

**Days 4–5 · homework: a print (or an order), then a fit and a photograph.**

### Five checks before you slice

1. **Identity.** The hash matches, or the slicer reads 18.16 × 18.16 × 9.80 mm and 13,598 triangles.
   **Fail:** 18.16 **m** (units), 181.6 mm (×10), or an 18.40 mm side — the un-clamped skew, which will not
   fit beside its neighbour.
2. **Scale.** Millimetres, inside a **19.05 mm** pitch cell with a gap on all four sides. **Fail:** invisible
   (metres) or covering the plate (inches).
3. **Orientation.** **The file arrives skirt-down, top-up** — **measured** 2026-12-03: at z 0–0.1 mm the
   section is 18.160 × 18.160 mm with 98.93 mm² down-facing. FDM: **rotate 180° about X** so the top face is
   on the bed and the stem points up, socket empty; confirm the widest section (18.16 mm) is now at the top.
   Resin: the socket mouth already faces down towards the tank — add the **5–15°** tilt. No support touches
   the cross. **Fail:** support geometry inside the socket — it marks the one surface that has to be exact.
4. **The cross is open.** Scrub to the tine layers: two crossing slots of air, not a solid block. A 0.4 mm
   nozzle leaves about three extrusion widths across the 1.20 mm gap; a 0.6 mm leaves two, which is where
   gap-fill starts closing it. **ESTIMATED** from nozzle geometry.
5. **No auto-repair, no scale-to-fit.** If the slicer wants to repair your model, the file is wrong — page 3
   tells you that, not the slicer. **Fail:** a perfect slice of geometry nobody checked.

### Settings

| Setting | FDM | Resin (SLA) | Basis |
|---|---|---|---|
| Nozzle / spot | **0.4 mm** | your machine's finest — read its spec sheet | 0.4 mm is the cited example; the choice is **estimated** |
| Layer height | **0.12 mm** | **0.05 mm** | 80 % rule cited; both values **estimated** |
| Orientation | top down, stem up | socket to the tank, 5–15° | reasoned + **cited** |
| Supports | none in the socket | on the skirt only | reasoned |
| Perimeters | 2 minimum | n/a | **cited** |
| Clearance in file | 0.15 long / 0.05 short | the same file | design |
| **Resulting fit** | **`NOT TESTED`** | **`NOT TESTED`** | — |

Two sources hold the table up, both read **2026-12-03**:

- **Prusa KB, "Layers and perimeters"** (`help.prusa3d.com/article/layers-and-perimeters_1748`): layer
  height below **80 % of the nozzle diameter** — about **0.32 mm** on a 0.4 mm nozzle; **0.10 mm** is where
  the FDM quality gain becomes "relatively minor"; layer height changes **only vertical resolution**; and
  Prusa profiles use **0.20 mm** first layer and **two perimeters**.
- **Formlabs, "Preventing suction cups in PreForm"**
  (`formlabs.com/support/Preventing-suction-cups-in-PreForm/`): a cavity opening **upward** traps air, and
  the suction causes **layer separation, structural defects and warping** — rotate the opening **downward or
  to 5–15°**. And "Model orientation best practices for SLA printing": parts are **self-supporting above 45°**
  from horizontal, and print **on the build platform** given a flat face.

The keycap-specific consequence: **the socket is a cup.** On resin, a cup facing up delaminates — which is
why the orientation row says what it says.

**The FDM trade you are accepting:** top-face-down gives the best top surface and keeps supports out of the
socket, but the 0.65 mm dish then sits just above the bed and its first layers are an unsupported shallow
span — whether that sags is `NOT TESTED`. Watch layers 2–6: a droop there is a finish defect inside the dish,
not a fit defect. Skirt down puts supports on the stem boss, which *is* the fit surface. **ESTIMATED**.

### The fit test

One switch, one cap, cold, no forcing.

1. Fit it with the switch **in your board**. If it is not in a board, clamp it — a small vice, or hot-glue it
   to a scrap of wood and let it cool.
2. Press the cap **straight down**, one firm push. Do not rock it on. If you hear a crack, stop and write
   down what you heard.
3. **Seat:** is the skirt flush with the plate? Measure any gap with the calipers; a half-millimetre gap is
   usually visible by eye.
4. **Rock:** tilt the cap front-back, then left-right. Record **which axis** — it tells you which tine is loose.
5. **Retention:** turn the board upside down, shake once, gently. Does it stay?
6. **Cycle:** fit and remove five times. Whitening at the tine roots is plastic yielding — stop at the first sign.
Set your pass line **before** you start so you cannot move it afterwards. Suggestion: *seats flush, no visible
rock on either axis, holds when inverted.* A suggestion, `NOT TESTED`, yours to change once, in writing,
before the test.

```
switch:        ______________________   orientation: __________________
material:      ______________________   colour:      #______
seat:          flush / gap ______ mm
rock:          none / slight / clear    which axis: ____________
retention:     holds inverted / falls   cycles: ____   whitening: none / yes, where: ____
one sentence:  ______________________________________________________
```

**Day 5 is done when** the photo exists and those lines are filled. **The photo is the only result that
counts** — the cap, on the board, in your hand. Not the render, not the slicer preview. Window light side-on,
not overhead; wipe the cap first; fill half the frame; focus on the legend.

> It fits? That is the first fit result this profile has ever had, and worth more to the next person than
> anything else here — post it with the switch name. It does not fit? Post that first: the 0.15 mm is a design
> target, not a measurement, and a loose cap and a tight cap are both answers.

### What it costs — own printer versus one order

| Route | One R1 cap | Status |
|---|---|---|
| Own FDM printer | **A$0.08** | estimated — arithmetic below |
| Own resin printer | **A$0.63** | estimated — arithmetic below |
| One jobbed order, resin (SLA) | **A$45–115** | estimated — **no quote exists** |
| One jobbed order, FDM | **A$35–84** | estimated — **no quote exists** |

```
Own FDM, one R1 cap
  mass         1,122.99 mm3 x 1.389 g/cm3            = 1.560 g
  material     1.560 g x A$0.030/g                    = A$0.047
  attempts     x 1.20  (1 in 6 fails -> 1.2 tries)    = A$0.056
  electricity  0.75 h x 0.1 kW x A$0.30/kWh           = A$0.023
  ----------------------------------------------------------------
  cash                                                = A$0.079  -> A$0.08

Own resin, one R1 cap
  mass         1,122.99 mm3 x 1.375 g/cm3             = 1.544 g
  material     1.544 g x A$0.060/g                    = A$0.093
  attempts     x 1.20  (20 % fail)                    = A$0.111
  electricity  0.5 h x 0.1 kW x A$0.30/kWh            = A$0.015
  consumables  gloves, IPA, paper, supports           = A$0.500
  ----------------------------------------------------------------
  cash                                                = A$0.626  -> A$0.63

Jobbed, one cap -- setup, post and freight are per ORDER, not per cap
  material     A$0.09 (resin) / A$0.05 (FDM)
  machine      SLA 3-6 min x A$50-100/h  = A$2.50-10.00
               FDM 45 min   x A$10-25/h  = A$7.50-18.75
  setup        A$20-60 (SLA) / A$10-30 (FDM)
  post         A$10-20 (SLA) / A$5-10  (FDM)
  freight      A$12.05-25
  ----------------------------------------------------------------
  SLA  A$0.09 + 2.50 + 20 + 10 + 12.05 = A$44.64
       A$0.09 + 10.00 + 60 + 20 + 25.00 = A$115.09
  FDM  A$0.05 + 7.50 + 10 + 5 + 12.05  = A$34.60
       A$0.05 + 18.75 + 30 + 10 + 25.00 = A$83.80
```

Arithmetic on `market/costs.md` (2026-12-03), whose densities are implied by its own masses:
5.268 g ÷ 3,793.04 mm³ = **1.389 g/cm³** filament; 5.215 g ÷ 3,793.04 mm³ = **1.375 g/cm³** resin. Material
prices are `NOT VERIFIED` — no supplier page was read — and the failure rates are assumptions.

**Two things that table is telling you.** On your own printer the plastic is nothing: eight cents, and your
cost is the hour and the failed print. On an order the plastic is a rounding error and the **minimum is
everything** — a shop charges for setup, a fixture, wash-and-cure and freight whether the file has one cap or
four, so removing three caps saves A$0.22 of resin and a few minutes, not half the invoice. **Your floor is
the order minimum, not the material.** No shop has quoted these files: `QUOTE REQUIRED`. These bands are
built from the rates in `market/costs.md`; they are not a quote, an offer, or a price.

**Day 4 is done when** you hold a print or an order number, and you have written down which route and why.

*Built from `studio/sets/cherry-bone-brick/spec.md`, `studio/blender/profile_lib.md`, `studio/manufacturing.md`
and `market/costs.md`, all 2026-12-03; the check output was re-run and pasted the same day. No cap printed, no
switch fitted, no order placed, no quote obtained: `NOT TESTED` / `NOT VERIFIED` where it applies.*
