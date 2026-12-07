MtEmber_RubyPath_B4F_MapScripts::
	.byte 0

MtEmber_RubyPath_B4F_EventScript_BrailleABC::
	lockall
	braillemessage Braille_Text_ABC
	waitbuttonpress
	msgbox MtEmber_RubyPath_B4F_Text_BrailleABCTranslation, MSGBOX_DEFAULT
	releaseall
	end

MtEmber_RubyPath_B4F_EventScript_BrailleGHI::
	lockall
	braillemessage Braille_Text_GHI
	waitbuttonpress
	msgbox MtEmber_RubyPath_B4F_Text_BrailleGHITranslation, MSGBOX_DEFAULT
	releaseall
	end

MtEmber_RubyPath_B4F_EventScript_BrailleMNO::
	lockall
	braillemessage Braille_Text_MNO
	waitbuttonpress
	msgbox MtEmber_RubyPath_B4F_Text_BrailleMNOTranslation, MSGBOX_DEFAULT
	releaseall
	end

MtEmber_RubyPath_B4F_EventScript_BrailleTUV::
	lockall
	braillemessage Braille_Text_TUV
	waitbuttonpress
	msgbox MtEmber_RubyPath_B4F_Text_BrailleTUVTranslation, MSGBOX_DEFAULT
	releaseall
	end

MtEmber_RubyPath_B4F_EventScript_BrailleDEF::
	lockall
	braillemessage Braille_Text_DEF
	waitbuttonpress
	msgbox MtEmber_RubyPath_B4F_Text_BrailleDEFTranslation, MSGBOX_DEFAULT
	releaseall
	end

MtEmber_RubyPath_B4F_EventScript_BrailleJKL::
	lockall
	braillemessage Braille_Text_JKL
	waitbuttonpress
	msgbox MtEmber_RubyPath_B4F_Text_BrailleJKLTranslation, MSGBOX_DEFAULT
	releaseall
	end

MtEmber_RubyPath_B4F_EventScript_BraillePQRS::
	lockall
	braillemessage Braille_Text_PQRS
	waitbuttonpress
	msgbox MtEmber_RubyPath_B4F_Text_BraillePQRSTranslation, MSGBOX_DEFAULT
	releaseall
	end

MtEmber_RubyPath_B4F_EventScript_BrailleWXYZ::
	lockall
	braillemessage Braille_Text_WXYZ
	waitbuttonpress
	msgbox MtEmber_RubyPath_B4F_Text_BrailleWXYZTranslation, MSGBOX_DEFAULT
	releaseall
	end

MtEmber_RubyPath_B4F_EventScript_BraillePeriod::
	lockall
	braillemessage Braille_Text_Period
	waitbuttonpress
	msgbox MtEmber_RubyPath_B4F_Text_BraillePeriodTranslation, MSGBOX_DEFAULT
	releaseall
	end

MtEmber_RubyPath_B4F_EventScript_BrailleComma::
	lockall
	braillemessage Braille_Text_Comma
	waitbuttonpress
	msgbox MtEmber_RubyPath_B4F_Text_BrailleCommaTranslation, MSGBOX_DEFAULT
	releaseall
	end

MtEmber_RubyPath_B4F_Text_BrailleABCTranslation:
	.string "The BRAILLE reads:\n"
	.string "ABC$"

MtEmber_RubyPath_B4F_Text_BrailleGHITranslation:
	.string "The BRAILLE reads:\n"
	.string "GHI$"

MtEmber_RubyPath_B4F_Text_BrailleMNOTranslation:
	.string "The BRAILLE reads:\n"
	.string "MNO$"

MtEmber_RubyPath_B4F_Text_BrailleTUVTranslation:
	.string "The BRAILLE reads:\n"
	.string "TUV$"

MtEmber_RubyPath_B4F_Text_BrailleDEFTranslation:
	.string "The BRAILLE reads:\n"
	.string "DEF$"

MtEmber_RubyPath_B4F_Text_BrailleJKLTranslation:
	.string "The BRAILLE reads:\n"
	.string "JKL$"

MtEmber_RubyPath_B4F_Text_BraillePQRSTranslation:
	.string "The BRAILLE reads:\n"
	.string "PQRS$"

MtEmber_RubyPath_B4F_Text_BrailleWXYZTranslation:
	.string "The BRAILLE reads:\n"
	.string "WXYZ$"

MtEmber_RubyPath_B4F_Text_BraillePeriodTranslation:
	.string "The BRAILLE reads:\n"
	.string "a period (.)$"

MtEmber_RubyPath_B4F_Text_BrailleCommaTranslation:
	.string "The BRAILLE reads:\n"
	.string "a comma (,)$"
