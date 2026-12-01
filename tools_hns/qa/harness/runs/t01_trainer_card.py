from qa import *
B1, JF, HF, TJ, TH, T12, T123 = fl('FLAG_BADGE01_GET','FLAG_BADGE_JOHTO_FIRST','FLAG_BADGE_HOENN_FIRST','FLAG_GOT_JOHTO_TICKET','FLAG_GOT_HOENN_TICKET','FLAG_TIER_BASE','FLAG_TIER_BASE')
def tier12(r,n): return T12+r*16+n
def tier123(r,n): return T12+r*16+8+n
jt.start(2352)
try:
    jt.boot(); jt.command(1)
    goto('PalletTown', 6, 9)
    # Kanto: 6 badges (1,2,3,5,6,8): pips on 1 (one), 2 (two)
    for i in (0,1,2,4,5,7): setflag(B1+i)
    for i in (0,2,5,6,7): setflag(JF+i)
    for i in (1,3,4): setflag(HF+i)
    setflag(tier12(0,0)); setflag(tier12(0,1)); setflag(tier123(0,1)); setflag(tier12(0,2))
    setflag(tier12(1,0)); setflag(tier123(1,2)); setflag(tier12(1,5))
    setflag(tier12(2,1)); setflag(tier123(2,3))
    setflag(TJ); setflag(TH)
    command(10); time.sleep(3.5)
    shotn('1_card_kanto')
    tap(R, 0.6); time.sleep(0.8); shotn('2_card_johto')
    tap(R, 0.6); time.sleep(0.8); shotn('3_card_hoenn')
    tap(R, 0.6); time.sleep(0.8); shotn('4_card_kanto_wrapped')
    tap(L, 0.6); time.sleep(0.8); shotn('5_card_hoenn_via_L')
    # back side
    tap(A, 0.6); time.sleep(1.5); shotn('6_card_back')
    to_field()
finally:
    jt.stop()
