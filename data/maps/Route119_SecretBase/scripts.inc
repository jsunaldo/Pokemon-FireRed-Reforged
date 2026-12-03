Route119_SecretBase_MapScripts::
	.byte 0

Route119_SecretBase_EventScript_Trainer::
	msgbox Route119_SecretBase_Text_Stub, MSGBOX_NPC
	end

Route119_SecretBase_EventScript_Doll::
	msgbox Route119_SecretBase_Text_Stub, MSGBOX_NPC
	end

Route119_SecretBase_Text_Stub:
	.string "(Secret base stub - scripts pending.)$"
