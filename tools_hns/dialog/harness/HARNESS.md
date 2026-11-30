# Dialog harness
Copy of the babies harness (paths -> scratchpad/dialog, wt-dialog) plus test hook 16 (free last party slot).
jt.py start() stages ROM/save then polls port 2345 every 10 ms (mGBA's -g stub always uses 2345; shared with other agents).
run_dialog.py: Bill text, Squirtbottle without badge, Day-Care Man (path blocked, party-full branch, egg given, after text).
Note: sv4() reads only 260 bytes of gStringVar4, so Bill's 6-page message is seen up to the PC-link line (the
ROUTE 37 line is past the read window; verified in source). results.json / evidence.log hold the last run.
