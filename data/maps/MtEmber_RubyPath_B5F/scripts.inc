MtEmber_RubyPath_B5F_MapScripts::
	.byte 0

MtEmber_RubyPath_B5F_EventScript_BrailleMessage::
	lockall
	setvar VAR_0x8005, 130
	braillemessage_wait Braille_Text_Everything
	braillemessage_wait Braille_Text_HasMeaning1
	braillemessage_wait Braille_Text_Existence
	braillemessage_wait Braille_Text_HasMeaning2
	braillemessage_wait Braille_Text_BeingAlive
	braillemessage_wait Braille_Text_HasMeaning3
	braillemessage_wait Braille_Text_HaveDreams
	braillemessage Braille_Text_UsePower
	waitbuttonpress
	msgbox MtEmber_RubyPath_B5F_Text_BrailleTranslation, MSGBOX_DEFAULT
	releaseall
	end

MtEmber_RubyPath_B5F_Text_BrailleTranslation:
	.string "The BRAILLE reads:\p"
	.string "EVERYTHING HAS MEANING.\n"
	.string "EXISTENCE HAS MEANING.\p"
	.string "BEING ALIVE HAS MEANING.\p"
	.string "HAVE DREAMS.\n"
	.string "USE POWER.$"
