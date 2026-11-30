import sys, json, struct, traceback; sys.path.insert(0,'.')
import jt
from jt import *
R, L = 256, 512
EXT = 0x900
F_JOHTO_TICKET, F_HOENN_TICKET = EXT+126, EXT+127
def johto_badge(n): return EXT+n
def tier12(region,n): return EXT+72+region*16+n
def tier123(region,n): return EXT+72+region*16+8+n
res = {}
def flag(f): jt.command(4, f)
def shot(n):
    p = jt.shot(n); log('shot', n); return p
def in_field():
    t1 = S()['tick']; time.sleep(0.5); st = S()
    return st['tick'] != t1 and st['idle'] and not st['battle'] and st['magic'] == 0x4A545354
def to_field(maxtries=14):
    for k in range(maxtries):
        if in_field(): return S()
        jt.tap(B if k % 3 != 1 else A, 0.8); time.sleep(1.4)   # the Help overlay's welcome page needs an A before B leaves it
    raise RuntimeError('could not get back to the overworld')
def stage(name, fn):
    log('=== STAGE', name)
    try:
        fn(); res[name] = 'ok'
    except Exception as e:
        res[name] = 'FAILED: %r' % e; log('STAGE FAILED', name, traceback.format_exc())
        try: to_field()
        except Exception as e2: log('recovery failed', e2)
    json.dump(res, open('ui_results.json','w'), indent=1)

pg, pn = jt.mapid('PalletTown'); vg, vn = jt.mapid('VioletCity'); ng, nn = jt.mapid('NewBarkTown')
pid = jt.start(2345)
try:
    s = jt.boot(); log('booted', s['group'], s['num'])
    jt.command(1)
    jt.command(2, pg, pn, 6, 9); time.sleep(3); jt.wait_idle()

    def s_card_noticket():
        flag(0x820); flag(0x821); flag(tier12(0,0))
        jt.command(10); time.sleep(3.5)
        shot('1_card_kanto_noticket')
        jt.tap(R, 0.6); time.sleep(0.8)
        shot('2_card_noticket_after_R_vanilla_help')
        to_field()
    stage('card_no_ticket', s_card_noticket)

    def s_fly_noticket():
        jt.command(11); time.sleep(4.0)
        shot('3_fly_kanto_noticket')
        jt.tap(R, 0.6); time.sleep(1.5)
        shot('4_fly_noticket_after_R')
        to_field()
    stage('fly_no_ticket', s_fly_noticket)

    def s_card_johto():
        flag(F_JOHTO_TICKET); flag(johto_badge(0)); flag(johto_badge(1)); flag(tier12(1,0)); flag(tier123(1,1))
        jt.command(10); time.sleep(3.5)
        shot('5_card_kanto_with_ticket')
        jt.tap(R, 0.6); time.sleep(0.8)
        shot('6_card_johto')
        jt.tap(R, 0.6); time.sleep(0.8)
        shot('7_card_wrapped_kanto')
        to_field()
    stage('card_johto_pages', s_card_johto)

    def s_card_hoenn():
        flag(F_HOENN_TICKET); flag(EXT+64); flag(tier12(2,0)); flag(tier123(2,0))
        jt.command(10); time.sleep(3.5)
        jt.tap(R, 0.6); time.sleep(0.8); jt.tap(R, 0.6); time.sleep(0.8)
        shot('8_card_hoenn')
        jt.tap(L, 0.6); time.sleep(0.8)
        shot('9_card_back_to_johto_via_L')
        to_field()
    stage('card_hoenn_page', s_card_hoenn)

    def s_popups():
        jt.command(2, ng, nn, 20, 12); time.sleep(0.9)
        shot('10_popup_newbark_a'); time.sleep(0.9); shot('10_popup_newbark_b')
        jt.wait_idle()
        jt.command(2, vg, vn, 39, 46); time.sleep(0.9)
        shot('11_popup_violet_a'); time.sleep(0.9); shot('11_popup_violet_b')
        jt.wait_idle()
    stage('johto_popups', s_popups)

    def s_townmap_johto():
        jt.command(13); time.sleep(3.5)
        shot('12_townmap_in_violet')
        jt.tap(R, 0.6); time.sleep(2.0)
        shot('13_townmap_R')
        to_field()
    stage('townmap_in_johto', s_townmap_johto)

    def s_fly_violet():
        jt.command(2, pg, pn, 6, 9); time.sleep(3); jt.wait_idle()
        jt.command(11); time.sleep(4.0)
        shot('14_fly_open_kanto_page')
        jt.tap(R, 0.6); time.sleep(2.2)
        shot('15_fly_johto_page')
        for _ in range(6): jt.tap(LEFT, 0.35)
        for _ in range(6): jt.tap(UP, 0.35)
        time.sleep(0.5)
        shot('16_fly_cursor_on_violet')
        jt.tap(A, 0.5)
        time.sleep(6.0)
        s = jt.wait_idle(timeout=90)
        res['fly_arrival'] = [jt.mapname(s['group'], s['num']), s['x'], s['y']]
        log('FLY ARRIVAL', res['fly_arrival'])
        time.sleep(0.5); shot('17_fly_arrived_violet')
    stage('fly_to_violet', s_fly_violet)

    def s_fly_hoenn():
        jt.command(11); time.sleep(4.0)
        shot('18_fly_from_violet_opens_on_johto')
        jt.tap(R, 0.6); time.sleep(2.2)
        shot('19_fly_hoenn_page')
        jt.tap(R, 0.6); time.sleep(2.2)
        shot('20_fly_wrapped_kanto')
        to_field()
    stage('fly_hoenn_page', s_fly_hoenn)
    json.dump(res, open('ui_results.json','w'), indent=1)
    log('DONE', res)
finally:
    jt.stop()
