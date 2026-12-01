Route103_MapScripts::
	.byte 0

Route103_EventScript_Man::
	msgbox Route103_Text_ShortcutToOldale, MSGBOX_NPC
	end

Route103_EventScript_Boy::
	msgbox Route103_Text_ShouldHaveBroughtPotion, MSGBOX_NPC
	end

Route103_EventScript_Item12::
	finditem ITEM_GUARD_SPEC
	end

Route103_EventScript_Item19::
	finditem ITEM_PP_UP
	end

Route103_EventScript_RouteSign::
	msgbox Route103_Text_RouteSign, MSGBOX_SIGN
	end

Route103_Text_ShortcutToOldale:
	.string "If you cross the sea from here,\n"
	.string "it'll be a shortcut to OLDALE TOWN.\p"
	.string "Fufufu, that's useful, isn't it?$"

Route103_Text_ShouldHaveBroughtPotion:
	.string "My POKéMON is staggeringly tired…\n"
	.string "I should have brought a POTION…$"

Route103_Text_RouteSign:
	.string "ROUTE 103\n"
	.string "{DOWN_ARROW} OLDALE TOWN$"

Route103_EventScript_Daisy::
	trainerbattle_single TRAINER_HR_DAISY, Route103_Text_DaisyIntro, Route103_Text_DaisyDefeated
	msgbox Route103_Text_DaisyPostBattle, MSGBOX_AUTOCLOSE
	end

Route103_EventScript_Liv::
	trainerbattle_double TRAINER_HR_AMY_AND_LIV_1, Route103_Text_LivIntro, Route103_Text_LivDefeated, Route103_Text_LivNotEnoughPokemon
	msgbox Route103_Text_LivPostBattle, MSGBOX_AUTOCLOSE
	end

Route103_EventScript_Amy::
	trainerbattle_double TRAINER_HR_AMY_AND_LIV_1, Route103_Text_AmyIntro, Route103_Text_AmyDefeated, Route103_Text_AmyNotEnoughPokemon
	msgbox Route103_Text_AmyPostBattle, MSGBOX_AUTOCLOSE
	end

Route103_EventScript_Andrew::
	trainerbattle_single TRAINER_HR_ANDREW, Route103_Text_AndrewIntro, Route103_Text_AndrewDefeated
	msgbox Route103_Text_AndrewPostBattle, MSGBOX_AUTOCLOSE
	end

Route103_EventScript_Miguel::
	trainerbattle_single TRAINER_HR_MIGUEL_1, Route103_Text_MiguelIntro, Route103_Text_MiguelDefeated
	msgbox Route103_Text_MiguelPostBattle, MSGBOX_AUTOCLOSE
	end

Route103_EventScript_Rhett::
	trainerbattle_single TRAINER_HR_RHETT, Route103_Text_RhettIntro, Route103_Text_RhettDefeated
	msgbox Route103_Text_RhettPostBattle, MSGBOX_AUTOCLOSE
	end

Route103_EventScript_Marcos::
	trainerbattle_single TRAINER_HR_MARCOS, Route103_Text_MarcosIntro, Route103_Text_MarcosDefeated
	msgbox Route103_Text_MarcosPostBattle, MSGBOX_AUTOCLOSE
	end

Route103_EventScript_Isabelle::
	trainerbattle_single TRAINER_HR_ISABELLE, Route103_Text_IsabelleIntro, Route103_Text_IsabelleDefeated
	msgbox Route103_Text_IsabellePostBattle, MSGBOX_AUTOCLOSE
	end

Route103_EventScript_Pete::
	trainerbattle_single TRAINER_HR_PETE, Route103_Text_PeteIntro, Route103_Text_PeteDefeated
	msgbox Route103_Text_PetePostBattle, MSGBOX_AUTOCLOSE
	end

Route103_Text_DaisyIntro:
	.string "Did you feel the tug of our\n"
	.string "soul-soothing fragrance?$"

Route103_Text_DaisyDefeated:
	.string "You weren't led astray by our\n"
	.string "aroma...$"

Route103_Text_DaisyPostBattle:
	.string "Aromatherapy is a form of mental\n"
	.string "healing that works with fragrances.$"

Route103_Text_LivIntro:
	.string "LIV: We battle together as one\n"
	.string "team.$"

Route103_Text_LivDefeated:
	.string "LIV: Oh, we lost, big sister...$"

Route103_Text_LivPostBattle:
	.string "LIV: We work perfectly together,\n"
	.string "me and my big sister...\p"
	.string "But we still lost...$"

Route103_Text_LivNotEnoughPokemon:
	.string "LIV: If you want to battle us,\n"
	.string "you have to have two POKéMON!\l"
	.string "It's not fair if you don't!$"

Route103_Text_AmyIntro:
	.string "AMY: I'm AMY.\n"
	.string "And this is my little sister LIV.\l"
	.string "We battle together!$"

Route103_Text_AmyDefeated:
	.string "AMY: Uh-oh, we lost.$"

Route103_Text_AmyPostBattle:
	.string "AMY: You have to think about all\n"
	.string "kinds of things when you're battling\l"
	.string "against two TRAINERS.$"

Route103_Text_AmyNotEnoughPokemon:
	.string "AMY: Uh-oh, you have only one\n"
	.string "POKéMON with you.\l"
	.string "You can't battle us like that.$"

Route103_Text_AndrewIntro:
	.string "Gah! My fishing line's all snarled\n"
	.string "up! I'm getting frustrated and\l"
	.string "mean! That's it! Battle me!$"

Route103_Text_AndrewDefeated:
	.string "Gah! Lost it!\n"
	.string "I'm even more annoyed now!$"

Route103_Text_AndrewPostBattle:
	.string "Gah, I'm still boiling mad...\n"
	.string "Grrrrr...$"

Route103_Text_MiguelIntro:
	.string "My POKéMON is delightfully adorable!\n"
	.string "Don't be shy--I'll show you!$"

Route103_Text_MiguelDefeated:
	.string "Oh, my gosh!\n"
	.string "My darling POKéMON!$"

Route103_Text_MiguelPostBattle:
	.string "My delightful POKéMON looks darling\n"
	.string "even when it's fainted!$"

Route103_Text_RhettIntro:
	.string "Whoa! How'd you get into a space\n"
	.string "this small?$"

Route103_Text_RhettDefeated:
	.string "Whoa!\n"
	.string "The kid can rock!$"

Route103_Text_RhettPostBattle:
	.string "Do you like cramped quarters\n"
	.string "like this?$"

Route103_Text_MarcosIntro:
	.string "Did my guitar's wailing draw you in?$"

Route103_Text_MarcosDefeated:
	.string "My one-man show is ruined...$"

Route103_Text_MarcosPostBattle:
	.string "I was playing my guitar where few\n"
	.string "people were around, but a lot of\l"
	.string "fans have gathered.\p"
	.string "Heh, maybe I should turn pro.$"

Route103_Text_IsabelleIntro:
	.string "Watch where you're going!\n"
	.string "We're going to crash!$"

Route103_Text_IsabelleDefeated:
	.string "Groan...$"

Route103_Text_IsabellePostBattle:
	.string "I'm a poor swimmer so I was\n"
	.string "practicing... Sorry for almost\l"
	.string "crashing into you.$"

Route103_Text_PeteIntro:
	.string "This sort of distance...\n"
	.string "You should just swim it!$"

Route103_Text_PeteDefeated:
	.string "Oh, that's good going!$"

Route103_Text_PetePostBattle:
	.string "Oh, I understand where you're\n"
	.string "coming from now.\p"
	.string "If I had a POKéMON that trusty, I'd\n"
	.string "cross the water with it, too!$"
