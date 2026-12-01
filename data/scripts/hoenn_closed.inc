@ v3 Hoenn closed doors (branch v3-hoenn-side). Every door into an out-of-scope Hoenn area is a coord event that shows one of
@ these messages and walks the player back out. Generated map edits: tools_hns/hoenn_side/close_doors.py.
@ Nothing may warp to HoennOutOfRegionStub; tools_hns/hoenn_side/reach_check.py enforces it.

Hoenn_Closed_PushBack::
	specialvar VAR_RESULT, GetPlayerFacingDirection
	goto_if_eq VAR_RESULT, DIR_NORTH, Hoenn_Closed_PushBackDown
	goto_if_eq VAR_RESULT, DIR_SOUTH, Hoenn_Closed_PushBackUp
	goto_if_eq VAR_RESULT, DIR_WEST, Hoenn_Closed_PushBackRight
	goto Hoenn_Closed_PushBackLeft

Hoenn_Closed_PushBackDown::
	applymovement LOCALID_PLAYER, Hoenn_Closed_Movement_Down
	waitmovement 0
	releaseall
	end

Hoenn_Closed_PushBackUp::
	applymovement LOCALID_PLAYER, Hoenn_Closed_Movement_Up
	waitmovement 0
	releaseall
	end

Hoenn_Closed_PushBackLeft::
	applymovement LOCALID_PLAYER, Hoenn_Closed_Movement_Left
	waitmovement 0
	releaseall
	end

Hoenn_Closed_PushBackRight::
	applymovement LOCALID_PLAYER, Hoenn_Closed_Movement_Right
	waitmovement 0
	releaseall
	end

Hoenn_Closed_Movement_Down::
	walk_down
	step_end

Hoenn_Closed_Movement_Up::
	walk_up
	step_end

Hoenn_Closed_Movement_Left::
	walk_left
	step_end

Hoenn_Closed_Movement_Right::
	walk_right
	step_end

Hoenn_Closed_UnionRoom_Npc::
	msgbox Hoenn_Closed_Text_UnionRoomNpc, MSGBOX_NPC
	end

Hoenn_Closed_TradeRoom_Npc::
	msgbox Hoenn_Closed_Text_TradeRoomNpc, MSGBOX_NPC
	end

Hoenn_Closed_UnionRoom::
	lockall
	msgbox Hoenn_Closed_Text_UnionRoom
	closemessage
	goto Hoenn_Closed_PushBack
	end

Hoenn_Closed_TradeRoom::
	lockall
	msgbox Hoenn_Closed_Text_TradeRoom
	closemessage
	goto Hoenn_Closed_PushBack
	end

Hoenn_Closed_BattleTent::
	lockall
	msgbox Hoenn_Closed_Text_BattleTent
	closemessage
	goto Hoenn_Closed_PushBack
	end

Hoenn_Closed_TrainerHill::
	lockall
	msgbox Hoenn_Closed_Text_TrainerHill
	closemessage
	goto Hoenn_Closed_PushBack
	end

Hoenn_Closed_MagmaHideout::
	lockall
	msgbox Hoenn_Closed_Text_MagmaHideout
	closemessage
	goto Hoenn_Closed_PushBack
	end

Hoenn_Closed_AquaHideout::
	lockall
	msgbox Hoenn_Closed_Text_AquaHideout
	closemessage
	goto Hoenn_Closed_PushBack
	end

Hoenn_Closed_ContestHall::
	lockall
	msgbox Hoenn_Closed_Text_ContestHall
	closemessage
	goto Hoenn_Closed_PushBack
	end

Hoenn_Closed_CaveOfOrigin::
	lockall
	msgbox Hoenn_Closed_Text_CaveOfOrigin
	closemessage
	goto Hoenn_Closed_PushBack
	end

Hoenn_Closed_AlteringCave::
	lockall
	msgbox Hoenn_Closed_Text_AlteringCave
	closemessage
	goto Hoenn_Closed_PushBack
	end

Hoenn_Closed_IslandCave::
	lockall
	msgbox Hoenn_Closed_Text_IslandCave
	closemessage
	goto Hoenn_Closed_PushBack
	end

Hoenn_Closed_AbandonedShip::
	lockall
	msgbox Hoenn_Closed_Text_AbandonedShip
	closemessage
	goto Hoenn_Closed_PushBack
	end

Hoenn_Closed_DesertRuins::
	lockall
	msgbox Hoenn_Closed_Text_DesertRuins
	closemessage
	goto Hoenn_Closed_PushBack
	end

Hoenn_Closed_MirageTower::
	lockall
	msgbox Hoenn_Closed_Text_MirageTower
	closemessage
	goto Hoenn_Closed_PushBack
	end

Hoenn_Closed_TerraCave::
	lockall
	msgbox Hoenn_Closed_Text_TerraCave
	closemessage
	goto Hoenn_Closed_PushBack
	end

Hoenn_Closed_AncientTomb::
	lockall
	msgbox Hoenn_Closed_Text_AncientTomb
	closemessage
	goto Hoenn_Closed_PushBack
	end

Hoenn_Closed_ScorchedSlab::
	lockall
	msgbox Hoenn_Closed_Text_ScorchedSlab
	closemessage
	goto Hoenn_Closed_PushBack
	end

Hoenn_Closed_SkyPillar::
	lockall
	msgbox Hoenn_Closed_Text_SkyPillar
	closemessage
	goto Hoenn_Closed_PushBack
	end

@ Sign versions for door and cliff tiles the player cannot step on (A to read)
Hoenn_Closed_BattleTent_Sign::
	msgbox Hoenn_Closed_Text_BattleTent, MSGBOX_SIGN
	end

Hoenn_Closed_AlteringCave_Sign::
	msgbox Hoenn_Closed_Text_AlteringCave, MSGBOX_SIGN
	end

Hoenn_Closed_TerraCave_Sign::
	msgbox Hoenn_Closed_Text_TerraCave, MSGBOX_SIGN
	end

Hoenn_Closed_Text_UnionRoom::
	.string "The LINK ROOM door is locked.\n"
	.string "Closed while the wireless gear is\l"
	.string "rewired. Try a KANTO CENTER.$"

Hoenn_Closed_Text_TradeRoom::
	.string "The TRADE ROOM door is locked.\n"
	.string "Closed for rewiring. Please use a\l"
	.string "KANTO CENTER in the meantime.$"

Hoenn_Closed_Text_BattleTent::
	.string "The BATTLE TENT is shut.\n"
	.string "CLOSED FOR RENOVATION. Reopening\l"
	.string "soon! Scaffolding fills the door.$"

Hoenn_Closed_Text_TrainerHill::
	.string "A sign hangs on the gate.\n"
	.string "TRAINER HILL: CLOSED FOR\l"
	.string "RENOVATION. Please stay out.$"

Hoenn_Closed_Text_MagmaHideout::
	.string "A steel door has been welded shut\n"
	.string "in the rock. It has been sealed\l"
	.string "since the team disbanded.$"

Hoenn_Closed_Text_AquaHideout::
	.string "The hideout hatch is chained and\n"
	.string "sealed. It has been shut since the\l"
	.string "team disbanded.$"

Hoenn_Closed_Text_ContestHall::
	.string "The CONTEST HALL stage is dark.\n"
	.string "Contests are on hiatus until\l"
	.string "further notice.$"

Hoenn_Closed_Text_CaveOfOrigin::
	.string "The inner cave is closed.\n"
	.string "The tide of the sea is too strong\l"
	.string "to go any further right now.$"

Hoenn_Closed_Text_AlteringCave::
	.string "A rockfall has buried the cave\n"
	.string "mouth. Nothing but rubble.$"

Hoenn_Closed_Text_IslandCave::
	.string "The chamber door is sealed with a\n"
	.string "slab of stone. It will not budge.$"

Hoenn_Closed_Text_AbandonedShip::
	.string "The wreck's hatch is welded shut.\n"
	.string "A sign reads: UNSAFE. The hull is\l"
	.string "collapsing. Keep out.$"

Hoenn_Closed_Text_DesertRuins::
	.string "The ruin's door is sealed by a\n"
	.string "stone slab. Sand piles against it\l"
	.string "and it will not move.$"

Hoenn_Closed_Text_MirageTower::
	.string "Sand pours down the face of the\n"
	.string "rock here. There is nothing to\l"
	.string "climb.$"

Hoenn_Closed_Text_TerraCave::
	.string "This cave mouth is choked with\n"
	.string "rubble. There is no way in.$"

Hoenn_Closed_Text_AncientTomb::
	.string "The tomb door is sealed with heavy\n"
	.string "stone. It will not budge.$"

Hoenn_Closed_Text_ScorchedSlab::
	.string "The cave mouth is blocked by\n"
	.string "heat-cracked boulders. No way in.$"

Hoenn_Closed_Text_SkyPillar::
	.string "A rope bars the door to the SKY\n"
	.string "PILLAR. The DRACONID ELDERS allow\l"
	.string "no one in.$"

Hoenn_Closed_Text_UnionRoomNpc::
	.string "Sorry! The LINK ROOM is closed\n"
	.string "while we rewire the wireless gear.\p"
	.string "Please use a POKéMON CENTER in\n"
	.string "KANTO in the meantime.$"

Hoenn_Closed_Text_TradeRoomNpc::
	.string "Sorry! The TRADE ROOM is closed\n"
	.string "for rewiring.\p"
	.string "Please use a POKéMON CENTER in\n"
	.string "KANTO in the meantime.$"
