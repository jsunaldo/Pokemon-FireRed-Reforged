#!/bin/zsh
# Rebuild the Johto-core harness clone from the worktree (clean rebuild; rsync keeps stale mtimes).
set -e
H=/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/rocket
rm -rf $H/clone && mkdir $H/clone
rsync -a --exclude .git --exclude build --exclude '/*.gba' --exclude '/*.elf' --exclude '/*.map' --exclude '*.o' "/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-rocket/" $H/clone/
cp $H/frl_jtest.c $H/clone/src/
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
PY
cat >> src/script.c <<'EOC'
u32 gJTScriptPtr, gJTScriptText; u8 gJTScriptStatus;
void FrlTest_ScriptSnap(void) { gJTScriptPtr = (u32)sGlobalScriptContext.scriptPtr; gJTScriptStatus = sGlobalScriptContextStatus; gJTScriptText = sGlobalScriptContext.data[0]; }
EOC
make clean >/dev/null 2>&1 || true
DEVKITARM=/opt/devkitpro/devkitARM make modern -j8 > $H/build.log 2>&1
grep -n "error" $H/build.log | grep -v gba_transfer | head || true
ls -la pokefirered_modern.gba
