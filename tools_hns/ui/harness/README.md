# v3-ui headless harness

Copied from `wt-jcore/tools_hns/jcore/harness` (mGBA GDB stub + a TEST-BUILD-ONLY mailbox, `frl_jtest.c`), with:
- mailbox commands 10 (open the player's trainer card), 11 (open the Fly map), 12 (VarSet args[0] = args[1]);
- `ppu.py`: a tiny mode-0 renderer (text BGs, windows, regular sprites) that turns an IO/PAL/VRAM/OAM dump read over the
  GDB stub into a screenshot (mGBA has no scriptable headless screenshot; the desktop cannot be captured);
- `jt.shot(name)` saves `shots/<name>.png`;
- `t_ui.py`: the acceptance run (trainer card pages and pips, Fly pages, Fly to Violet, name popups).

Paths inside the scripts point at the session scratchpad (`H`, `WT`); edit them to reuse. mGBA 0.10.5 always listens on
GDB port 2345, so `jt.start()` waits until it is free and kills only its own process. The shipped tree never contains the
mailbox: `make_clone.sh` patches it into a scratch clone and does a clean rebuild there.
