# Crystal-map rebuild: acceptance criteria

Written before the Route 28 quality pass (owner feedback: trees with heads cut off, water with edges mid-pond and two colors). Every Crystal-faithful rebuild must meet all of these before it goes to the owner. Route 28 is the reference implementation (`tools_hns/crymap/build_route28.py`).

1. **Trees are complete.** Every tree is a whole multi-tile tree made of the tileset's own tree pieces, laid out as the original HnS/FRLG maps lay them out: a crown-fringe row above (14/15 over ground, 24/25 over rock, 11/12 over tall grass), top 26/27, canopy 18 21 20 21 20 19, mid 30 29 28 29 28 31, trunk row 34 37 36 37 36 35. Groups are even in width and height; tile 5 is the only 1x1 tree and is used only where no group fits. No round-bush (343) substitutes; map-edge tree rows follow the same grammar.
2. **One water style per map.** Light-water family only (421 422 423 / 416 417 418 / 616 432 617, elevation 1). Closed shapes, correct rims and corners, no rim tile in the middle of a pond, no dark-water pieces mixed in, shapes follow Crystal's outline at 2x.
3. **Cliffs and mountain are correct.** Proper outer and inner corner pieces wherever the outline turns, no plain fill where a corner belongs, no stray cliff edges inside solid rock. Ledges only where Crystal has them, with end caps (176 135 177).
4. **Buildings have room.** Not jammed against the map edge: normal border margin above, whole building plus its ground pieces.
5. **Tile-adjacency validator** (`tools_hns/crymap/validate_adjacency.py LAYOUT_X`). Learns every allowed right/down neighbour pair from all original HnS/FRLG layouts on the same primary tileset (plus the pre-rebuild layout for secondary-tileset pairs) and flags unseen pairs. Result must be zero *unexplained* flags. An explained flag is only one of: (a) touches a verbatim-copied building, sign or its ground pieces, (b) a ledge meeting a tree crown where Crystal has that arrangement and no HnS map does. Everything else is a defect, or is listed by hand with the reason.
6. **Function unchanged.** Seams and connection offsets mirror (check_world), warps, in-game Surf on every pond in mGBA (every water cell reached), old-save migration, check_map_edges, check_ext_ids, check_key_pocket.
7. **Independent review.** Reviewer gets: a 2x render with grid, the three-way compare (Crystal / new / old), the validator output with each explained flag, and the checklist below. Reviewer ticks each line.

## Reviewer checklist
- [ ] Look at every tree top: pointed crown, fringe row present, none sliced by a cliff, building or map edge.
- [ ] Every tree group has a trunk row at its bottom.
- [ ] Each pond is one closed shape, one blue, rim all the way round, no rim tile inside.
- [ ] Rock outlines turn with corner pieces; interior rock is flat.
- [ ] Building has rock/tree margin above it.
- [ ] Validator: unexplained count is 0 or each leftover is argued in the commit message.
- [ ] Walk it: both ends of each seam, each door, each pond.
