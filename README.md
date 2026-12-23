# Pearl Garden in 2D and 3D

**Revision 02** · Non-corner apartment · Three bedrooms · Two bathrooms

**[Open the planner](https://ianyeoh0204.github.io/pearl-garden-floorplan/)**  ·  [Start in 3D](https://ianyeoh0204.github.io/pearl-garden-floorplan/#3d)  ·  [Printable drawings](https://ianyeoh0204.github.io/pearl-garden-floorplan/plans/floor-plans.pdf)

Use **2D plan** or **3D view** on the same page. Each view follows the same three arrangements. Furniture changes stay in your browser and are visible in both views. Sharing the link opens the starting arrangement.

[![Proposed layout in 3D](assets/proposed-plan.webp)](https://ianyeoh0204.github.io/pearl-garden-floorplan/#3d)

## Exploring on a phone

- In **3D view**, drag to turn the model, pinch to zoom and use two fingers to pan. Tap a room label or choose a camera from the list. Use the arrows to take steps and **Overview** to return.
- Choose **Move furniture** in the overview before dragging a piece. To compare arrangements, select **Fixed only**, **Current** or **Proposed**. Tap the expand icon for a larger view.
- **Renders** shows fixed Blender views. Each layout has a cutaway, entrance and dining view. The retained kitchen is shared. **Live 3D** shows your edits. Browsers without WebGL or streamed decompression show the renders.
- In **2D plan**, pinch or use the zoom controls. The three-dot menu on compact screens contains the file controls. Print the A3 PDF at actual size for a scale of 1 to 50.

The published model uses original geometry and illustrated artwork and scenery. The visit photos and video stay outside this repository.

| Drawing | What to look for |
| --- | --- |
| [Fixed features](plans/fixed.svg) | Arrows show the confirmed route from dining to the bedrooms and shared bathroom. |
| [Current furniture](plans/current.svg) | Two sofas, the glass table and six chairs. Unverified beds and loose belongings are omitted. |
| [Proposed furniture](plans/proposed.svg) | The long sofa faces the TV. A bench replaces the sofa by the kitchen, and two chairs and the loveseat are set aside. The beds illustrate possible sizes. |

![Current floor plan](plans/current.svg)

## Using the planner

In 2D, choose a room to zoom in, then drag a piece or select it in the furniture list. The arrow keys move the selected piece by 5 cm and R rotates it. **Measure** shows the estimated distance between two points on the plan. Use **Undo** to reverse a move or **Reset** to restore the active preset.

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

## Build and test

Run these commands from the repository root with Node.js. Serve the directory locally to test the online version.

```sh
node build.mjs
node test.mjs
python3 -m http.server 8000 --bind 127.0.0.1
```

Open the local server in a browser. For a self-contained HTML file that opens offline, run `node build.mjs --offline ../planner.html`. The web build loads Three.js and the compressed geometry only when visitors open the 3D view.

## Editing the geometry

[The layout](src/layout.json) uses centimetres. A furniture record has an ID, name, kind, width, depth, current pose and proposed pose. Each pose contains the centre coordinates and clockwise rotation in degrees. A null pose sets the item aside. The teal corner is the origin. Positive x points toward the kitchen. Positive y points toward the TV wall.

[The drawing](src/draw.js) provides the wall centres, windows, door swings and fixture footprints to both the SVG and [the Blender builder](model/scene.py). The builder inverts the y axis and converts centimetres to metres. [The 3D viewer](src/viewer.js) applies the same transformation to live furniture edits. The build checks that the exported mesh matches the geometry record. Check the room cameras, walk limits, fitted details and furniture clearances after any change to the building.

To regenerate everything after editing the layout, run these commands with Blender 5.3, Node.js and Python 3 with ReportLab. The rendering steps may take several minutes. The Blender file remains local.

```sh
node build.mjs --geometry
blender -b --factory-startup --python-exit-code 1 -P model/scene.py -- --blend ../apartment.blend
blender -b ../apartment.blend --python-exit-code 1 -P model/previews.py -- Current 01 02 04 overview
blender -b ../apartment.blend --python-exit-code 1 -P model/previews.py -- Proposed 01 02 overview
blender -b ../apartment.blend --python-exit-code 1 -P model/previews.py -- "Fixed only" 01 02 overview
node build.mjs
node test.mjs
python3 print.py
```

Three.js r160 is included under the [MIT license](vendor/THREE-LICENSE.txt).
