from qa import *
def post_e4():
    command(1)
    setflag('FLAG_SYS_GAME_CLEAR'); setflag('FLAG_SYS_POKEDEX_GET')
    for i in range(8): setflag(fl('FLAG_BADGE01_GET') + i); setflag(fl('FLAG_BADGE_JOHTO_FIRST') + i)
    for f in ('FLAG_GOT_JOHTO_TICKET', 'FLAG_GOT_HOENN_TICKET', 'FLAG_E4_ROUND2_CLEARED'):
        try: setflag(f)
        except Exception as e: log('flag?', f, e)
    setflag('FLAG_GOT_SS_TICKET'); setvar('VAR_MAP_SCENE_VERMILION_CITY', 3); setvar('VAR_VERMILION_CITY_TICKET_CHECK_TRIGGER', 0)
    command(8, 50000, 0)
    additem('ITEM_HOENN_TICKET'); additem('ITEM_JOHTO_TICKET')
    command(8, 50000 & 0xFFFF, 0) if False else None
def hoenn_badges(n):
    for i in range(8): (setflag if i < n else clrflag)(fl('FLAG_BADGE_HOENN_FIRST') + i)
