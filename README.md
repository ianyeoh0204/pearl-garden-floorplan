# Pearl Garden floor plan

**Revision 02** · Non-corner apartment · Three bedrooms · Two bathrooms

**[Open the interactive floor plan](https://ianyeoh0204.github.io/pearl-garden-floorplan/)**  ·  [View the three printable sheets](https://ianyeoh0204.github.io/pearl-garden-floorplan/plans/floor-plans.pdf)

Open the plan on a phone or computer without signing in. Choose **Current** or **Proposed** to compare furniture and **Fixed only** to see the bedroom route.

For offline use, download [index.html](index.html) with the **Download raw file** button and open it in a browser. Print the A3 sheets at actual size for a scale of 1 to 50.

| Drawing | What to look for |
| --- | --- |
| [Fixed features](plans/fixed.svg) | Arrows show the confirmed route from dining to the bedrooms and shared bathroom. |
| [Current furniture](plans/current.svg) | Two sofas, the glass table and six chairs. Unverified beds and loose belongings are omitted. |
| [Proposed furniture](plans/proposed.svg) | The long sofa faces the TV. A bench replaces the sofa by the kitchen, and two chairs and the loveseat are set aside. The beds illustrate possible sizes. |

![Current floor plan](plans/current.svg)

## Using the planner

Choose a room to zoom in, then drag a piece or select it in the furniture list. The arrow keys move the selected piece by 5 cm and R rotates it. **Measure** shows the estimated distance between two points on the plan. Use **Undo** to reverse a move or **Reset** to restore the active preset.

Edits live in the browser until the page closes. **Save layout** downloads all three arrangements as JSON. Use **Open** to restore a revision 02 save. **Export SVG** produces the full drawing of the active arrangement with the selected layers. The ruler is a temporary overlay.

## What the drawing represents

The living and dining grid uses an estimated 405 mm from grout centre to grout centre. The estimate comes from perspective-corrected photo views and two approximate height references. The dining air conditioner appears about 78 cm wide. Its model is unknown. The kitchen and balcony tile patterns are illustrative.

| Reference span | Estimate |
| --- | ---: |
| Picture wall to sofa wall | 2.93 m |
| TV wall to teal wall | 3.25 m |
| Balcony doors to sofa wall | 5.27 m |
| TV wall to dining window wall | 7.70 m |
| Kitchen sliding opening | 1.93 m |
| Lower ceiling | 2.52 m |

The [Penang property market report, Table 6.21](https://www.pam.org.my/images/resources/references/propmarketreport/PULAU_PINANG.pdf#page=63) records an average of 98 m² for six apartments. [Brickz](https://www.brickz.my/transactions/residential/penang/sungai-ara/pearl-garden/non-landed/) reports 1,055 sq ft for three sales. These figures serve as context. Neither source establishes this apartment’s boundaries. The drawing does not force a total floor area.

Dark walls follow photographed spaces. Paler walls are inferred. The front door location and the route between rooms were confirmed. The outer entrance, gate and dark cabinets are deliberately left unplaced. The bedroom outlines, bathroom fixtures, window positions, door swings and some fitted pieces need checking. A mirrored rooftop apartment was used for context only. No roof terrace is assumed.

Use the drawing to compare arrangements. Check dimensions, clearances and built-ins on site before renovation.

## Next walkthrough

1. Start at the landing and follow the gate, dark cabinets and front door into the living room in one continuous shot.
2. Show the tile grid, dining window, kitchen slider and balcony doors from both directions.
3. Walk from dining into each bedroom and both bathrooms. Include the hinge side of each door and the ends of the fitted cabinets.

## Rebuild

Edit [the dimensions and furniture](src/layout.json) in centimetres. Furniture records contain the ID, name, type, width, depth, current pose and proposed pose. A pose contains the centre coordinates and clockwise rotation in degrees. The teal corner is the origin. Positive x points towards the kitchen and positive y towards the TV wall. A null pose leaves the item off the plan.

[The drawing code](src/draw.js) contains the remaining wall, fixture and label coordinates. Check them after changes to the geometry. [The planner controls](src/controls.js) contain the movement constraints, clearance checks and room views. Update those as the plan changes.

Run these commands from the repository root with Node.js and Python 3 with ReportLab installed.

```sh
node build.mjs
node test.mjs
python3 print.py
```

The HTML and SVGs use the same renderer. The PDF reads the generated vectors. This repository contains drawings and source only. The original photos, videos and earlier 3D study stay outside this repository.
