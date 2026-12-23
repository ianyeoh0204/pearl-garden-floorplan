# Pearl Garden in 2D and 3D

**Revision 04** · Non-corner apartment · Three bedrooms · Two bathrooms

**[Open the planner](https://ianyeoh0204.github.io/pearl-garden-floorplan/)**  ·  [Start in 3D](https://ianyeoh0204.github.io/pearl-garden-floorplan/#3d)  ·  [Printable drawings](https://ianyeoh0204.github.io/pearl-garden-floorplan/plans/floor-plans.pdf)

Use **2D plan** or **3D view** on the same page. Each view follows the same three arrangements. Furniture changes stay in your browser and are visible in both views. Sharing the link opens the starting arrangement.

[![Current layout in 3D](assets/current-plan.webp)](https://ianyeoh0204.github.io/pearl-garden-floorplan/#3d)

## Exploring on a phone

- In **3D view**, drag to turn the model, pinch to zoom and use two fingers to pan. Tap a room label or choose a camera from the list. Use the arrows to take steps and **Overview** to return.
- Choose **Move furniture** in the overview before dragging a piece. To compare arrangements, select **Fixed only**, **Current** or **Proposed**. Tap the expand icon for a larger view.
- **Renders** offers 12 still views per layout, including the gated entrance, both bathrooms and all three bedrooms. Unchanged views are shared across arrangements. **Live 3D** shows your edits. Browsers without WebGL or streamed decompression show the renders.
- In **2D plan**, tap a room name to zoom in. Pinch or use the zoom controls. The three-dot menu on compact screens contains the file controls. Print the A3 PDF at actual size for a scale of 1 to 50.

The published model uses original geometry and illustrated artwork and scenery. The visit photos and video stay outside this repository.

| Drawing | What to look for |
| --- | --- |
| [Fixed features](plans/fixed.svg) | Arrows show the confirmed route from dining to the bedrooms and shared bathroom. |
| [Current furniture](plans/current.svg) | Two sofas, glass dining table, six chairs, one double bed and three single beds. Personal belongings are omitted. |
| [Proposed furniture](plans/proposed.svg) | The long sofa faces the TV. A bench replaces the sofa by the kitchen, and two chairs and the loveseat are set aside. One bed is set aside in the twin room to free up desk space. |

![Current floor plan](plans/current.svg)

## Using the planner

In 2D, choose a room to zoom in, then drag a piece or select it in the furniture list. The arrow keys move the selected piece by 5 cm and R rotates it. **Measure** shows the estimated distance between two points on the plan. Use **Undo** to reverse a move or **Reset** to restore the active preset.

Edits live in the browser until the page closes. **Save layout** downloads all three arrangements as JSON. Use **Open** to restore a revision 04 save. You can also import revision 02 or 03 files if the pieces still fit. Check the bedroom furniture after importing. The planner moves the original bedroom groups to their corrected positions and restores a starting position when a moved bed no longer fits. **Export SVG** produces the full drawing of the active arrangement with the selected layers. The ruler is a temporary overlay.

## What the drawing represents

The living and dining grid uses an estimated 405 mm from grout centre to grout centre. The estimate comes from perspective-corrected photo views and two approximate height references. The dining air conditioner appears about 78 cm wide. Its model is unknown. The smaller grids in the kitchen, bathrooms, entrance and balcony are illustrative.

| Reference span | Estimate |
| --- | ---: |
| Picture wall to sofa wall | 2.93 m |
| TV wall to teal wall | 3.25 m |
| Balcony doors to sofa wall | 5.27 m |
| TV wall to dining window wall | 7.70 m |
| Kitchen sliding opening | 1.93 m |
| Lower ceiling | 2.52 m |

The [Penang property market report, Table 6.21](https://www.pam.org.my/images/resources/references/propmarketreport/PULAU_PINANG.pdf#page=63) records an average of 98 m² for six apartments. [Brickz](https://www.brickz.my/transactions/residential/penang/sungai-ara/pearl-garden/non-landed/) reports 1,055 sq ft for three sales. These figures serve as context. Neither source establishes this apartment’s boundaries. The drawing does not force a total floor area.

Dark walls follow the photographed rooms. Paler walls are estimated. The gated entrance is shown separately from the interior, with a dark return of cabinets on the kitchen side and a narrow leaf beside the main door. Its outline, cabinetry and gate widths are approximate. The area calculation for the balcony and the gated landing remains unknown.

## Room guide

| From the dining area | Fitted details and current furniture |
| --- | --- |
| Straight ahead, Bedroom 2 | A single bed with a blue headboard, a curved desk and a grey wardrobe. |
| Left, Bedroom 3 | Two teal headboards at the window, a table between the beds and an ivory wardrobe with a writing surface. |
| Right, shared bathroom | A shower heater, a high exhaust fan and a dark vanity opposite the toilet. |
| End of the passage, main bedroom | A fitted maple surround and bedside drawers face a five-door wardrobe. The en suite has a tub, storage heater and pedestal basin. |

The bedroom route follows the passage from dining. The bathtub is in the en suite and the entrance cabinets are on the kitchen side. The positions of the fixtures, window sizes and door swings still need checking. The rooftop reference was a different apartment. No roof terrace is assumed.

The first clearance worth checking is the space at the foot of the main bed. The starting layout allows roughly 50 cm in front of the wardrobe. Check door travel with the bed in place. Use this model for comparing arrangements and verify dimensions before buying furniture or planning construction.

## Room views

| Gated entrance | Main bedroom |
| --- | --- |
| ![Corner storage and grille](assets/current-13.webp) | ![Fitted headboard and wardrobe](assets/current-06.webp) |
| **Bedroom 2** | **Bedroom 3** |
| ![One bed and a curved desk](assets/current-07.webp) | ![Twin beds by the window](assets/current-08.webp) |
| **En suite** | **Shared bathroom** |
| ![Tub with storage heater](assets/current-10.webp) | ![Vanity opposite WC](assets/current-09.webp) |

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
blender -b ../apartment.blend --python-exit-code 1 -P model/previews.py -- Current 01 02 04 06 07 08 09 10 13 15 18 overview
blender -b ../apartment.blend --python-exit-code 1 -P model/previews.py -- Proposed 01 02 07 08 13 overview
blender -b ../apartment.blend --python-exit-code 1 -P model/previews.py -- "Fixed only" 01 02 06 07 08 13 15 overview
node build.mjs
node test.mjs
python3 print.py
```

Three.js r160 is included under the [MIT license](vendor/THREE-LICENSE.txt).
