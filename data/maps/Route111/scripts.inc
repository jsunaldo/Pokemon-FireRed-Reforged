Route111_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, Route111_OnLoad_HLeg
	map_script MAP_SCRIPT_ON_TRANSITION, HR1_Route111_OnTransition
	.byte 0

@ Desert sandstorm (Emerald Legacy: CheckSetSandstorm on transition + Sand/Sun trigger tiles). No goggles gate.
Route111_EventScript_CheckSetSandstorm::
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	goto_if_lt VAR_TEMP_1, 34, Route111_EventScript_EndCheckSetSandstorm
	goto_if_gt VAR_TEMP_1, 107, Route111_EventScript_EndCheckSetSandstorm
	goto_if_gt VAR_TEMP_1, 72, Route111_EventScript_SetSandstorm
	goto_if_gt VAR_TEMP_0, 2000, Route111_EventScript_EndCheckSetSandstorm
	goto_if_lt VAR_TEMP_0, 8, Route111_EventScript_EndCheckSetSandstorm
Route111_EventScript_SetSandstorm::
	setweather WEATHER_SANDSTORM
Route111_EventScript_EndCheckSetSandstorm::
	return

Route111_EventScript_SunTrigger::
	setweather WEATHER_SUNNY
	doweather
	end

Route111_EventScript_SandstormTrigger::
	setweather WEATHER_SANDSTORM
	doweather
	end

Route111_EventScript_Man1::
	msgbox Route111_Text_ToughToKeepWinningUpTheRanks, MSGBOX_NPC
	end

Route111_EventScript_Girl::
	lock
	faceplayer
	goto_if_set FLAG_HNPC_ROUTE111_GIRL, Route111_EventScript_Girl_Done
	msgbox Route111_Text_GirlIntro, MSGBOX_DEFAULT
	checkitemspace ITEM_RAZZ_BERRY, 1
	goto_if_eq VAR_RESULT, FALSE, Route111_EventScript_Girl_NoRoom
	giveitem ITEM_RAZZ_BERRY, 1
	setflag FLAG_HNPC_ROUTE111_GIRL
	release
	end

Route111_EventScript_Girl_Done::
	msgbox Route111_Text_GirlDone, MSGBOX_DEFAULT
	release
	end

Route111_EventScript_Girl_NoRoom::
	msgbox Route111_Text_GirlNoRoom, MSGBOX_DEFAULT
	release
	end

Route111_EventScript_Item17::
	finditem ITEM_TM37_SANDSTORM
	end

Route111_EventScript_Item24::
	finditem ITEM_STARDUST
	end

Route111_EventScript_Item25::
	finditem ITEM_HP_UP
	end

Route111_EventScript_Man2::
	msgbox Route111_Text_WinstrateFamilyDestroyedMe, MSGBOX_NPC
	end

Route111_EventScript_Item41::
	finditem ITEM_ELIXIR
	end

Route111_EventScript_Hiker::
	msgbox Route111_Text_Hiker, MSGBOX_NPC
	end

Route111_EventScript_WinstrateHouseSign::
	msgbox Route111_Text_WinstrateHouseSign, MSGBOX_SIGN
	end

Route111_EventScript_RouteSignMauville::
	msgbox Route111_Text_RouteSignMauville, MSGBOX_SIGN
	end

Route111_EventScript_RouteSign112::
	msgbox Route111_Text_RouteSign112, MSGBOX_SIGN
	end

Route111_EventScript_RouteSign113::
	msgbox Route111_Text_RouteSign113, MSGBOX_SIGN
	end

Route111_EventScript_OldLadysRestStopSign::
	msgbox Route111_Text_OldLadysRestStopSign, MSGBOX_SIGN
	end

Route111_EventScript_TrainerTipsSpAtkSpDef::
	msgbox Route111_Text_TrainerTipsSpAtkSpDef, MSGBOX_SIGN
	end

Route111_EventScript_TrainerHillSign::
	msgbox Route111_Text_TrainerHillSign, MSGBOX_SIGN
	end

Route111_Text_ToughToKeepWinningUpTheRanks:
	.string "If you don't raise your POKéMON\n"
	.string "some more, it could be tough to\l"
	.string "keep winning up through the ranks.\p"
	.string "I've heard the POKéMON LEAGUE's\n"
	.string "ELITE FOUR are far stronger than\l"
	.string "any GYM LEADER.$"

Route111_Text_WinstrateFamilyDestroyedMe:
	.string "I challenged the WINSTRATE family,\n"
	.string "but four matches in a row is tough\l"
	.string "going… They destroyed me.$"

Route111_Text_WinstrateHouseSign:
	.string "“Our family's hearts beat as one!”\n"
	.string "THE WINSTRATE'S HOUSE$"

Route111_Text_RouteSignMauville:
	.string "ROUTE 111\n"
	.string "{DOWN_ARROW} MAUVILLE CITY$"

Route111_Text_RouteSign112:
	.string "ROUTE 111\n"
	.string "{LEFT_ARROW} ROUTE 112$"

Route111_Text_RouteSign113:
	.string "ROUTE 111\n"
	.string "{LEFT_ARROW} ROUTE 113$"

Route111_Text_OldLadysRestStopSign:
	.string "OLD LADY'S REST STOP\n"
	.string "“Come in and rest your tired bones.”$"

Route111_Text_TrainerTipsSpAtkSpDef:
	.string "TRAINER TIPS\p"
	.string "In addition to EXP Points, POKéMON\n"
	.string "also gain Effort Points (EVs) in\l"
	.string "battle.\p"
	.string "Stat-boosting items like CALCIUM\n"
	.string "increase EVs 10 at a time, but\l"
	.string "can't go above 100.$"

Route111_Text_TrainerHillSign:
	.string "{RIGHT_ARROW} TRAINER HILL ENTRANCE\p"
	.string "“Scale the heights, you hot-blooded\n"
	.string "TRAINERS!”$"

Route111_EventScript_Heidi::
	trainerbattle_single TRAINER_HR_HEIDI, Route111_Text_HeidiIntro, Route111_Text_HeidiDefeat
	msgbox Route111_Text_HeidiPostBattle, MSGBOX_AUTOCLOSE
	end

Route111_EventScript_Drew::
	trainerbattle_single TRAINER_HR_DREW, Route111_Text_DrewIntro, Route111_Text_DrewDefeat
	msgbox Route111_Text_DrewPostBattle, MSGBOX_AUTOCLOSE
	end

Route111_EventScript_Dusty::
	trainerbattle_single TRAINER_HR_DUSTY_1, Route111_Text_DustyIntro, Route111_Text_DustyDefeat
	msgbox Route111_Text_DustyPostBattle, MSGBOX_AUTOCLOSE
	end

Route111_EventScript_Beau::
	trainerbattle_single TRAINER_HR_BEAU, Route111_Text_BeauIntro, Route111_Text_BeauDefeat
	msgbox Route111_Text_BeauPostBattle, MSGBOX_AUTOCLOSE
	end

Route111_EventScript_Becky::
	trainerbattle_single TRAINER_HR_BECKY, Route111_Text_BeckyIntro, Route111_Text_BeckyDefeat
	msgbox Route111_Text_BeckyPostBattle, MSGBOX_AUTOCLOSE
	end

Route111_EventScript_Irene::
	trainerbattle_single TRAINER_HR_IRENE, Route111_Text_IreneIntro, Route111_Text_IreneDefeat
	msgbox Route111_Text_IrenePostBattle, MSGBOX_AUTOCLOSE
	end

Route111_EventScript_Travis::
	trainerbattle_single TRAINER_HR_TRAVIS, Route111_Text_TravisIntro, Route111_Text_TravisDefeat
	msgbox Route111_Text_TravisPostBattle, MSGBOX_AUTOCLOSE
	end

Route111_EventScript_Daisuke::
	trainerbattle_single TRAINER_HR_DAISUKE, Route111_Text_DaisukeIntro, Route111_Text_DaisukeDefeat
	msgbox Route111_Text_DaisukePostBattle, MSGBOX_AUTOCLOSE
	end

Route111_EventScript_Brooke::
	trainerbattle_single TRAINER_HR_BROOKE_1, Route111_Text_BrookeIntro, Route111_Text_BrookeDefeat
	msgbox Route111_Text_BrookePostBattle, MSGBOX_AUTOCLOSE
	end

Route111_EventScript_Wilton::
	trainerbattle_single TRAINER_HR_WILTON_1, Route111_Text_WiltonIntro, Route111_Text_WiltonDefeat
	msgbox Route111_Text_WiltonPostBattle, MSGBOX_AUTOCLOSE
	end

Route111_EventScript_Tyron::
	trainerbattle_single TRAINER_HR_TYRON, Route111_Text_TyronIntro, Route111_Text_TyronDefeat
	msgbox Route111_Text_TyronPostBattle, MSGBOX_AUTOCLOSE
	end

Route111_EventScript_Celina::
	trainerbattle_single TRAINER_HR_CELINA, Route111_Text_CelinaIntro, Route111_Text_CelinaDefeat
	msgbox Route111_Text_CelinaPostBattle, MSGBOX_AUTOCLOSE
	end

Route111_EventScript_Bianca::
	trainerbattle_single TRAINER_HR_BIANCA, Route111_Text_BiancaIntro, Route111_Text_BiancaDefeat
	msgbox Route111_Text_BiancaPostBattle, MSGBOX_AUTOCLOSE
	end

Route111_EventScript_Hayden::
	trainerbattle_single TRAINER_HR_HAYDEN, Route111_Text_HaydenIntro, Route111_Text_HaydenDefeat
	msgbox Route111_Text_HaydenPostBattle, MSGBOX_AUTOCLOSE
	end

Route111_EventScript_Bryan::
	trainerbattle_single TRAINER_HR_BRYAN, Route111_Text_BryanIntro, Route111_Text_BryanDefeat
	msgbox Route111_Text_BryanPostBattle, MSGBOX_AUTOCLOSE
	end

Route111_EventScript_Celia::
	trainerbattle_single TRAINER_HR_CELIA, Route111_Text_CeliaIntro, Route111_Text_CeliaDefeat
	msgbox Route111_Text_CeliaPostBattle, MSGBOX_AUTOCLOSE
	end

Route111_EventScript_Branden::
	trainerbattle_single TRAINER_HR_BRANDEN, Route111_Text_BrandenIntro, Route111_Text_BrandenDefeat
	msgbox Route111_Text_BrandenPostBattle, MSGBOX_AUTOCLOSE
	end

Route111_Text_HeidiIntro:
	.string "I'm having a picnic in the desert.\p"
	.string "You can always find a TRAINER,\n"
	.string "so I can enjoy a battle here, too!$"

Route111_Text_HeidiDefeat:
	.string "Ohhh! You're mean!$"

Route111_Text_HeidiPostBattle:
	.string "When you're battling in a sandstorm,\n"
	.string "watch out for your POKéMON's HP.\p"
	.string "It can faint if you don't keep\n"
	.string "an eye on it!$"

Route111_Text_DrewIntro:
	.string "Oh, hey! Those GO-GOGGLES suit you.\n"
	.string "But I think they look better on me.\p"
	.string "Let's decide who they look better\n"
	.string "on with a battle!$"

Route111_Text_DrewDefeat:
	.string "I couldn't see what was happening\n"
	.string "at my sides because of the\l"
	.string "GO-GOGGLES.$"

Route111_Text_DrewPostBattle:
	.string "The GO-GOGGLES make it possible to\n"
	.string "get through sandstorms.\l"
	.string "That makes me happy!$"

Route111_Text_DustyIntro:
	.string "For thirty years I have searched for\n"
	.string "ancient ruins!\l"
	.string "I am to be challenged?$"

Route111_Text_DustyDefeat:
	.string "While I have searched for ruins,\n"
	.string "I've not searched for strong\l"
	.string "POKéMON.$"

Route111_Text_DustyPostBattle:
	.string "For thirty years I have searched for\n"
	.string "ancient ruins!\p"
	.string "No, wait, was that forty years?\n"
	.string "Which was it now?$"

Route111_Text_BeauIntro:
	.string "Wearing these GO-GOGGLES makes me\n"
	.string "feel like a superhero.\l"
	.string "Right now, nobody can beat me!$"

Route111_Text_BeauDefeat:
	.string "I can't win on spirit alone...$"

Route111_Text_BeauPostBattle:
	.string "I'm going to be a real hero one\n"
	.string "day. I'm going to work harder to\l"
	.string "make me and my POKéMON stronger.$"

Route111_Text_BeckyIntro:
	.string "I heard there are fossils to be\n"
	.string "found in the desert. Where could\l"
	.string "they be?$"

Route111_Text_BeckyDefeat:
	.string "I came up short...$"

Route111_Text_BeckyPostBattle:
	.string "If they can find fossils in the\n"
	.string "desert, it must have been a sea\l"
	.string "before.$"

Route111_Text_IreneIntro:
	.string "I don't know where you're going,\n"
	.string "but would you like to battle?$"

Route111_Text_IreneDefeat:
	.string "Oh, you're disgustingly good!$"

Route111_Text_IrenePostBattle:
	.string "I'm thinking that I should go to\n"
	.string "MT. CHIMNEY, but the view around\l"
	.string "here is very nice, too.$"

Route111_Text_TravisIntro:
	.string "I'm full of pep!\n"
	.string "And my POKéMON is peppy, too!$"

Route111_Text_TravisDefeat:
	.string "My POKéMON lost its pep...$"

Route111_Text_TravisPostBattle:
	.string "When I see a TRAINER with a lot of\n"
	.string "pep, I can't help looking.$"

Route111_Text_DaisukeIntro:
	.string "To train myself, I challenge all\n"
	.string "whom I meet!$"

Route111_Text_DaisukeDefeat:
	.string "Uncle! I give up!$"

Route111_Text_DaisukePostBattle:
	.string "All I can do is keep training until\n"
	.string "I can defeat strong TRAINERS such\l"
	.string "as yourself.$"

Route111_Text_BrookeIntro:
	.string "Oh, your POKéMON look like serious\n"
	.string "actors.\l"
	.string "I have to ask you for an engagement.$"

Route111_Text_BrookeDefeat:
	.string "They didn't just look strong,\n"
	.string "they are strong!$"

Route111_Text_BrookePostBattle:
	.string "I thought I was raising my POKéMON\n"
	.string "diligently, but, oh no, there is still\l"
	.string "much to be done.$"

Route111_Text_WiltonIntro:
	.string "Show me how much you've toughened\n"
	.string "your POKéMON.$"

Route111_Text_WiltonDefeat:
	.string "I see, you've toughened them\n"
	.string "considerably.$"

Route111_Text_WiltonPostBattle:
	.string "POKéMON and TRAINERS learn much\n"
	.string "through battling.\p"
	.string "What's important is to never give up\n"
	.string "even if you lose.$"

Route111_Text_TyronIntro:
	.string "This is my favorite kind of POKéMON!$"

Route111_Text_TyronDefeat:
	.string "Wait! Did you get a good look at\n"
	.string "my POKéMON?$"

Route111_Text_TyronPostBattle:
	.string "When having a battle, I get a kick\n"
	.string "out of showing off my POKéMON.\p"
	.string "I bet everyone feels that way when\n"
	.string "they enter a battle!$"

Route111_Text_CelinaIntro:
	.string "Show me how to put a little\n"
	.string "excitement into my life.$"

Route111_Text_CelinaDefeat:
	.string "Oh... My...\n"
	.string "That was too much excitement.$"

Route111_Text_CelinaPostBattle:
	.string "My pulse is still racing.\n"
	.string "You're one fabulous TRAINER.$"

Route111_Text_BiancaIntro:
	.string "Did you come from MAUVILLE?\n"
	.string "Then you should be full of energy!$"

Route111_Text_BiancaDefeat:
	.string "Ooh lala!\n"
	.string "That's a lot to take!$"

Route111_Text_BiancaPostBattle:
	.string "This road here...\n"
	.string "You have quite a ways to travel.$"

Route111_Text_HaydenIntro:
	.string "When you're as famished as I am,\n"
	.string "there is no room for pity!$"

Route111_Text_HaydenDefeat:
	.string "Groan...$"

Route111_Text_HaydenPostBattle:
	.string "My stomach is grumbling!\n"
	.string "Maybe I can grill some BERRIES...$"

Route111_Text_BryanIntro:
	.string "How tough are you?\n"
	.string "We shall expose that secret!$"

Route111_Text_BryanDefeat:
	.string "Oh! Your strength!\n"
	.string "It is shrouded in mystery!$"

Route111_Text_BryanPostBattle:
	.string "This desert hoards mysteries in\n"
	.string "its shifting sands!$"

Route111_Text_CeliaIntro:
	.string "I shouldn't have come to a place\n"
	.string "like this for a picnic!$"

Route111_Text_CeliaDefeat:
	.string "Aww!\n"
	.string "I really shouldn't have come!$"

Route111_Text_CeliaPostBattle:
	.string "In a sandstorm like this, I can't set\n"
	.string "the places for a picnic even with my\l"
	.string "GO-GOGGLES on...$"

Route111_Text_BrandenIntro:
	.string "I'll give you some of my sandwich\n"
	.string "if you'll lose.$"

Route111_Text_BrandenDefeat:
	.string "Tch! I thought a sandwich would be\n"
	.string "enough of a bribe...$"

Route111_Text_BrandenPostBattle:
	.string "My SANDSHREW loves eating\n"
	.string "my sandwiches.$"

Route111_Text_GirlIntro:
	.string "I water my plants every day. They\n"
	.string "grew so well! Please take this RAZZ\l"
	.string "BERRY.$"

Route111_Text_GirlDone:
	.string "My BERRY plants keep growing. I hope\n"
	.string "they never stop.$"

Route111_Text_GirlNoRoom:
	.string "Oh, your BAG is full.\p"
	.string "Come back when you have room.$"

Route111_Text_Hiker:
	.string "There's a tower of sand out here,\n"
	.string "they say.\p"
	.string "It comes and goes with the wind.\p"
	.string "I call it the MIRAGE TOWER.$"

Route111_OnLoad_HLeg::
	call_if_unset FLAG_HLEG_DOORS_OPENED, Route111_EventScript_HLegCloseRegiEntrance
	call_if_set FLAG_JFOSSIL_MIRAGE_GONE, Route111_EventScript_RemoveMirageTower
	end

@ The MIRAGE TOWER stands until a 4F fossil is taken; then it is plain sand for good.
Route111_EventScript_MirageTowerEntrance::
	lockall
	goto_if_set FLAG_JFOSSIL_MIRAGE_GONE, Route111_EventScript_MirageTowerGone
	warp MAP_MIRAGE_TOWER_1F, 0
	waitstate
	end

Route111_EventScript_MirageTowerGone::
	releaseall
	end

Route111_EventScript_RemoveMirageTower::
	setmetatile 18, 53, 0x299, FALSE
	setmetatile 19, 53, 0x299, FALSE
	setmetatile 20, 53, 0x299, FALSE
	setmetatile 18, 54, 0x299, FALSE
	setmetatile 19, 54, 0x299, FALSE
	setmetatile 20, 54, 0x299, FALSE
	setmetatile 18, 55, 0x299, FALSE
	setmetatile 19, 55, 0x299, FALSE
	setmetatile 20, 55, 0x299, FALSE
	setmetatile 18, 56, 0x299, FALSE
	setmetatile 19, 56, 0x299, FALSE
	setmetatile 20, 56, 0x299, FALSE
	setmetatile 18, 57, 0x29c, FALSE
	setmetatile 19, 57, 0x29c, FALSE
	setmetatile 20, 57, 0x29c, FALSE
	setmetatile 18, 58, 0x121, FALSE
	setmetatile 19, 58, 0x121, FALSE
	setmetatile 20, 58, 0x121, FALSE
	return

Route111_EventScript_HLegCloseRegiEntrance::
	setmetatile 29, 86, METATILE_Hoenn_General_RockWall_RockBase, TRUE
	setmetatile 29, 87, METATILE_Hoenn_General_RockWall_SandBase, TRUE
	return
