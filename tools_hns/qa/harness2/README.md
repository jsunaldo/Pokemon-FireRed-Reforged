# v3 QA2 (Hoenn smoke) additions
Reuses `../harness/` (mailbox build via `make_clone.sh`, `jt.py`, `qa.py`, `walk.py`). This folder holds the Hoenn runs: `common.py` (post-E4-round-2 player setup: 8+8 badges, both tickets,
FLAG_E4_ROUND2_CLEARED, VAR_MAP_SCENE_VERMILION_CITY=3 so the Vermilion pier sailor asks for the ticket), `music.py` (reads the BGM header in `gMPlayInfo_BGM` and maps it back to a MUS_ id),
`flyhelp.py` (region-map cursor + Fly), `jt.py` (adds env `QA_FPS` for slow-motion door polling), and `runs/t*.py`. Paths point at the session scratchpad (`.../scratchpad/qa2`) as in `../harness`.
Door animation is detected by polling `gTasks` for `Task_AnimateDoor`. `../reflow_text.py` is the dialogue re-wrapper used for the text-overflow fix.
