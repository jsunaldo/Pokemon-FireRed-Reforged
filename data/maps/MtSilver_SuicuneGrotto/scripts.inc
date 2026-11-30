MtSilver_SuicuneGrotto_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, BeastStory_Suicune_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, BeastStory_Suicune_OnResume
	.byte 0

@ Hidden until the Burned Tower release (FLAG_BEASTS_RELEASED); static Lv 40 battle in data/scripts/johto_beast_story.inc.
MtSilver_SuicuneGrotto_EventScript_Suicune::
	goto BeastStory_Suicune
	end
