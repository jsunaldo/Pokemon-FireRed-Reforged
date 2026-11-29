#!/bin/zsh
# Sync clone from the spike worktree, add the test hook, build, stage hns.gba
W="/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-jmaps"
C=/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/jm/clone
mkdir -p $C; cd $C || exit 1
rsync -a --exclude 'build/' --exclude 'pokefirered_modern.*' --exclude '.git/' "$W/" ./ || exit 1
cp /private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/jm/hoenn_test.c src/hoenn_test.c
python3 - <<'P'
import re
p='src/main.c'; s=open(p).read()
if 'HoennTest_FilterKeys' not in s:
    s=s.replace("u16 keyInput = REG_KEYINPUT ^ KEYS_MASK;","extern u16 HoennTest_FilterKeys(u16);\n    u16 keyInput = HoennTest_FilterKeys(REG_KEYINPUT ^ KEYS_MASK);",1)
    open(p,'w').write(s)
p='src/overworld.c'; s=open(p).read()
if 'HoennTest_OverworldFrame' not in s:
    s=s.replace("void CB1_Overworld(void)\n{","void HoennTest_OverworldFrame(void);\nvoid CB1_Overworld(void)\n{\n    HoennTest_OverworldFrame();",1)
    open(p,'w').write(s)
P
grep -c HoennTest src/main.c src/overworld.c
DEVKITARM=/opt/devkitpro/devkitARM make modern -j8 > /private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/jm/build.log 2>&1 || { tail -20 /private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/jm/build.log; exit 1; }
cp pokefirered_modern.gba /private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/jm/hns.gba
echo built
