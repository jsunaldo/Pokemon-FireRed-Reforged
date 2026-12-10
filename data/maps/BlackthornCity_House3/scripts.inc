BlackthornCity_House3_MapScripts::
	.byte 0


@ "MOVE BROS' HOUSE": the MOVE DELETER and the MOVE TUTOR (HEART SCALE), both reusing the existing scripts of the Fuchsia / Fallarbor houses.
BlackthornCity_House3_EventScript_MoveDeleter::
	goto FuchsiaCity_House3_EventScript_MoveDeleter
	end

BlackthornCity_House3_EventScript_MoveTutor::
	goto FallarborTown_MoveRelearnersHouse_EventScript_MoveRelearner
	end
