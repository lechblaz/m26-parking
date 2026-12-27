# Courtyard Mickiewicza 22–28 / Mierosławskiego 19: approved design

**Why:** give residents (and later the conservator) a scaled, comparable picture of parking vs greenery.
**Deliverable:** one offline HTML page: 2D plans to scale, 3D model, counts, rule checks, recommendation, surveyor list.

## Approaches (user asked to see A and B in both scenarios)
| | i1 + t1 stay | i1 underground, all t1 removed |
|---|---|---|
| **A compliant** (WT 2026: 7 m windows, 3 m boundary, groups ≤10, 5 m gaps) | 1A | 2A |
| **B maximum cars** (distances not met, flagged) | 1B | 2B |

Recommendation: A.

## Fixed
- Both entrances and the through-road stay (MPZP MW 21). One-way Mierosławskiego → Mickiewicza.
- Step-free walkway >= 1.8 m along rear facades, street to street.
- Short-stay bay (courier, emergency, taxi) clear of the lane. One accessible space on solid paving.
- Grass-jointed paving for parking, mature trees kept, no trees over the heating pipes.
- Scenario 2: strip beside Mierosławskiego 19 = walkway + tables for the ground-floor cafe, over the buried substation.

## Limits
Base map 2016. i1 is on plot 232 (separate owner). Trees are read off an aerial photo, not surveyed.
MPZP possibly amended in 2024 (resolution not opened).

## Added on request: option C (1C, 2C)
One-way lane, 60° bays facing the garden (4 m aisle), parallel bays along the fence instead of on the lawn behind 24, 22A and 22.
Recommendation is now 2C if the authority accepts the fence bays; 2A is the fallback.

## Added on request: option D (2D only; garages must go)
Perpendicular rows at M19/28 and (deeper) at 26, five parallel spaces on the northern boundary, 6 x 7.2 m delivery bay on the axis of 26,
parallel spaces from 24 to 22, 1.2 m walkway with passing places, 0.6 m ivy strip. All layouts: bins removed, 18 bicycle places added.
2D revised: at 22A and 22 the lane is 3.0 m wide along the northern boundary; four parallel cars follow it, lawn wedges toward the houses.
2D revised: walkway is one straight 1.2 m band, 1.15 m from the Mickiewicza walls (set by the 1.14 m steps at no. 24); passing places are the paved links to the entrances.
2D revised: 27 spaces, no accessible space, first car directly at the walkway; terrace path straight with rounded corners (terrace ~36 m2); delivery bay 3.85 x 7.2 m plus 1.2 m path;
doors on axes of 28-22 and in the corner of Mieroslawskiego 19 (confirmed by owner). Lane widened at the bends after a turning test (docs/source/sim.txt); first space at 22A dropped for it.
2D revised: 24 spaces, each inside one plot (survey file: 133/1 = 2, 133/3 = 8 + delivery bay, 133/4 = 14; no 133/2 exists in the file). Bay 4.0 x 6.8 m.
Walkway corners square, exit corner cut at 45 degrees for vans. Light wells and portals from the 2018 facade project of no. 26, repeated for 22-28. 3D model rebuilt from that project.
2D revised again: 28 spaces, plot borders no longer steer the layout (7 spaces cross one). Bay 3.6 x 7.2 m centred on the door axis of no. 26. Passage runs against the side wall of Mieroslawskiego 19, no ivy there. Path from 22A to the lane. Bicycle stands removed from all layouts.
2D: three parallel spaces at no. 24 now follow one curve along the lane (alternative with a straight step tested, same green, better for vans, visible kink). Planted ground 675 -> 688 m2.
2E added as an option (2D kept): technical-drawing geometry, straight kerbs with single angles and rounded corners; northern row of 4 starts at the left border of no. 26; 27 spaces, 684 m2 planted, 7 trees; vans tested (simE.txt).
2F added (2D, 2E kept): marked road outline, constant widths 3.8 / 5.0 / 3.5 / 3.0 / 3.3-3.8 m; two angled cars in one line at 29 deg; no jog at 22A; exit walkway corner cut 2.2 m; bay widened to 6.1 m by removing one space; 26 spaces, 704 m2 planted, 7 trees; vans tested (simF.txt).
2F refined: last car of the no. 28 row set back 1.4 m so both road edges run on parallel 29 degree diagonals (same angle as the bend at 24). Still 26 spaces, 7 trees; 701 m2 planted; vehicle results for taxi, vans and skip truck unchanged.
2F refined: wall strip 0.74 m (0.64 m light wells + 0.10 m border), walkway moved 0.41 m closer to the walls, square walkway corner at no. 22 then a slightly angled path to the street, no 45 degree cut. Assumes the 2016 map's steps at 24 (1.14 m) and 22 (0.94 m) are gone. 26 spaces, 703 m2 planted.

## Photoreal views of 2F
Path-traced in Blender 5.2 (Cycles, CPU) from the same data.json as the plan. Images in docs/renders, scripts in docs/source/render. Mierosławskiego 19 is modelled from the aerial screenshots (Street View refused automated access); window sizes, floor heights and the ground floor are estimates. Facades 22-28 follow the 2018 project for no. 26. Textures, plants and sky: Poly Haven (CC0). Car: Blender demo file bmw27, licence not confirmed, so check it before publishing the images.

## Walk-through, clinker road and dense ivy (2026-12-27)
Walk-through chosen by the owner over a free-moving 3D model or photoreal views of all nine layouts: 38 linked 360 degree points (docs/source/render/pts.py), embedded in index.html as WebP, with ground rings, mini-map and list.
Road surface: red-brown clinker, 20 x 5 cm, herringbone with zigzags across the road, double edge course, dark kerb, as on ul. Podstaroscich (owner's reference photo). It replaces asphalt in the renders, and in the plan and 3D model of every layout. Pattern and brick positions: clinker.py. The apron between the site and the Mickiewicza carriageway stays asphalt.
Ivy: simulated growth from the wall strip, about 60% of the wall around the windows on 28-22 and on the end wall of 22; none on the side wall of Mieroslawskiego 19, which has no planting strip.

## Delivery area, trees, evening lights and hammock in 2F (2026-12-27)
Owner's request. Delivery area 8.6 x 7.2 m (s 23.4 to 32.0), centred on the door axis of no. 26, same clinker as the road, garden corners rounded with a 1.5 m radius, two dashed short-stay spaces of 3 x 6 m with 1.7 m between them. "15 min" is a proposal. 25 permanent spaces + 2 short-stay, 698 m2 planted.
Vehicles (sim5.py, simF5.txt; other short-stay space occupied): taxi and 6 m van can use either space; a 7 m van can reach Mickiewicza only from the space on the no. 28 side. Trucks tested with the area empty (simF.txt).
New trees: 2 planes, 2 silver maples, 7 magnolias; the generator checks 2 m to pipes, 7 m (big) or 4.8 m (magnolia) to walls, spacing and paving. They replace the five small trees of the earlier 2F.
Lights: bollards on the garden side of the paths, step lights in the ramp wall at 22. Evening pictures: night.py, 4 stills and 18 walk points (EVE in pts.py). Mood only, no lighting calculation.
Hammock between the existing trees at (7, 9.3) and (12.3, 8.9).
