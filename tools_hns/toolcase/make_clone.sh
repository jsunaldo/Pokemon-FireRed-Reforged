#!/bin/zsh
# Ladder harness clone: v3 worktree + FrlTest hook (frl_jtest.c: cmd 16 progress cap, 60 build a trainer party like battle start,
# 61/62 set/read a party mon's level+exp) + CreateNPCTrainerParty made non-static IN THE CLONE ONLY. Test build only.
set -e
H=/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/toolcase
rm -rf $H/clone && mkdir $H/clone
rsync -a --exclude .git --exclude build --exclude '/*.gba' --exclude '/*.elf' --exclude '/*.map' --exclude '*.o' "/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-toolcase/" $H/clone/
cp "/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-toolcase/tools_hns/toolcase/frl_jtest.c" $H/clone/src/
cd $H/clone
python3 - <<'PY'
s=open('src/main.c').read()
s=s.replace('    u16 keyInput = REG_KEYINPUT ^ KEYS_MASK;','    extern u16 FrlTest_FilterKeys(u16);\n    u16 keyInput = FrlTest_FilterKeys(REG_KEYINPUT ^ KEYS_MASK);',1)
open('src/main.c','w').write(s)
s=open('src/overworld.c').read()
s=s.replace('void CB1_Overworld(void)\n{','void FrlTest_OverworldFrame(void);\n\nvoid CB1_Overworld(void)\n{',1)
s=s.replace('        else\n            DoCB1_Overworld(gMain.newKeys, gMain.heldKeys);\n    }\n}\n\nstatic void OverworldBasic','        else\n        {\n            FrlTest_OverworldFrame();\n            DoCB1_Overworld(gMain.newKeys, gMain.heldKeys);\n        }\n    }\n}\n\nstatic void OverworldBasic',1)
assert 'FrlTest_OverworldFrame();' in s
open('src/overworld.c','w').write(s)
s=open('src/battle_main.c').read()
s=s.replace('static u8 CreateNPCTrainerParty(struct Pokemon *party, u16 trainerNum)','u8 CreateNPCTrainerParty(struct Pokemon *party, u16 trainerNum)')
open('src/battle_main.c','w').write(s)
s=open('src/battle_controller_player.c').read()
s=s.replace('static void HandleInputChooseAction(void)\n{','extern u16 gJTBall; // test clone only: throw this ball item (set by the harness) instead of using the menus\nstatic void HandleInputChooseAction(void)\n{',1)
s=s.replace('    if (JOY_NEW(A_BUTTON))\n    {\n        PlaySE(SE_SELECT);\n\n        switch (gActionSelectionCursor[gActiveBattler])','    if (gJTBall)\n        gActionSelectionCursor[gActiveBattler] = 1;\n    if (JOY_NEW(A_BUTTON) || gJTBall)\n    {\n        PlaySE(SE_SELECT);\n\n        switch (gActionSelectionCursor[gActiveBattler])',1)
s=s.replace('    BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 0x10, RGB_BLACK);\n    gBattlerControllerFuncs[gActiveBattler] = OpenBagAndChooseItem;','    if (!gJTBall) BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 0x10, RGB_BLACK);\n    gBattlerControllerFuncs[gActiveBattler] = OpenBagAndChooseItem;',1)
s=s.replace('    gBattlerControllerFuncs[gActiveBattler] = OpenBagAndChooseItem;\n    gBattlerInMenuId = gActiveBattler;','    gBattlerControllerFuncs[gActiveBattler] = OpenBagAndChooseItem;\n    if (gJTBall)\n    {\n        gSpecialVar_ItemId = gJTBall; gJTBall = 0;\n        gBattlerControllerFuncs[gActiveBattler] = CompleteWhenChoseItem;\n    }\n    gBattlerInMenuId = gActiveBattler;',1)
assert 'gJTBall' in s and s.count('gJTBall')>=5
open('src/battle_controller_player.c','w').write(s)
PY
DEVKITARM=/opt/devkitpro/devkitARM make modern -j8 > $H/build.log 2>&1
grep -n "error" $H/build.log | head || true
ls -la pokefirered_modern.gba
