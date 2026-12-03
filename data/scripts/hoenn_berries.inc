@ v3 Hoenn berry trees (hr3): Emerald's growing trees become one-time pickups, the same way as Johto's (data/scripts/johto_items.inc):
@ interact with the tree, get the berry Emerald Legacy plants there, flag set, later visits say the tree is empty.
@ Yield = Emerald's initial yield for the tree (the berry's minYield; no watering in v3).

Route102_EventScript_BerryTree1::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE102_T1, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_ORAN_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_ORAN_BERRY, 2
	setflag FLAG_HBERRY_ROUTE102_T1
	releaseall
	end

Route102_EventScript_BerryTree2::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE102_T2, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_PECHA_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_PECHA_BERRY, 2
	setflag FLAG_HBERRY_ROUTE102_T2
	releaseall
	end

Route103_EventScript_BerryTree1::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE103_T1, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_CHERI_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_CHERI_BERRY, 2
	setflag FLAG_HBERRY_ROUTE103_T1
	releaseall
	end

Route103_EventScript_BerryTree2::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE103_T2, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_LEPPA_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_LEPPA_BERRY, 2
	setflag FLAG_HBERRY_ROUTE103_T2
	releaseall
	end

Route103_EventScript_BerryTree3::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE103_T3, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_CHERI_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_CHERI_BERRY, 2
	setflag FLAG_HBERRY_ROUTE103_T3
	releaseall
	end

Route104_EventScript_BerryTree1::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE104_T1, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_CHERI_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_CHERI_BERRY, 2
	setflag FLAG_HBERRY_ROUTE104_T1
	releaseall
	end

Route104_EventScript_BerryTree2::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE104_T2, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_LEPPA_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_LEPPA_BERRY, 2
	setflag FLAG_HBERRY_ROUTE104_T2
	releaseall
	end

Route104_EventScript_BerryTree3::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE104_T3, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_ORAN_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_ORAN_BERRY, 2
	setflag FLAG_HBERRY_ROUTE104_T3
	releaseall
	end

Route104_EventScript_BerryTree4::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE104_T4, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_PECHA_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_PECHA_BERRY, 2
	setflag FLAG_HBERRY_ROUTE104_T4
	releaseall
	end

Route104_EventScript_BerryTree5::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE104_T5, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_ORAN_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_ORAN_BERRY, 2
	setflag FLAG_HBERRY_ROUTE104_T5
	releaseall
	end

Route104_EventScript_BerryTree6::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE104_T6, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_CHERI_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_CHERI_BERRY, 2
	setflag FLAG_HBERRY_ROUTE104_T6
	releaseall
	end

Route110_EventScript_BerryTree1::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE110_T1, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_NANAB_BERRY, 3
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_NANAB_BERRY, 3
	setflag FLAG_HBERRY_ROUTE110_T1
	releaseall
	end

Route110_EventScript_BerryTree2::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE110_T2, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_NANAB_BERRY, 3
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_NANAB_BERRY, 3
	setflag FLAG_HBERRY_ROUTE110_T2
	releaseall
	end

Route110_EventScript_BerryTree3::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE110_T3, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_NANAB_BERRY, 3
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_NANAB_BERRY, 3
	setflag FLAG_HBERRY_ROUTE110_T3
	releaseall
	end

Route111_EventScript_BerryTree1::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE111_T1, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_RAZZ_BERRY, 3
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_RAZZ_BERRY, 3
	setflag FLAG_HBERRY_ROUTE111_T1
	releaseall
	end

Route111_EventScript_BerryTree2::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE111_T2, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_RAZZ_BERRY, 3
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_RAZZ_BERRY, 3
	setflag FLAG_HBERRY_ROUTE111_T2
	releaseall
	end

Route111_EventScript_BerryTree3::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE111_T3, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_ORAN_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_ORAN_BERRY, 2
	setflag FLAG_HBERRY_ROUTE111_T3
	releaseall
	end

Route111_EventScript_BerryTree4::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE111_T4, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_ORAN_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_ORAN_BERRY, 2
	setflag FLAG_HBERRY_ROUTE111_T4
	releaseall
	end

Route112_EventScript_BerryTree1::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE112_T1, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_RAWST_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_RAWST_BERRY, 2
	setflag FLAG_HBERRY_ROUTE112_T1
	releaseall
	end

Route112_EventScript_BerryTree2::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE112_T2, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_PECHA_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_PECHA_BERRY, 2
	setflag FLAG_HBERRY_ROUTE112_T2
	releaseall
	end

Route112_EventScript_BerryTree3::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE112_T3, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_PECHA_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_PECHA_BERRY, 2
	setflag FLAG_HBERRY_ROUTE112_T3
	releaseall
	end

Route112_EventScript_BerryTree4::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE112_T4, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_RAWST_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_RAWST_BERRY, 2
	setflag FLAG_HBERRY_ROUTE112_T4
	releaseall
	end

Route114_EventScript_BerryTree1::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE114_T1, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_PERSIM_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_PERSIM_BERRY, 2
	setflag FLAG_HBERRY_ROUTE114_T1
	releaseall
	end

Route114_EventScript_BerryTree2::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE114_T2, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_PERSIM_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_PERSIM_BERRY, 2
	setflag FLAG_HBERRY_ROUTE114_T2
	releaseall
	end

Route114_EventScript_BerryTree3::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE114_T3, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_PERSIM_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_PERSIM_BERRY, 2
	setflag FLAG_HBERRY_ROUTE114_T3
	releaseall
	end

Route115_EventScript_BerryTree1::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE115_T1, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_KELPSY_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_KELPSY_BERRY, 2
	setflag FLAG_HBERRY_ROUTE115_T1
	releaseall
	end

Route115_EventScript_BerryTree2::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE115_T2, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_HONDEW_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_HONDEW_BERRY, 2
	setflag FLAG_HBERRY_ROUTE115_T2
	releaseall
	end

Route115_EventScript_BerryTree3::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE115_T3, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_TAMATO_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_TAMATO_BERRY, 2
	setflag FLAG_HBERRY_ROUTE115_T3
	releaseall
	end

Route115_EventScript_BerryTree4::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE115_T4, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_BLUK_BERRY, 3
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_BLUK_BERRY, 3
	setflag FLAG_HBERRY_ROUTE115_T4
	releaseall
	end

Route115_EventScript_BerryTree5::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE115_T5, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_BLUK_BERRY, 3
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_BLUK_BERRY, 3
	setflag FLAG_HBERRY_ROUTE115_T5
	releaseall
	end

Route116_EventScript_BerryTree1::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE116_T1, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_PINAP_BERRY, 3
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_PINAP_BERRY, 3
	setflag FLAG_HBERRY_ROUTE116_T1
	releaseall
	end

Route116_EventScript_BerryTree2::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE116_T2, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_CHESTO_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_CHESTO_BERRY, 2
	setflag FLAG_HBERRY_ROUTE116_T2
	releaseall
	end

Route116_EventScript_BerryTree3::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE116_T3, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_CHESTO_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_CHESTO_BERRY, 2
	setflag FLAG_HBERRY_ROUTE116_T3
	releaseall
	end

Route116_EventScript_BerryTree4::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE116_T4, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_PINAP_BERRY, 3
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_PINAP_BERRY, 3
	setflag FLAG_HBERRY_ROUTE116_T4
	releaseall
	end

Route117_EventScript_BerryTree1::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE117_T1, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_WEPEAR_BERRY, 3
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_WEPEAR_BERRY, 3
	setflag FLAG_HBERRY_ROUTE117_T1
	releaseall
	end

Route117_EventScript_BerryTree2::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE117_T2, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_WEPEAR_BERRY, 3
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_WEPEAR_BERRY, 3
	setflag FLAG_HBERRY_ROUTE117_T2
	releaseall
	end

Route117_EventScript_BerryTree3::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE117_T3, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_WEPEAR_BERRY, 3
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_WEPEAR_BERRY, 3
	setflag FLAG_HBERRY_ROUTE117_T3
	releaseall
	end

Route118_EventScript_BerryTree1::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE118_T1, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_SITRUS_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_SITRUS_BERRY, 2
	setflag FLAG_HBERRY_ROUTE118_T1
	releaseall
	end

Route118_EventScript_BerryTree2::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE118_T2, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_SITRUS_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_SITRUS_BERRY, 2
	setflag FLAG_HBERRY_ROUTE118_T2
	releaseall
	end

Route119_EventScript_BerryTree1::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE119_T1, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_POMEG_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_POMEG_BERRY, 2
	setflag FLAG_HBERRY_ROUTE119_T1
	releaseall
	end

Route119_EventScript_BerryTree2::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE119_T2, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_QUALOT_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_QUALOT_BERRY, 2
	setflag FLAG_HBERRY_ROUTE119_T2
	releaseall
	end

Route119_EventScript_BerryTree3::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE119_T3, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_GREPA_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_GREPA_BERRY, 2
	setflag FLAG_HBERRY_ROUTE119_T3
	releaseall
	end

Route119_EventScript_BerryTree4::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE119_T4, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_HONDEW_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_HONDEW_BERRY, 2
	setflag FLAG_HBERRY_ROUTE119_T4
	releaseall
	end

Route119_EventScript_BerryTree5::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE119_T5, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_TAMATO_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_TAMATO_BERRY, 2
	setflag FLAG_HBERRY_ROUTE119_T5
	releaseall
	end

Route119_EventScript_BerryTree6::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE119_T6, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_SITRUS_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_SITRUS_BERRY, 2
	setflag FLAG_HBERRY_ROUTE119_T6
	releaseall
	end

Route119_EventScript_BerryTree7::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE119_T7, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_LEPPA_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_LEPPA_BERRY, 2
	setflag FLAG_HBERRY_ROUTE119_T7
	releaseall
	end

Route120_EventScript_BerryTree1::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE120_T1, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_WEPEAR_BERRY, 3
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_WEPEAR_BERRY, 3
	setflag FLAG_HBERRY_ROUTE120_T1
	releaseall
	end

Route120_EventScript_BerryTree2::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE120_T2, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_PINAP_BERRY, 3
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_PINAP_BERRY, 3
	setflag FLAG_HBERRY_ROUTE120_T2
	releaseall
	end

Route120_EventScript_BerryTree3::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE120_T3, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_NANAB_BERRY, 3
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_NANAB_BERRY, 3
	setflag FLAG_HBERRY_ROUTE120_T3
	releaseall
	end

Route120_EventScript_BerryTree4::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE120_T4, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_RAZZ_BERRY, 3
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_RAZZ_BERRY, 3
	setflag FLAG_HBERRY_ROUTE120_T4
	releaseall
	end

Route120_EventScript_BerryTree5::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE120_T5, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_ASPEAR_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_ASPEAR_BERRY, 2
	setflag FLAG_HBERRY_ROUTE120_T5
	releaseall
	end

Route120_EventScript_BerryTree6::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE120_T6, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_ASPEAR_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_ASPEAR_BERRY, 2
	setflag FLAG_HBERRY_ROUTE120_T6
	releaseall
	end

Route120_EventScript_BerryTree7::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE120_T7, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_ASPEAR_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_ASPEAR_BERRY, 2
	setflag FLAG_HBERRY_ROUTE120_T7
	releaseall
	end

Route120_EventScript_BerryTree8::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE120_T8, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_PECHA_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_PECHA_BERRY, 2
	setflag FLAG_HBERRY_ROUTE120_T8
	releaseall
	end

Route120_EventScript_BerryTree9::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE120_T9, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_PECHA_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_PECHA_BERRY, 2
	setflag FLAG_HBERRY_ROUTE120_T9
	releaseall
	end

Route120_EventScript_BerryTree10::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE120_T10, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_PECHA_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_PECHA_BERRY, 2
	setflag FLAG_HBERRY_ROUTE120_T10
	releaseall
	end

Route121_EventScript_BerryTree1::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE121_T1, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_PERSIM_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_PERSIM_BERRY, 2
	setflag FLAG_HBERRY_ROUTE121_T1
	releaseall
	end

Route121_EventScript_BerryTree2::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE121_T2, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_ASPEAR_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_ASPEAR_BERRY, 2
	setflag FLAG_HBERRY_ROUTE121_T2
	releaseall
	end

Route121_EventScript_BerryTree3::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE121_T3, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_RAWST_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_RAWST_BERRY, 2
	setflag FLAG_HBERRY_ROUTE121_T3
	releaseall
	end

Route121_EventScript_BerryTree4::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE121_T4, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_CHESTO_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_CHESTO_BERRY, 2
	setflag FLAG_HBERRY_ROUTE121_T4
	releaseall
	end

Route121_EventScript_BerryTree5::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE121_T5, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_NANAB_BERRY, 3
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_NANAB_BERRY, 3
	setflag FLAG_HBERRY_ROUTE121_T5
	releaseall
	end

Route121_EventScript_BerryTree6::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE121_T6, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_NANAB_BERRY, 3
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_NANAB_BERRY, 3
	setflag FLAG_HBERRY_ROUTE121_T6
	releaseall
	end

Route123_EventScript_BerryTree1::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE123_T1, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_POMEG_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_POMEG_BERRY, 2
	setflag FLAG_HBERRY_ROUTE123_T1
	releaseall
	end

Route123_EventScript_BerryTree2::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE123_T2, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_POMEG_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_POMEG_BERRY, 2
	setflag FLAG_HBERRY_ROUTE123_T2
	releaseall
	end

Route123_EventScript_BerryTree3::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE123_T3, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_GREPA_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_GREPA_BERRY, 2
	setflag FLAG_HBERRY_ROUTE123_T3
	releaseall
	end

Route123_EventScript_BerryTree4::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE123_T4, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_GREPA_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_GREPA_BERRY, 2
	setflag FLAG_HBERRY_ROUTE123_T4
	releaseall
	end

Route123_EventScript_BerryTree5::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE123_T5, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_LEPPA_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_LEPPA_BERRY, 2
	setflag FLAG_HBERRY_ROUTE123_T5
	releaseall
	end

Route123_EventScript_BerryTree6::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE123_T6, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_LEPPA_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_LEPPA_BERRY, 2
	setflag FLAG_HBERRY_ROUTE123_T6
	releaseall
	end

Route123_EventScript_BerryTree7::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE123_T7, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_HONDEW_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_HONDEW_BERRY, 2
	setflag FLAG_HBERRY_ROUTE123_T7
	releaseall
	end

Route123_EventScript_BerryTree8::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE123_T8, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_HONDEW_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_HONDEW_BERRY, 2
	setflag FLAG_HBERRY_ROUTE123_T8
	releaseall
	end

Route123_EventScript_BerryTree9::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE123_T9, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_TAMATO_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_TAMATO_BERRY, 2
	setflag FLAG_HBERRY_ROUTE123_T9
	releaseall
	end

Route123_EventScript_BerryTree10::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE123_T10, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_TAMATO_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_TAMATO_BERRY, 2
	setflag FLAG_HBERRY_ROUTE123_T10
	releaseall
	end

Route123_EventScript_BerryTree11::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE123_T11, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_QUALOT_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_QUALOT_BERRY, 2
	setflag FLAG_HBERRY_ROUTE123_T11
	releaseall
	end

Route123_EventScript_BerryTree12::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE123_T12, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_QUALOT_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_QUALOT_BERRY, 2
	setflag FLAG_HBERRY_ROUTE123_T12
	releaseall
	end

Route123_EventScript_BerryTree13::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE123_T13, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_KELPSY_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_KELPSY_BERRY, 2
	setflag FLAG_HBERRY_ROUTE123_T13
	releaseall
	end

Route123_EventScript_BerryTree14::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE123_T14, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_KELPSY_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_KELPSY_BERRY, 2
	setflag FLAG_HBERRY_ROUTE123_T14
	releaseall
	end

Route123_EventScript_BerryTree15::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE123_T15, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_PECHA_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_PECHA_BERRY, 2
	setflag FLAG_HBERRY_ROUTE123_T15
	releaseall
	end

Route123_EventScript_BerryTree16::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE123_T16, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_SITRUS_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_SITRUS_BERRY, 2
	setflag FLAG_HBERRY_ROUTE123_T16
	releaseall
	end

Route123_EventScript_BerryTree17::
	lockall
	goto_if_set FLAG_HBERRY_ROUTE123_T17, JohtoItem_EventScript_BerryTreeEmpty
	checkitemspace ITEM_RAWST_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, JohtoItem_EventScript_BerryTreeBagFull
	msgbox HoennBerry_Text_TreeFruit, MSGBOX_DEFAULT
	giveitem ITEM_RAWST_BERRY, 2
	setflag FLAG_HBERRY_ROUTE123_T17
	releaseall
	end

HoennBerry_Text_TreeFruit:
	.string "BERRIES are hanging from the tree!$"
