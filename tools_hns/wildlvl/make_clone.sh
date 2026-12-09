#!/bin/zsh
# WILD LEVELS harness clone: wt-wildlvl + FrlTest hook (frl_jtest.c + frl_wtest_extra.c cmds 70-72); ChooseWildMonLevel non-static IN THE CLONE ONLY.
set -e
H=/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/wildlvl
HERE="$(cd "$(dirname "$0")" && pwd)"
rm -rf $H/clone && mkdir -p $H/clone
rsync -a --exclude .git --exclude build --exclude '/*.gba' --exclude '/*.elf' --exclude '/*.map' --exclude '*.o' "/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-wildlvl/" $H/clone/
cd $H/clone
python3 - "$HERE" <<'PY'
import sys
here=sys.argv[1]
s=open('src/main.c').read()
s=s.replace('    u16 keyInput = REG_KEYINPUT ^ KEYS_MASK;','    extern u16 FrlTest_FilterKeys(u16);\n    u16 keyInput = FrlTest_FilterKeys(REG_KEYINPUT ^ KEYS_MASK);',1)
open('src/main.c','w').write(s)
s=open('src/overworld.c').read()
s=s.replace('void CB1_Overworld(void)\n{','void FrlTest_OverworldFrame(void);\n\nvoid CB1_Overworld(void)\n{',1)
s=s.replace('        else\n            DoCB1_Overworld(gMain.newKeys, gMain.heldKeys);\n    }\n}\n\nstatic void OverworldBasic','        else\n        {\n            FrlTest_OverworldFrame();\n            DoCB1_Overworld(gMain.newKeys, gMain.heldKeys);\n        }\n    }\n}\n\nstatic void OverworldBasic',1)
assert 'FrlTest_OverworldFrame();' in s
open('src/overworld.c','w').write(s)
s=open('src/wild_encounter.c').read()
assert 'static u8 ChooseWildMonLevel(const struct WildPokemon * info)\n{' in s
s=s.replace('static u8 ChooseWildMonLevel(const struct WildPokemon * info)\n{','u8 ChooseWildMonLevel(const struct WildPokemon * info)\n{',1)
s=s.replace('static u8 ChooseWildMonLevel(const struct WildPokemon * info);','')
open('src/wild_encounter.c','w').write(s)
s=open('src/battle_main.c').read()
s=s.replace('static u8 CreateNPCTrainerParty(struct Pokemon *party, u16 trainerNum)','u8 CreateNPCTrainerParty(struct Pokemon *party, u16 trainerNum)')
open('src/battle_main.c','w').write(s)
j=open(here+'/frl_jtest.c').read()
j=j.replace('#include "coins.h"','#include "coins.h"\n#include "wild_encounter.h"\n#include "constants/maps.h"',1)
j=j.replace('struct JT gJT;','struct JT gJT;\nstatic void FrlWT_Scan(void);\nstatic void FrlWT_Roll(void);\nstatic void FrlWT_Encounter(void);',1)
j=j.replace('    case 8: SetMoney','    case 70: FrlWT_Scan(); break;\n    case 71: FrlWT_Roll(); break;\n    case 73: FrlWT_Encounter(); break;\n    case 72: gJT.res[0] = gMapHeader.regionMapSectionId; gJT.res[1] = gSaveBlock1Ptr->location.mapGroup; break;\n    case 8: SetMoney',1)
assert 'FrlWT_Scan(); break' in j
j+=open(here+'/frl_wtest_extra.c').read()
open('src/frl_jtest.c','w').write(j)
PY
DEVKITARM=/opt/devkitpro/devkitARM make modern -j8 > $H/build.log 2>&1
grep -n "error:" $H/build.log | head || true
ls -la pokefirered_modern.gba
