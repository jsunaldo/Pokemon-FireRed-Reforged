#!/bin/zsh
# Ladder harness clone: v3 worktree + FrlTest hook (frl_jtest.c: cmd 16 progress cap, 60 build a trainer party like battle start,
# 61/62 set/read a party mon's level+exp) + CreateNPCTrainerParty made non-static IN THE CLONE ONLY. Test build only.
set -e
H=/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/rocket2
mkdir -p $H/clone
rsync -a --exclude .git --exclude '/pokefirered_modern.*' --exclude '/src/main.c' --exclude '/src/overworld.c' --exclude '/src/script.c' --exclude '/src/battle_main.c' "/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-rocket2/" $H/clone/
cp "/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-rocket2/tools_hns/rocket2/harness/frl_jtest.c" $H/clone/src/
WT="/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-rocket2"
for f in main overworld script battle_main; do cp "$WT/src/$f.c" $H/clone/src/$f.c; done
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
PY
cat >> src/script.c <<'EOC'
u32 gJTScriptPtr, gJTScriptText; u8 gJTScriptStatus;
void FrlTest_ScriptSnap(void) { gJTScriptPtr = (u32)sGlobalScriptContext.scriptPtr; gJTScriptStatus = sGlobalScriptContextStatus; gJTScriptText = sGlobalScriptContext.data[0]; }
EOC
DEVKITARM=/opt/devkitpro/devkitARM make modern -j8 > $H/build.log 2>&1
grep -n "error" $H/build.log | head || true
ls -la pokefirered_modern.gba
