#ifndef GUARD_CONSTANTS_FLAGS_H
#define GUARD_CONSTANTS_FLAGS_H

#include "constants/trainers.h"

// Temporary Flags
// These temporary flags are are cleared every time a map is loaded. They are used
// for things like shortening an NPCs introduction text if the player already spoke
// to them once.
#define TEMP_FLAGS_START 0x0
#define FLAG_TEMP_1      (TEMP_FLAGS_START + 0x01)
#define FLAG_TEMP_2      (TEMP_FLAGS_START + 0x02)
#define FLAG_TEMP_3      (TEMP_FLAGS_START + 0x03)
#define FLAG_TEMP_4      (TEMP_FLAGS_START + 0x04)
#define FLAG_TEMP_5      (TEMP_FLAGS_START + 0x05)
#define FLAG_TEMP_6      (TEMP_FLAGS_START + 0x06)
#define FLAG_TEMP_7      (TEMP_FLAGS_START + 0x07)
#define FLAG_TEMP_8      (TEMP_FLAGS_START + 0x08)
#define FLAG_TEMP_9      (TEMP_FLAGS_START + 0x09)
#define FLAG_TEMP_A      (TEMP_FLAGS_START + 0x0A)
#define FLAG_TEMP_B      (TEMP_FLAGS_START + 0x0B)
#define FLAG_TEMP_C      (TEMP_FLAGS_START + 0x0C)
#define FLAG_TEMP_D      (TEMP_FLAGS_START + 0x0D)
#define FLAG_TEMP_E      (TEMP_FLAGS_START + 0x0E)
#define FLAG_TEMP_F      (TEMP_FLAGS_START + 0x0F)
#define FLAG_TEMP_10     (TEMP_FLAGS_START + 0x10)

// Used for obstacles (e.g. cut trees and rock smash rocks)
#define FLAG_TEMP_11     (TEMP_FLAGS_START + 0x11)
#define FLAG_TEMP_12     (TEMP_FLAGS_START + 0x12)
#define FLAG_TEMP_13     (TEMP_FLAGS_START + 0x13)
#define FLAG_TEMP_14     (TEMP_FLAGS_START + 0x14)
#define FLAG_TEMP_15     (TEMP_FLAGS_START + 0x15)
#define FLAG_TEMP_16     (TEMP_FLAGS_START + 0x16)
#define FLAG_TEMP_17     (TEMP_FLAGS_START + 0x17)
#define FLAG_TEMP_18     (TEMP_FLAGS_START + 0x18)
#define FLAG_TEMP_19     (TEMP_FLAGS_START + 0x19)
#define FLAG_TEMP_1A     (TEMP_FLAGS_START + 0x1A)
#define FLAG_TEMP_1B     (TEMP_FLAGS_START + 0x1B)
#define FLAG_TEMP_1C     (TEMP_FLAGS_START + 0x1C)
#define FLAG_TEMP_1D     (TEMP_FLAGS_START + 0x1D)
#define FLAG_TEMP_1E     (TEMP_FLAGS_START + 0x1E)
#define FLAG_TEMP_1F     (TEMP_FLAGS_START + 0x1F)
#define TEMP_FLAGS_END   FLAG_TEMP_1F

#define FLAG_0x020               0x020
#define FLAG_0x021               0x021
#define FLAG_0x022               0x022
#define FLAG_0x023               0x023
#define FLAG_0x024               0x024
#define FLAG_0x025               0x025
#define FLAG_0x026               0x026
#define FLAG_0x027               0x027

// Hide/show flags
#define FLAG_HIDE_BULBASAUR_BALL                           0x028
#define FLAG_HIDE_SQUIRTLE_BALL                            0x029
#define FLAG_HIDE_CHARMANDER_BALL                          0x02A
#define FLAG_HIDE_OAK_IN_HIS_LAB                           0x02B
#define FLAG_HIDE_OAK_IN_PALLET_TOWN                       0x02C
#define FLAG_HIDE_RIVAL_IN_LAB                             0x02D
#define FLAG_HIDE_PEWTER_CITY_GYM_GUIDE                    0x02E
#define FLAG_HIDE_DOME_FOSSIL                              0x02F
#define FLAG_HIDE_HELIX_FOSSIL                             0x030
#define FLAG_HIDE_NUGGET_BRIDGE_ROCKET                     0x031
#define FLAG_HIDE_BILL_CLEFAIRY                            0x032
#define FLAG_HIDE_BILL_HUMAN_SEA_COTTAGE                   0x033
#define FLAG_HIDE_TOWER_FUJI                               0x034
#define FLAG_HIDE_POKEHOUSE_FUJI                           0x035
#define FLAG_HIDE_LIFT_KEY                                 0x036
#define FLAG_HIDE_SILPH_SCOPE                              0x037
#define FLAG_HIDE_HIDEOUT_GIOVANNI                         0x038
#define FLAG_HIDE_TOWN_MAP                                 0x039
#define FLAG_HIDE_POKEDEX                                  0x03A
#define FLAG_HIDE_CERULEAN_ROCKET                          0x03B
#define FLAG_HIDE_CERULEAN_RIVAL                           0x03C
#define FLAG_HIDE_SS_ANNE_RIVAL                            0x03D
#define FLAG_HIDE_SAFFRON_ROCKETS                          0x03E
#define FLAG_HIDE_SAFFRON_CIVILIANS                        0x03F
#define FLAG_HIDE_SEAFOAM_1F_BOULDER_1                     0x040
#define FLAG_HIDE_SEAFOAM_1F_BOULDER_2                     0x041
#define FLAG_HIDE_SEAFOAM_B1F_BOULDER_1                    0x042
#define FLAG_HIDE_SEAFOAM_B1F_BOULDER_2                    0x043
#define FLAG_HIDE_SEAFOAM_B2F_BOULDER_1                    0x044
#define FLAG_HIDE_SEAFOAM_B2F_BOULDER_2                    0x045
#define FLAG_HIDE_SEAFOAM_B3F_BOULDER_1                    0x046
#define FLAG_HIDE_SEAFOAM_B3F_BOULDER_2                    0x047
#define FLAG_HIDE_SEAFOAM_B3F_BOULDER_3                    0x048
#define FLAG_HIDE_SEAFOAM_B3F_BOULDER_4                    0x049
#define FLAG_HIDE_SEAFOAM_B3F_BOULDER_5                    0x04A
#define FLAG_HIDE_SEAFOAM_B3F_BOULDER_6                    0x04B
#define FLAG_HIDE_SEAFOAM_B4F_BOULDER_1                    0x04C
#define FLAG_HIDE_SEAFOAM_B4F_BOULDER_2                    0x04D
#define FLAG_HIDE_SILPH_RIVAL                              0x04E
#define FLAG_HIDE_ROUTE_22_RIVAL                           0x04F
#define FLAG_HIDE_PEWTER_MUSEUM_GUIDE                      0x050
#define FLAG_HIDE_TOWER_RIVAL                              0x051
#define FLAG_HIDE_MOLTRES                                  0x052
#define FLAG_HIDE_SILPH_ROCKETS                            0x053
#define FLAG_HIDE_ROUTE_12_SNORLAX                         0x054
#define FLAG_HIDE_VIRIDIAN_GIOVANNI                        0x055
#define FLAG_HIDE_OLD_AMBER                                0x056
#define FLAG_HIDE_EEVEE_BALL                               0x057
#define FLAG_HIDE_VICTORY_ROAD_2F_BOULDER                  0x058
#define FLAG_HIDE_VICTORY_ROAD_3F_BOULDER                  0x059
#define FLAG_HIDE_OAK_IN_CHAMP_ROOM                        0x05A
#define FLAG_HIDE_GAME_CORNER_ROCKET                       0x05B
#define FLAG_HIDE_CERULEAN_CAVE_GUARD                      0x05C
#define FLAG_HIDE_ZAPDOS                                   0x05D
#define FLAG_HIDE_TOWER_ROCKET_1                           0x05E
#define FLAG_HIDE_CELADON_ROCKETS                          0x05F
#define FLAG_HIDE_DOJO_HITMONLEE_BALL                      0x060
#define FLAG_HIDE_DOJO_HITMONCHAN_BALL                     0x061
#define FLAG_HIDE_CINNABAR_BILL                            0x062
#define FLAG_HIDE_UNION_ROOM_PLAYER_1                      0x063
#define FLAG_HIDE_UNION_ROOM_PLAYER_2                      0x064
#define FLAG_HIDE_UNION_ROOM_PLAYER_3                      0x065
#define FLAG_HIDE_UNION_ROOM_PLAYER_4                      0x066
#define FLAG_HIDE_UNION_ROOM_PLAYER_5                      0x067
#define FLAG_HIDE_UNION_ROOM_PLAYER_6                      0x068
#define FLAG_HIDE_UNION_ROOM_PLAYER_7                      0x069
#define FLAG_HIDE_UNION_ROOM_PLAYER_8                      0x06A
#define FLAG_HIDE_CINNABAR_SEAGALLOP                       0x06B
#define FLAG_HIDE_SAFFRON_FAN_CLUB_BLACK_BELT               0x06C
#define FLAG_HIDE_SAFFRON_FAN_CLUB_ROCKER                  0x06D
#define FLAG_HIDE_SAFFRON_FAN_CLUB_WOMAN                   0x06E
#define FLAG_HIDE_SAFFRON_FAN_CLUB_BEAUTY                  0x06F
#define FLAG_HIDE_MG_DELIVERYMEN                           0x070
#define FLAG_HIDE_ONE_ISLAND_BILL                          0x071
#define FLAG_HIDE_ONE_ISLAND_POKECENTER_BILL               0x072
#define FLAG_HIDE_ONE_ISLAND_POKECENTER_CELIO              0x073
#define FLAG_HIDE_TWO_ISLAND_GAME_CORNER_BIKER             0x074
#define FLAG_HIDE_TWO_ISLAND_GAME_CORNER_LOSTELLE          0x075
#define FLAG_HIDE_LOSTELLE_IN_HER_HOME                     0x076
#define FLAG_0x077                                         0x077
#define FLAG_0x078                                         0x078
#define FLAG_HIDE_THREE_ISLAND_BIKERS                      0x079
#define FLAG_HIDE_LOSTELLE_IN_BERRY_FOREST                 0x07A
#define FLAG_HIDE_TWO_ISLAND_WOMAN                         0x07B
#define FLAG_HIDE_TWO_ISLAND_BEAUTY                        0x07C
#define FLAG_HIDE_TWO_ISLAND_POKE_MANIAC                   0x07D
#define FLAG_HIDE_THREE_ISLAND_ANTIBIKERS                  0x07E
#define FLAG_0x07F                                         0x07F
#define FLAG_HIDE_ROUTE_16_SNORLAX                         0x080
#define FLAG_HIDE_MEWTWO                                   0x081
#define FLAG_HIDE_ARTICUNO                                 0x082
#define FLAG_HIDE_TOWER_ROCKET_2                           0x083
#define FLAG_HIDE_TOWER_ROCKET_3                           0x084
#define FLAG_HIDE_POWER_PLANT_ELECTRODE_1                  0x085
#define FLAG_HIDE_POWER_PLANT_ELECTRODE_2                  0x086
#define FLAG_HIDE_SS_ANNE                                  0x087
#define FLAG_HIDE_FIVE_ISLAND_ROCKETS                      0x088
#define FLAG_HIDE_MT_EMBER_EXTERIOR_ROCKETS                0x089
#define FLAG_HIDE_RUBY                                     0x08A
#define FLAG_HIDE_ICEFALL_CAVE_LORELEI                     0x08B
#define FLAG_HIDE_LORELEI_IN_HER_HOUSE                     0x08C
#define FLAG_HIDE_ICEFALL_CAVE_ROCKETS                     0x08D
#define FLAG_HIDE_RUIN_VALLEY_SCIENTIST                    0x08E
#define FLAG_HIDE_SAPPHIRE                                 0x08F
#define FLAG_HIDE_DOTTED_HOLE_SCIENTIST                    0x090
#define FLAG_HIDE_THREE_ISLAND_LONE_BIKER                  0x091
#define FLAG_HIDE_PEWTER_CITY_RUNNING_SHOES_GUY            0x092
#define FLAG_HIDE_LOST_CAVE_SELPHY                         0x093
#define FLAG_HIDE_RESORT_GORGEOUS_SELPHY                   0x094
#define FLAG_HIDE_RESORT_GORGEOUS_INSIDE_SELPHY            0x095
#define FLAG_HIDE_SELPHYS_BUTLER                           0x096
#define FLAG_HIDE_FOUR_ISLAND_RIVAL                        0x097
#define FLAG_HIDE_SIX_ISLAND_POKECENTER_RIVAL              0x098
#define FLAG_HIDE_DEOXYS                                   0x099
#define FLAG_HIDE_BIRTH_ISLAND_METEORITE                   0x09A
#define FLAG_HIDE_LUGIA                                    0x09B
#define FLAG_HIDE_HO_OH                                    0x09C
#define FLAG_HIDE_POSTGAME_GOSSIPERS                       0x09D
#define FLAG_HIDE_FAME_CHECKER_ERIKA_JOURNALS              0x09E
#define FLAG_HIDE_FAME_CHECKER_KOGA_JOURNAL                0x09F
#define FLAG_HIDE_FAME_CHECKER_LT_SURGE_JOURNAL            0x0A0
#define FLAG_HIDE_VERMILION_CITY_OAKS_AIDE                 0x0A1
#define FLAG_HIDE_CINNABAR_POKECENTER_BILL                 0x0A2
#define FLAG_HIDE_CREDITS_RIVAL                            0x0A3
#define FLAG_HIDE_CREDITS_OAK                              0x0A4
#define FLAG_HIDE_LORELEI_HOUSE_MEOWTH_DOLL                0x0A5
#define FLAG_HIDE_LORELEI_HOUSE_CHANSEY_DOLL               0x0A6
#define FLAG_HIDE_LORELEIS_HOUSE_NIDORAN_F_DOLL            0x0A7
#define FLAG_HIDE_LORELEI_HOUSE_JIGGLYPUFF_DOLL            0x0A8
#define FLAG_HIDE_LORELEIS_HOUSE_NIDORAN_M_DOLL            0x0A9
#define FLAG_HIDE_LORELEIS_HOUSE_FEAROW_DOLL               0x0AA
#define FLAG_HIDE_LORELEIS_HOUSE_PIDGEOT_DOLL              0x0AB
#define FLAG_HIDE_LORELEIS_HOUSE_LAPRAS_DOLL               0x0AC
#define FLAG_HIDE_MISC_KANTO_ROCKETS                       0x0AD
#define FLAG_HIDE_SAFFRON_CITY_POKECENTER_SABRINA_JOURNALS 0x0AE

// Unused?
#define FLAG_0x0AF               0x0AF
#define FLAG_0x0B0               0x0B0
#define FLAG_GOT_RESTAURANT_LEFTOVERS FLAG_0x0B0  // Reforged: Celadon chef's gift
#define FLAG_0x0B1               0x0B1
#define FLAG_0x0B2               0x0B2
#define FLAG_0x0B3               0x0B3
#define FLAG_0x0B4               0x0B4
#define FLAG_0x0B5               0x0B5
#define FLAG_0x0B6               0x0B6
#define FLAG_0x0B7               0x0B7
#define FLAG_0x0B8               0x0B8
#define FLAG_0x0B9               0x0B9
#define FLAG_0x0BA               0x0BA
#define FLAG_0x0BB               0x0BB
#define FLAG_0x0BC               0x0BC
#define FLAG_0x0BD               0x0BD
#define FLAG_0x0BE               0x0BE
#define FLAG_0x0BF               0x0BF
#define FLAG_0x0C0               0x0C0
#define FLAG_0x0C1               0x0C1
#define FLAG_0x0C2               0x0C2
#define FLAG_0x0C3               0x0C3
#define FLAG_0x0C4               0x0C4
#define FLAG_0x0C5               0x0C5
#define FLAG_0x0C6               0x0C6
#define FLAG_0x0C7               0x0C7
#define FLAG_0x0C8               0x0C8
#define FLAG_0x0C9               0x0C9
#define FLAG_0x0CA               0x0CA
#define FLAG_0x0CB               0x0CB
#define FLAG_0x0CC               0x0CC
#define FLAG_0x0CD               0x0CD
#define FLAG_0x0CE               0x0CE
#define FLAG_0x0CF               0x0CF
#define FLAG_0x0D0               0x0D0
#define FLAG_0x0D1               0x0D1
#define FLAG_0x0D2               0x0D2
#define FLAG_0x0D3               0x0D3
#define FLAG_0x0D4               0x0D4
#define FLAG_0x0D5               0x0D5
#define FLAG_0x0D6               0x0D6
#define FLAG_0x0D7               0x0D7
#define FLAG_0x0D8               0x0D8
#define FLAG_0x0D9               0x0D9
#define FLAG_0x0DA               0x0DA
#define FLAG_0x0DB               0x0DB
#define FLAG_0x0DC               0x0DC
#define FLAG_0x0DD               0x0DD
#define FLAG_0x0DE               0x0DE
#define FLAG_0x0DF               0x0DF
#define FLAG_0x0E0               0x0E0
#define FLAG_0x0E1               0x0E1
#define FLAG_0x0E2               0x0E2
#define FLAG_0x0E3               0x0E3
#define FLAG_0x0E4               0x0E4
#define FLAG_0x0E5               0x0E5
#define FLAG_0x0E6               0x0E6
#define FLAG_0x0E7               0x0E7
#define FLAG_0x0E8               0x0E8
#define FLAG_0x0E9               0x0E9
#define FLAG_0x0EA               0x0EA
#define FLAG_0x0EB               0x0EB
#define FLAG_0x0EC               0x0EC
#define FLAG_0x0ED               0x0ED
#define FLAG_0x0EE               0x0EE
#define FLAG_0x0EF               0x0EF
#define FLAG_0x0F0               0x0F0
#define FLAG_0x0F1               0x0F1
#define FLAG_0x0F2               0x0F2
#define FLAG_0x0F3               0x0F3
#define FLAG_0x0F4               0x0F4
#define FLAG_0x0F5               0x0F5
#define FLAG_0x0F6               0x0F6
#define FLAG_0x0F7               0x0F7
#define FLAG_0x0F8               0x0F8
#define FLAG_0x0F9               0x0F9
#define FLAG_0x0FA               0x0FA
#define FLAG_0x0FB               0x0FB
#define FLAG_0x0FC               0x0FC
#define FLAG_0x0FD               0x0FD
#define FLAG_0x0FE               0x0FE
#define FLAG_0x0FF               0x0FF
#define FLAG_0x100               0x100
#define FLAG_0x101               0x101
#define FLAG_0x102               0x102
#define FLAG_0x103               0x103
#define FLAG_0x104               0x104
#define FLAG_0x105               0x105
#define FLAG_0x106               0x106
#define FLAG_0x107               0x107
#define FLAG_0x108               0x108
#define FLAG_0x109               0x109
#define FLAG_0x10A               0x10A
#define FLAG_0x10B               0x10B
#define FLAG_0x10C               0x10C
#define FLAG_0x10D               0x10D
#define FLAG_0x10E               0x10E
#define FLAG_0x10F               0x10F
#define FLAG_0x110               0x110
#define FLAG_0x111               0x111
#define FLAG_0x112               0x112
#define FLAG_0x113               0x113
#define FLAG_0x114               0x114
#define FLAG_0x115               0x115
#define FLAG_0x116               0x116
#define FLAG_0x117               0x117
#define FLAG_0x118               0x118
#define FLAG_0x119               0x119
#define FLAG_0x11A               0x11A
#define FLAG_0x11B               0x11B
#define FLAG_0x11C               0x11C
#define FLAG_0x11D               0x11D
#define FLAG_0x11E               0x11E
#define FLAG_0x11F               0x11F
#define FLAG_0x120               0x120
#define FLAG_0x121               0x121
#define FLAG_0x122               0x122
#define FLAG_0x123               0x123
#define FLAG_0x124               0x124
#define FLAG_0x125               0x125
#define FLAG_0x126               0x126
#define FLAG_0x127               0x127
#define FLAG_0x128               0x128
#define FLAG_0x129               0x129
#define FLAG_0x12A               0x12A
#define FLAG_0x12B               0x12B
#define FLAG_0x12C               0x12C
#define FLAG_0x12D               0x12D
#define FLAG_0x12E               0x12E
#define FLAG_0x12F               0x12F
#define FLAG_0x130               0x130
#define FLAG_0x131               0x131
#define FLAG_0x132               0x132
#define FLAG_0x133               0x133
#define FLAG_0x134               0x134
#define FLAG_0x135               0x135
#define FLAG_0x136               0x136
#define FLAG_0x137               0x137
#define FLAG_0x138               0x138
#define FLAG_0x139               0x139
#define FLAG_0x13A               0x13A
#define FLAG_0x13B               0x13B
#define FLAG_0x13C               0x13C
#define FLAG_0x13D               0x13D
#define FLAG_0x13E               0x13E
#define FLAG_0x13F               0x13F
#define FLAG_0x140               0x140
#define FLAG_0x141               0x141
#define FLAG_0x142               0x142
#define FLAG_0x143               0x143
#define FLAG_0x144               0x144
#define FLAG_0x145               0x145
#define FLAG_0x146               0x146
#define FLAG_0x147               0x147
#define FLAG_0x148               0x148
#define FLAG_0x149               0x149
#define FLAG_0x14A               0x14A
#define FLAG_0x14B               0x14B
#define FLAG_0x14C               0x14C
#define FLAG_0x14D               0x14D
#define FLAG_0x14E               0x14E
#define FLAG_0x14F               0x14F
#define FLAG_0x150               0x150
#define FLAG_0x151               0x151
#define FLAG_0x152               0x152
#define FLAG_0x153               0x153

// Item ball hide/show
#define FLAG_HIDE_ROUTE2_ETHER                                  0x154
#define FLAG_HIDE_ROUTE2_PARALYZE_HEAL                          0x155
#define FLAG_HIDE_VIRIDIAN_FOREST_POKE_BALL                     0x156
#define FLAG_HIDE_VIRIDIAN_FOREST_ANTIDOTE                      0x157
#define FLAG_HIDE_VIRIDIAN_FOREST_POTION                        0x158
#define FLAG_HIDE_MT_MOON_1F_PARALYZE_HEAL                      0x159
#define FLAG_HIDE_MT_MOON_1F_TM09                               0x15A
#define FLAG_HIDE_MT_MOON_1F_POTION                             0x15B
#define FLAG_HIDE_MT_MOON_1F_RARE_CANDY                         0x15C
#define FLAG_HIDE_MT_MOON_1F_ESCAPE_ROPE                        0x15D
#define FLAG_HIDE_MT_MOON_1F_MOON_STONE                         0x15E
#define FLAG_HIDE_MT_MOON_B2F_STAR_PIECE                        0x15F
#define FLAG_HIDE_MT_MOON_B2F_TM46                              0x160
#define FLAG_HIDE_ROUTE4_TM05                                   0x161
#define FLAG_HIDE_ROUTE24_TM45                                  0x162
#define FLAG_HIDE_ROUTE25_TM43                                  0x163
#define FLAG_HIDE_SSANNE_1F_ROOM2_TM31                          0x164
#define FLAG_HIDE_SSANNE_2F_ROOM2_STARDUST                      0x165
#define FLAG_HIDE_SSANNE_2F_ROOM4_X_ATTACK                      0x166
#define FLAG_HIDE_SSANNE_B1F_ROOM2_TM44                         0x167
#define FLAG_HIDE_SSANNE_B1F_ROOM3_ETHER                        0x168
#define FLAG_HIDE_SSANNE_B1F_ROOM5_SUPER_POTION                 0x169
#define FLAG_HIDE_SSANNE_KITCHEN_GREAT_BALL                     0x16A
#define FLAG_HIDE_ROUTE9_TM40                                   0x16B
#define FLAG_HIDE_ROCKET_HIDEOUT_B1F_ESCAPE_ROPE                0x16C
#define FLAG_HIDE_ROCKET_HIDEOUT_B1F_HYPER_POTION               0x16D
#define FLAG_HIDE_ROCKET_HIDEOUT_B2F_X_SPEED                    0x16E
#define FLAG_HIDE_ROCKET_HIDEOUT_B2F_MOON_STONE                 0x16F
#define FLAG_HIDE_ROCKET_HIDEOUT_B2F_TM12                       0x170
#define FLAG_HIDE_ROCKET_HIDEOUT_B2F_SUPER_POTION               0x171
#define FLAG_HIDE_ROCKET_HIDEOUT_B3F_RARE_CANDY                 0x172
#define FLAG_HIDE_ROCKET_HIDEOUT_B3F_TM21                       0x173
#define FLAG_HIDE_ROCKET_HIDEOUT_B4F_TM49                       0x174
#define FLAG_HIDE_ROCKET_HIDEOUT_B4F_MAX_ETHER                  0x175
#define FLAG_HIDE_ROCKET_HIDEOUT_B4F_CALCIUM                    0x176
#define FLAG_HIDE_POKEMON_TOWER_3F_ESCAPE_ROPE                  0x177
#define FLAG_HIDE_POKEMON_TOWER_4F_ELIXIR                       0x178
#define FLAG_HIDE_POKEMON_TOWER_4F_AWAKENING                    0x179
#define FLAG_HIDE_POKEMON_TOWER_4F_GREAT_BALL                   0x17A
#define FLAG_HIDE_POKEMON_TOWER_5F_NUGGET                       0x17B
#define FLAG_HIDE_POKEMON_TOWER_6F_RARE_CANDY                   0x17C
#define FLAG_HIDE_POKEMON_TOWER_6F_X_ACCURACY                   0x17D
#define FLAG_HIDE_ROUTE12_TM48                                  0x17E
#define FLAG_HIDE_ROUTE12_IRON                                  0x17F
#define FLAG_HIDE_ROUTE15_TM18                                  0x180
#define FLAG_HIDE_SAFARI_ZONE_CENTER_NUGGET                     0x181
#define FLAG_HIDE_SAFARI_ZONE_EAST_MAX_POTION                   0x182
#define FLAG_HIDE_SAFARI_ZONE_EAST_FULL_RESTORE                 0x183
#define FLAG_HIDE_SAFARI_ZONE_EAST_TM11                         0x184
#define FLAG_HIDE_SAFARI_ZONE_EAST_LEAF_STONE                   0x185
#define FLAG_HIDE_SAFARI_ZONE_NORTH_PROTEIN                     0x186
#define FLAG_HIDE_SAFARI_ZONE_NORTH_TM47                        0x187
#define FLAG_HIDE_SAFARI_ZONE_WEST_TM32                         0x188
#define FLAG_HIDE_SAFARI_ZONE_WEST_GOLD_TEETH                   0x189
#define FLAG_HIDE_SAFARI_ZONE_WEST_MAX_POTION                   0x18A
#define FLAG_HIDE_SAFARI_ZONE_WEST_MAX_REVIVE                   0x18B
#define FLAG_HIDE_SILPH_CO_3F_HYPER_POTION                      0x18C
#define FLAG_HIDE_SILPH_CO_4F_MAX_REVIVE                        0x18D
#define FLAG_HIDE_SILPH_CO_4F_ESCAPE_ROPE                       0x18E
#define FLAG_HIDE_SILPH_CO_4F_FULL_HEAL                         0x18F
#define FLAG_HIDE_SILPH_CO_5F_PROTEIN                           0x190
#define FLAG_HIDE_SILPH_CO_5F_TM01                              0x191
#define FLAG_HIDE_SILPH_CO_5F_CARD_KEY                          0x192
#define FLAG_HIDE_SILPH_CO_6F_HP_UP                             0x193
#define FLAG_HIDE_SILPH_CO_6F_X_SPECIAL                         0x194
#define FLAG_HIDE_SILPH_CO_7F_CALCIUM                           0x195
#define FLAG_HIDE_SILPH_CO_7F_TM08                              0x196
#define FLAG_HIDE_SILPH_CO_10F_CARBOS                           0x197
#define FLAG_HIDE_SILPH_CO_10F_ULTRA_BALL                       0x198
#define FLAG_HIDE_SILPH_CO_10F_RARE_CANDY                       0x199
#define FLAG_HIDE_POWER_PLANT_MAX_POTION                        0x19A
#define FLAG_HIDE_POWER_PLANT_TM17                              0x19B
#define FLAG_HIDE_POWER_PLANT_TM25                              0x19C
#define FLAG_HIDE_POWER_PLANT_THUNDER_STONE                     0x19D
#define FLAG_HIDE_POWER_PLANT_ELIXIR                            0x19E
#define FLAG_HIDE_POKEMON_MANSION_1F_CARBOS                     0x19F
#define FLAG_HIDE_POKEMON_MANSION_1F_ESCAPE_ROPE                0x1A0
#define FLAG_HIDE_POKEMON_MANSION_2F_CALCIUM                    0x1A1
#define FLAG_HIDE_POKEMON_MANSION_3F_MAX_POTION                 0x1A2
#define FLAG_HIDE_POKEMON_MANSION_3F_IRON                       0x1A3
#define FLAG_HIDE_POKEMON_MANSION_B1F_TM14                      0x1A4
#define FLAG_HIDE_POKEMON_MANSION_B1F_FULL_RESTORE              0x1A5
#define FLAG_0x1A6                                              0x1A6
#define FLAG_HIDE_POKEMON_MANSION_B1F_TM22                      0x1A7
#define FLAG_HIDE_POKEMON_MANSION_B1F_SECRET_KEY                0x1A8
#define FLAG_HIDE_VICTORY_ROAD_1F_RARE_CANDY                    0x1A9
#define FLAG_HIDE_VICTORY_ROAD_1F_TM02                          0x1AA
#define FLAG_HIDE_VICTORY_ROAD_2F_GUARD_SPEC                    0x1AB
#define FLAG_HIDE_VICTORY_ROAD_2F_TM07                          0x1AC
#define FLAG_HIDE_VICTORY_ROAD_2F_FULL_HEAL                     0x1AD
#define FLAG_HIDE_VICTORY_ROAD_2F_TM37                          0x1AE
#define FLAG_HIDE_VICTORY_ROAD_3F_MAX_REVIVE                    0x1AF
#define FLAG_HIDE_VICTORY_ROAD_3F_TM50                          0x1B0
#define FLAG_HIDE_CERULEAN_CAVE_1F_MAX_ELIXIR                   0x1B1
#define FLAG_HIDE_CERULEAN_CAVE_1F_NUGGET                       0x1B2
#define FLAG_HIDE_CERULEAN_CAVE_1F_FULL_RESTORE                 0x1B3
#define FLAG_HIDE_CERULEAN_CAVE_2F_FULL_RESTORE                 0x1B4
#define FLAG_HIDE_CERULEAN_CAVE_2F_PP_UP                        0x1B5
#define FLAG_HIDE_CERULEAN_CAVE_2F_ULTRA_BALL                   0x1B6
#define FLAG_HIDE_CERULEAN_CAVE_B1F_MAX_REVIVE                  0x1B7
#define FLAG_HIDE_CERULEAN_CAVE_B1F_ULTRA_BALL                  0x1B8
#define FLAG_HIDE_FUCHSIA_CITY_WARDENS_HOUSE_RARE_CANDY         0x1B9
#define FLAG_HIDE_TWO_ISLAND_REVIVE                             0x1BA
#define FLAG_HIDE_THREE_ISLAND_ZINC                             0x1BB
#define FLAG_0x1BC                                              0x1BC
#define FLAG_0x1BD                                              0x1BD
#define FLAG_HIDE_VIRIDIAN_FOREST_POTION_2                      0x1BE
#define FLAG_HIDE_MT_MOON_B2F_REVIVE                            0x1BF
#define FLAG_HIDE_MT_MOON_B2F_ANTIDOTE                          0x1C0
#define FLAG_HIDE_ROUTE11_X_DEFEND                              0x1C1
#define FLAG_HIDE_ROUTE9_BURN_HEAL                              0x1C2
#define FLAG_HIDE_ROCK_TUNNEL_1F_REPEL                          0x1C3
#define FLAG_HIDE_ROCK_TUNNEL_1F_PEARL                          0x1C4
#define FLAG_HIDE_ROCK_TUNNEL_1F_ESCAPE_ROPE                    0x1C5
#define FLAG_HIDE_ROCK_TUNNEL_B1F_REVIVE                        0x1C6
#define FLAG_HIDE_ROCK_TUNNEL_B1F_MAX_ETHER                     0x1C7
#define FLAG_HIDE_SILPH_CO_8F_IRON                              0x1C8
#define FLAG_HIDE_SILPH_CO_11F_ZINC                             0x1C9
#define FLAG_HIDE_POKEMON_MANSION_1F_PROTEIN                    0x1CA
#define FLAG_HIDE_POKEMON_MANSION_2F_ZINC                       0x1CB
#define FLAG_HIDE_POKEMON_MANSION_2F_HP_UP                      0x1CC
#define FLAG_HIDE_VIRIDIAN_CITY_POTION                          0x1CD
#define FLAG_HIDE_ROUTE11_GREAT_BALL                            0x1CE
#define FLAG_HIDE_ROUTE11_AWAKENING                             0x1CF
#define FLAG_HIDE_POKEMON_TOWER_5F_CLEANSE_TAG                  0x1D0
#define FLAG_HIDE_CELADON_CITY_ETHER                            0x1D1
#define FLAG_HIDE_ROCKET_HIDEOUT_B3F_BLACK_GLASSES              0x1D2
#define FLAG_HIDE_SAFARI_ZONE_NORTH_QUICK_CLAW                  0x1D3
#define FLAG_HIDE_SEAFOAM_ISLANDS_1F_ICE_HEAL                   0x1D4
#define FLAG_HIDE_SEAFOAM_ISLANDS_B1F_WATER_STONE               0x1D5
#define FLAG_HIDE_SEAFOAM_ISLANDS_B1F_REVIVE                    0x1D6
#define FLAG_HIDE_SEAFOAM_ISLANDS_B2F_BIG_PEARL                 0x1D7
#define FLAG_HIDE_SEAFOAM_ISLANDS_B4F_ULTRA_BALL                0x1D8
#define FLAG_HIDE_FOUR_ISLAND_STAR_PIECE                        0x1D9
#define FLAG_HIDE_FOUR_ISLAND_STARDUST                          0x1DA
#define FLAG_HIDE_ONE_ISLAND_KINDLE_ROAD_ETHER                  0x1DB
#define FLAG_HIDE_ONE_ISLAND_KINDLE_ROAD_MAX_REPEL              0x1DC
#define FLAG_HIDE_ONE_ISLAND_KINDLE_ROAD_CARBOS                 0x1DD
#define FLAG_HIDE_FIVE_ISLAND_MEADOW_MAX_POTION                 0x1DE
#define FLAG_HIDE_FIVE_ISLAND_MEADOW_PP_UP                      0x1DF
#define FLAG_HIDE_FIVE_ISLAND_MEMORIAL_PILLAR_METAL_COAT        0x1E0
#define FLAG_HIDE_SIX_ISLAND_OUTCAST_ISLAND_PP_UP               0x1E1
#define FLAG_HIDE_SIX_ISLAND_WATER_PATH_ELIXIR                  0x1E2
#define FLAG_HIDE_SIX_ISLAND_WATER_PATH_DRAGON_SCALE            0x1E3
#define FLAG_HIDE_SIX_ISLAND_RUIN_VALLEY_FULL_RESTORE           0x1E4
#define FLAG_HIDE_SIX_ISLAND_RUIN_VALLEY_HP_UP                  0x1E5
#define FLAG_HIDE_SIX_ISLAND_RUIN_VALLEY_SUN_STONE              0x1E6
#define FLAG_HIDE_SEVEN_ISLAND_SEVAULT_CANYON_KINGS_ROCK        0x1E7
#define FLAG_HIDE_SEVEN_ISLAND_SEVAULT_CANYON_MAX_ELIXIR        0x1E8
#define FLAG_HIDE_SEVEN_ISLAND_SEVAULT_CANYON_NUGGET            0x1E9
#define FLAG_HIDE_THREE_ISLAND_BERRY_FOREST_MAX_ETHER           0x1EA
#define FLAG_HIDE_THREE_ISLAND_BERRY_FOREST_FULL_HEAL           0x1EB
#define FLAG_HIDE_THREE_ISLAND_BERRY_FOREST_MAX_ELIXIR          0x1EC
#define FLAG_HIDE_MT_EMBER_EXTERIOR_ULTRA_BALL                  0x1ED
#define FLAG_HIDE_MT_EMBER_EXTERIOR_FIRE_STONE                  0x1EE
#define FLAG_HIDE_MT_EMBER_EXTERIOR_DIRE_HIT                    0x1EF
#define FLAG_HIDE_FOUR_ISLAND_ICEFALL_CAVE_1F_ULTRA_BALL        0x1F0
#define FLAG_HIDE_FOUR_ISLAND_ICEFALL_CAVE_1F_HM07              0x1F1
#define FLAG_HIDE_FOUR_ISLAND_ICEFALL_CAVE_B1F_FULL_RESTORE     0x1F2
#define FLAG_HIDE_FOUR_ISLAND_ICEFALL_CAVE_B1F_NEVER_MELT_ICE   0x1F3
#define FLAG_HIDE_FIVE_ISLAND_ROCKET_WAREHOUSE_BIG_PEARL        0x1F4
#define FLAG_HIDE_FIVE_ISLAND_ROCKET_WAREHOUSE_TM36             0x1F5
#define FLAG_HIDE_FIVE_ISLAND_ROCKET_WAREHOUSE_PEARL            0x1F6
#define FLAG_HIDE_FIVE_ISLAND_ROCKET_WAREHOUSE_UP_GRADE         0x1F7
#define FLAG_HIDE_FIVE_ISLAND_LOST_CAVE_ROOM10_SILK_SCARF       0x1F8
#define FLAG_HIDE_FIVE_ISLAND_LOST_CAVE_ROOM11_LAX_INCENSE      0x1F9
#define FLAG_HIDE_FIVE_ISLAND_LOST_CAVE_ROOM12_SEA_INCENSE      0x1FA
#define FLAG_HIDE_FIVE_ISLAND_LOST_CAVE_ROOM13_MAX_REVIVE       0x1FB
#define FLAG_HIDE_FIVE_ISLAND_LOST_CAVE_ROOM14_RARE_CANDY       0x1FC
#define FLAG_HIDE_SEVEN_ISLAND_SEVAULT_CANYON_HOUSE_LUCKY_PUNCH 0x1FD
#define FLAG_HIDE_SILPH_CO_4F_TM41                              0x1FE

// Unused?
#define FLAG_0x1FF               0x1FF
#define FLAG_0x200               0x200
#define FLAG_0x201               0x201
#define FLAG_0x202               0x202
#define FLAG_0x203               0x203
#define FLAG_0x204               0x204
#define FLAG_0x205               0x205
#define FLAG_0x206               0x206
#define FLAG_0x207               0x207
#define FLAG_0x208               0x208
#define FLAG_0x209               0x209
#define FLAG_0x20A               0x20A
#define FLAG_0x20B               0x20B
#define FLAG_0x20C               0x20C
#define FLAG_0x20D               0x20D
#define FLAG_0x20E               0x20E
#define FLAG_0x20F               0x20F
#define FLAG_0x210               0x210
#define FLAG_0x211               0x211
#define FLAG_0x212               0x212
#define FLAG_0x213               0x213
#define FLAG_0x214               0x214
#define FLAG_0x215               0x215
#define FLAG_0x216               0x216
#define FLAG_0x217               0x217
#define FLAG_0x218               0x218
#define FLAG_0x219               0x219
#define FLAG_0x21A               0x21A
#define FLAG_0x21B               0x21B
#define FLAG_0x21C               0x21C
#define FLAG_0x21D               0x21D
#define FLAG_0x21E               0x21E
#define FLAG_0x21F               0x21F
#define FLAG_0x220               0x220
#define FLAG_0x221               0x221
#define FLAG_0x222               0x222
#define FLAG_0x223               0x223
#define FLAG_0x224               0x224
#define FLAG_0x225               0x225
#define FLAG_0x226               0x226
#define FLAG_0x227               0x227
#define FLAG_0x228               0x228
#define FLAG_0x229               0x229
#define FLAG_0x22A               0x22A
#define FLAG_0x22B               0x22B
#define FLAG_0x22C               0x22C
#define FLAG_0x22D               0x22D
#define FLAG_0x22E               0x22E
#define FLAG_0x22F               0x22F

// Story flags
#define STORY_FLAGS_START 0x230
#define FLAG_GOT_POTION_ON_ROUTE_1                       0x230
#define FLAG_GOT_TM34_FROM_SURGE                         0x231
#define FLAG_GOT_FOSSIL_FROM_MT_MOON                     0x232
#define FLAG_HELPED_BILL_IN_SEA_COTTAGE                  0x233
#define FLAG_GOT_SS_TICKET                               0x234
#define FLAG_GOT_SS_TICKET_DUP                           0x235
#define FLAG_GOT_TM42_AT_MEMORIAL_PILLAR                 0x236
#define FLAG_GOT_HM01                                    0x237
#define FLAG_GOT_HM02                                    0x238
#define FLAG_GOT_HM03                                    0x239
#define FLAG_GOT_HM04                                    0x23A
#define FLAG_GOT_HM05                                    0x23B
#define FLAG_RESCUED_MR_FUJI                             0x23C
#define FLAG_GOT_POKE_FLUTE                              0x23D
#define FLAG_0x23E                                       0x23E
#define FLAG_GOT_TM28_FROM_ROCKET                        0x23F
#define FLAG_GOT_OLD_ROD                                 0x240
#define FLAG_GOT_BIKE_VOUCHER                            0x241
#define FLAG_0x242                                       0x242
#define FLAG_GOT_COIN_CASE                               0x243
#define FLAG_GOT_GOOD_ROD                                0x244
#define FLAG_GOT_TM29_FROM_MR_PSYCHIC                    0x245
#define FLAG_GOT_LAPRAS_FROM_SILPH                       0x246
#define FLAG_GOT_POKEBALLS_FROM_OAK_AFTER_22_RIVAL       0x247
#define FLAG_DID_MIMIEN_TRADE                            0x248
#define FLAG_BOUGHT_MAGIKARP                             0x249
#define FLAG_DID_ZYNX_TRADE                              0x24A
#define FLAG_DID_MS_NIDO_TRADE                           0x24B
#define FLAG_0x24C                                       0x24C
#define FLAG_DID_CH_DING_TRADE                           0x24D
#define FLAG_GOT_TM38_FROM_BLAINE                        0x24E
#define FLAG_OAK_SKIP_22_RIVAL_CHECK                     0x24F
#define FLAG_GOT_MASTER_BALL_FROM_SILPH                  0x250
#define FLAG_DID_NINA_TRADE                              0x251
#define FLAG_GOT_ITEMFINDER                              0x252
#define FLAG_WOKE_UP_ROUTE_12_SNORLAX                    0x253
#define FLAG_GOT_TM39_FROM_BROCK                         0x254
#define FLAG_GOT_SUPER_ROD                               0x255
#define FLAG_GOT_EXP_SHARE_FROM_OAKS_AIDE                0x256
#define FLAG_DID_MARC_TRADE                              0x257
#define FLAG_BEAT_RIVAL_IN_OAKS_LAB                      0x258
#define FLAG_GOT_TM06_FROM_KOGA                          0x259
#define FLAG_0x25A                                       0x25A
#define FLAG_GOT_TM27                                    0x25B
#define FLAG_0x25C                                       0x25C
#define FLAG_0x25D                                       0x25D
#define FLAG_GOT_OLD_AMBER                               0x25E
#define FLAG_0x25F                                       0x25F
#define FLAG_0x260                                       0x260
#define FLAG_0x261                                       0x261
#define FLAG_0x262                                       0x262
#define FLAG_GOT_EEVEE                                   0x263
#define FLAG_FOUND_BOTH_VERMILION_GYM_SWITCHES           0x264
#define FLAG_CINNABAR_GYM_QUIZ_1                         0x265
#define FLAG_PENDING_DAYCARE_EGG                         0x266
#define FLAG_CINNABAR_GYM_QUIZ_2                         0x267
#define FLAG_CINNABAR_GYM_QUIZ_3                         0x268
#define FLAG_CINNABAR_GYM_QUIZ_4                         0x269
#define FLAG_CINNABAR_GYM_QUIZ_5                         0x26A
#define FLAG_CINNABAR_GYM_QUIZ_6                         0x26B
#define FLAG_POKEMON_MANSION_SWITCH_STATE                0x26C
#define FLAG_OPENED_ROCKET_HIDEOUT                       0x26D
#define FLAG_GOT_10_COINS_FROM_GAMBLER                   0x26E
#define FLAG_GOT_20_COINS_FROM_GAMBLER                   0x26F
#define FLAG_GOT_20_COINS_FROM_GAMBLER_2                 0x270
#define FLAG_GOT_BICYCLE                                 0x271
#define FLAG_GOT_DOME_FOSSIL                             0x272
#define FLAG_GOT_HELIX_FOSSIL                            0x273
#define FLAG_DID_ESPHERE_TRADE                           0x274
#define FLAG_DID_TANGENY_TRADE                           0x275
#define FLAG_DID_SEELOR_TRADE                            0x276
#define FLAG_0x277                                       0x277
#define FLAG_GOT_HITMON_FROM_DOJO                        0x278
#define FLAG_0x279                                       0x279
#define FLAG_SILPH_2F_DOOR_1                             0x27A
#define FLAG_SILPH_2F_DOOR_2                             0x27B
#define FLAG_SILPH_3F_DOOR_1                             0x27C
#define FLAG_SILPH_3F_DOOR_2                             0x27D
#define FLAG_SILPH_4F_DOOR_1                             0x27E
#define FLAG_SILPH_4F_DOOR_2                             0x27F
#define FLAG_SILPH_5F_DOOR_1                             0x280
#define FLAG_SILPH_5F_DOOR_2                             0x281
#define FLAG_SILPH_5F_DOOR_3                             0x282
#define FLAG_SILPH_6F_DOOR                               0x283
#define FLAG_SILPH_7F_DOOR_1                             0x284
#define FLAG_SILPH_7F_DOOR_2                             0x285
#define FLAG_SILPH_7F_DOOR_3                             0x286
#define FLAG_SILPH_8F_DOOR                               0x287
#define FLAG_SILPH_9F_DOOR_1                             0x288
#define FLAG_SILPH_9F_DOOR_2                             0x289
#define FLAG_SILPH_9F_DOOR_3                             0x28A
#define FLAG_SILPH_9F_DOOR_4                             0x28B
#define FLAG_SILPH_10F_DOOR                              0x28C
#define FLAG_SILPH_11F_DOOR                              0x28D
#define FLAG_0x28E                                       0x28E
#define FLAG_0x28F                                       0x28F
#define FLAG_MET_STICKER_MAN                             0x290
#define FLAG_PALLET_LADY_NOT_BLOCKING_SIGN               0x291
#define FLAG_GOT_VS_SEEKER                               0x292
#define FLAG_GOT_TM19_FROM_ERIKA                         0x293
#define FLAG_GOT_TM33_FROM_THIRSTY_GIRL                  0x294
#define FLAG_GOT_TM20_FROM_THIRSTY_GIRL                  0x295
#define FLAG_GOT_TM16_FROM_THIRSTY_GIRL                  0x296
#define FLAG_GOT_TM03_FROM_MISTY                         0x297
#define FLAG_GOT_TM26_FROM_GIOVANNI                      0x298
#define FLAG_0x299                                       0x299
#define FLAG_GOT_TM04_FROM_SABRINA                       0x29A
#define FLAG_GOT_FAME_CHECKER                            0x29B
#define FLAG_GOT_RECORD_SETTING_MAGIKARP                 0x29C
#define FLAG_TWO_ISLAND_SHOP_INTRODUCED                  0x29D
#define FLAG_TWO_ISLAND_SHOP_EXPANDED_1                  0x29E
#define FLAG_TWO_ISLAND_SHOP_EXPANDED_2                  0x29F
#define FLAG_TWO_ISLAND_SHOP_EXPANDED_3                  0x2A0
#define FLAG_SEVII_DETOUR_FINISHED                       0x2A1
#define FLAG_VISITED_TWO_ISLAND                          0x2A2
#define FLAG_RESCUED_LOSTELLE                            0x2A3
#define FLAG_0x2A4                                       0x2A4
#define FLAG_CAN_USE_ROCKET_HIDEOUT_LIFT                 0x2A5
#define FLAG_GOT_TEA                                     0x2A6
#define FLAG_RECEIVED_AURORA_TICKET                      0x2A7
#define FLAG_RECEIVED_MYSTIC_TICKET                      0x2A8
#define FLAG_RECEIVED_OLD_SEA_MAP                        0x2A9
#define FLAG_WONDER_CARD_UNUSED_1                        0x2AA
#define FLAG_WONDER_CARD_UNUSED_2                        0x2AB
#define FLAG_WONDER_CARD_UNUSED_3                        0x2AC
#define FLAG_WONDER_CARD_UNUSED_4                        0x2AD
#define FLAG_WONDER_CARD_UNUSED_5                        0x2AE
#define FLAG_WONDER_CARD_UNUSED_6                        0x2AF
#define FLAG_WONDER_CARD_UNUSED_7                        0x2B0
#define FLAG_WONDER_CARD_UNUSED_8                        0x2B1
#define FLAG_WONDER_CARD_UNUSED_9                        0x2B2
#define FLAG_WONDER_CARD_UNUSED_10                       0x2B3
#define FLAG_WONDER_CARD_UNUSED_11                       0x2B4
#define FLAG_WONDER_CARD_UNUSED_12                       0x2B5
#define FLAG_WONDER_CARD_UNUSED_13                       0x2B6
#define FLAG_WONDER_CARD_UNUSED_14                       0x2B7
#define FLAG_WONDER_CARD_UNUSED_15                       0x2B8
#define FLAG_WONDER_CARD_UNUSED_16                       0x2B9
#define FLAG_WONDER_CARD_UNUSED_17                       0x2BA
#define NUM_WONDER_CARD_FLAGS                            (1 + FLAG_WONDER_CARD_UNUSED_17 - FLAG_RECEIVED_AURORA_TICKET)

#define FLAG_GOT_POWDER_JAR                              0x2BB
#define FLAG_FOUGHT_MEWTWO                               0x2BC
#define FLAG_FOUGHT_MOLTRES                              0x2BD
#define FLAG_FOUGHT_ARTICUNO                             0x2BE
#define FLAG_FOUGHT_ZAPDOS                               0x2BF
#define FLAG_TUTOR_DOUBLE_EDGE                           0x2C0
#define FLAG_TUTOR_THUNDER_WAVE                          0x2C1
#define FLAG_TUTOR_ROCK_SLIDE                            0x2C2
#define FLAG_TUTOR_EXPLOSION                             0x2C3
#define FLAG_TUTOR_MEGA_PUNCH                            0x2C4
#define FLAG_TUTOR_MEGA_KICK                             0x2C5
#define FLAG_TUTOR_DREAM_EATER                           0x2C6
#define FLAG_TUTOR_SOFT_BOILED                           0x2C7
#define FLAG_TUTOR_SUBSTITUTE                            0x2C8
#define FLAG_TUTOR_SWORDS_DANCE                          0x2C9
#define FLAG_TUTOR_SEISMIC_TOSS                          0x2CA
#define FLAG_TUTOR_COUNTER                               0x2CB
#define FLAG_TUTOR_METRONOME                             0x2CC
#define FLAG_TUTOR_MIMIC                                 0x2CD
#define FLAG_TUTOR_BODY_SLAM                             0x2CE
#define FLAG_VISITED_OAKS_LAB                            0x2CF
#define FLAG_FOUGHT_POWER_PLANT_ELECTRODE_1              0x2D0
#define FLAG_FOUGHT_POWER_PLANT_ELECTRODE_2              0x2D1
#define FLAG_STOPPED_SEAFOAM_B3F_CURRENT                 0x2D2
#define FLAG_STOPPED_SEAFOAM_B4F_CURRENT                 0x2D3
#define FLAG_TALKED_TO_LORELEI_AFTER_WAREHOUSE           0x2D4
#define FLAG_DEFEATED_ROCKETS_IN_WAREHOUSE               0x2D5
#define FLAG_UNLOCKED_ROCKET_WAREHOUSE                   0x2D6
#define FLAG_NO_ROOM_FOR_TM42_AT_MEMORIAL_PILLAR         0x2D7
#define FLAG_LEARNED_YES_NAH_CHANSEY                     0x2D8
#define FLAG_GOT_NEST_BALL_FROM_WATER_PATH_HOUSE_1       0x2D9
#define FLAG_GOT_TOGEPI_EGG                              0x2DA
#define FLAG_NO_ROOM_FOR_TOGEPI_EGG                      0x2DB
#define FLAG_RECOVERED_SAPPHIRE                          0x2DC
#define FLAG_GOT_RUBY                                    0x2DD
#define FLAG_TUTOR_FRENZY_PLANT                          0x2DE
#define FLAG_TUTOR_BLAST_BURN                            0x2DF
#define FLAG_TUTOR_HYDRO_CANNON                          0x2E0
#define FLAG_LEARNED_ALL_MOVES_AT_CAPE_BRINK             0x2E1
#define FLAG_GOT_NUGGET_FROM_DUNSPARCE_TUNNEL            0x2E2
#define FLAG_USED_CUT_ON_RUIN_VALLEY_BRAILLE             0x2E3
#define FLAG_FOUGHT_DEOXYS                               0x2E4
#define FLAG_0x2E5                                       0x2E5
#define FLAG_0x2E6                                       0x2E6
#define FLAG_0x2E7                                       0x2E7
#define FLAG_0x2E8                                       0x2E8
#define FLAG_0x2E9                                       0x2E9
#define FLAG_0x2EA                                       0x2EA
#define FLAG_0x2EB                                       0x2EB
#define FLAG_REVIVED_DOME                                0x2EC
#define FLAG_REVIVED_HELIX                               0x2ED
#define FLAG_REVIVED_AMBER                               0x2EE
#define FLAG_GOT_HM06                                    0x2EF
#define FLAG_SHOWN_MYSTIC_TICKET                         0x2F0
#define FLAG_SHOWN_AURORA_TICKET                         0x2F1
#define FLAG_FOUGHT_LUGIA                                0x2F2
#define FLAG_FOUGHT_HO_OH                                0x2F3
#define FLAG_OAK_SAW_DEX_COMPLETION                      0x2F4
#define FLAG_LUGIA_FLEW_AWAY                             0x2F5
#define FLAG_HO_OH_FLEW_AWAY                             0x2F6
#define FLAG_DEOXYS_FLEW_AWAY                            0x2F7
#define FLAG_TALKED_TO_TEA_LADY_AFTER_HOF                0x2F8
#define FLAG_TALKED_TO_OAKS_AIDE_IN_VERMILION            0x2F9
#define FLAG_GOT_EVERSTONE_FROM_OAKS_AIDE                0x2FA
#define FLAG_GOT_MOON_STONE_FROM_JOYFUL_GAME_CORNER      0x2FB
#define FLAG_GOT_FULL_RESTORE_FROM_THREE_ISLAND_DEFENDER 0x2FC
#define FLAG_GOT_AMULET_COIN_FROM_OAKS_AIDE              0x2FD
#define FLAG_NO_ROOM_FOR_JOYFUL_GAME_CORNER_MOON_STONE   0x2FE
#define FLAG_OAKS_RATING_IS_VIA_PC                       0x2FF

// Unused?
#define FLAG_0x300               0x300
#define FLAG_0x301               0x301
#define FLAG_0x302               0x302
#define FLAG_0x303               0x303
#define FLAG_0x304               0x304
#define FLAG_0x305               0x305
#define FLAG_0x306               0x306
#define FLAG_0x307               0x307
#define FLAG_0x308               0x308
#define FLAG_0x309               0x309
#define FLAG_0x30A               0x30A
#define FLAG_0x30B               0x30B
#define FLAG_0x30C               0x30C
#define FLAG_0x30D               0x30D
#define FLAG_0x30E               0x30E
#define FLAG_0x30F               0x30F
#define FLAG_0x310               0x310
#define FLAG_0x311               0x311
#define FLAG_0x312               0x312
#define FLAG_0x313               0x313
#define FLAG_0x314               0x314
#define FLAG_0x315               0x315
#define FLAG_0x316               0x316
#define FLAG_0x317               0x317
#define FLAG_0x318               0x318
#define FLAG_0x319               0x319
#define FLAG_0x31A               0x31A
#define FLAG_0x31B               0x31B
#define FLAG_0x31C               0x31C
#define FLAG_0x31D               0x31D
#define FLAG_0x31E               0x31E
#define FLAG_0x31F               0x31F
#define FLAG_0x320               0x320
#define FLAG_0x321               0x321
#define FLAG_0x322               0x322
#define FLAG_0x323               0x323
#define FLAG_0x324               0x324
#define FLAG_0x325               0x325
#define FLAG_0x326               0x326
#define FLAG_0x327               0x327
#define FLAG_0x328               0x328
#define FLAG_0x329               0x329
#define FLAG_0x32A               0x32A
#define FLAG_0x32B               0x32B
#define FLAG_0x32C               0x32C
#define FLAG_0x32D               0x32D
#define FLAG_0x32E               0x32E
#define FLAG_0x32F               0x32F
#define FLAG_0x330               0x330
#define FLAG_0x331               0x331
#define FLAG_0x332               0x332
#define FLAG_0x333               0x333
#define FLAG_0x334               0x334
#define FLAG_0x335               0x335
#define FLAG_0x336               0x336
#define FLAG_0x337               0x337
#define FLAG_0x338               0x338
#define FLAG_0x339               0x339
#define FLAG_0x33A               0x33A
#define FLAG_0x33B               0x33B
#define FLAG_0x33C               0x33C
#define FLAG_0x33D               0x33D
#define FLAG_0x33E               0x33E
#define FLAG_0x33F               0x33F
#define FLAG_0x340               0x340
#define FLAG_0x341               0x341
#define FLAG_0x342               0x342
#define FLAG_0x343               0x343
#define FLAG_0x344               0x344
#define FLAG_0x345               0x345
#define FLAG_0x346               0x346
#define FLAG_0x347               0x347
#define FLAG_0x348               0x348
#define FLAG_0x349               0x349
#define FLAG_0x34A               0x34A
#define FLAG_0x34B               0x34B
#define FLAG_0x34C               0x34C
#define FLAG_0x34D               0x34D
#define FLAG_0x34E               0x34E
#define FLAG_0x34F               0x34F
#define FLAG_0x350               0x350
#define FLAG_0x351               0x351
#define FLAG_0x352               0x352
#define FLAG_0x353               0x353
#define FLAG_0x354               0x354
#define FLAG_0x355               0x355
#define FLAG_0x356               0x356
#define FLAG_0x357               0x357
#define FLAG_0x358               0x358
#define FLAG_0x359               0x359
#define FLAG_0x35A               0x35A
#define FLAG_0x35B               0x35B
#define FLAG_0x35C               0x35C
#define FLAG_0x35D               0x35D
#define FLAG_0x35E               0x35E
#define FLAG_0x35F               0x35F
#define FLAG_0x360               0x360
#define FLAG_0x361               0x361
#define FLAG_0x362               0x362
#define FLAG_0x363               0x363
#define FLAG_0x364               0x364
#define FLAG_0x365               0x365
#define FLAG_0x366               0x366
#define FLAG_0x367               0x367
#define FLAG_0x368               0x368
#define FLAG_0x369               0x369
#define FLAG_0x36A               0x36A
#define FLAG_0x36B               0x36B
#define FLAG_0x36C               0x36C
#define FLAG_0x36D               0x36D
#define FLAG_0x36E               0x36E
#define FLAG_0x36F               0x36F
#define FLAG_0x370               0x370
#define FLAG_0x371               0x371
#define FLAG_0x372               0x372
#define FLAG_0x373               0x373
#define FLAG_0x374               0x374
#define FLAG_0x375               0x375
#define FLAG_0x376               0x376
#define FLAG_0x377               0x377
#define FLAG_0x378               0x378
#define FLAG_0x379               0x379
#define FLAG_0x37A               0x37A
#define FLAG_0x37B               0x37B
#define FLAG_0x37C               0x37C
#define FLAG_0x37D               0x37D
#define FLAG_0x37E               0x37E
#define FLAG_0x37F               0x37F
#define FLAG_0x380               0x380
#define FLAG_0x381               0x381
#define FLAG_0x382               0x382
#define FLAG_0x383               0x383
#define FLAG_0x384               0x384
#define FLAG_0x385               0x385
#define FLAG_0x386               0x386
#define FLAG_0x387               0x387
#define FLAG_0x388               0x388
#define FLAG_0x389               0x389
#define FLAG_0x38A               0x38A
#define FLAG_0x38B               0x38B
#define FLAG_0x38C               0x38C
#define FLAG_0x38D               0x38D
#define FLAG_0x38E               0x38E
#define FLAG_0x38F               0x38F
#define FLAG_0x390               0x390
#define FLAG_0x391               0x391
#define FLAG_0x392               0x392
#define FLAG_0x393               0x393
#define FLAG_0x394               0x394
#define FLAG_0x395               0x395
#define FLAG_0x396               0x396
#define FLAG_0x397               0x397
#define FLAG_0x398               0x398
#define FLAG_0x399               0x399
#define FLAG_0x39A               0x39A
#define FLAG_0x39B               0x39B
#define FLAG_0x39C               0x39C
#define FLAG_0x39D               0x39D
#define FLAG_0x39E               0x39E
#define FLAG_0x39F               0x39F
#define FLAG_0x3A0               0x3A0
#define FLAG_0x3A1               0x3A1
#define FLAG_0x3A2               0x3A2
#define FLAG_0x3A3               0x3A3
#define FLAG_0x3A4               0x3A4
#define FLAG_0x3A5               0x3A5
#define FLAG_0x3A6               0x3A6
#define FLAG_0x3A7               0x3A7
#define FLAG_0x3A8               0x3A8
#define FLAG_0x3A9               0x3A9
#define FLAG_0x3AA               0x3AA
#define FLAG_0x3AB               0x3AB
#define FLAG_0x3AC               0x3AC
#define FLAG_0x3AD               0x3AD
#define FLAG_0x3AE               0x3AE
#define FLAG_0x3AF               0x3AF
#define FLAG_0x3B0               0x3B0
#define FLAG_0x3B1               0x3B1
#define FLAG_0x3B2               0x3B2
#define FLAG_0x3B3               0x3B3
#define FLAG_0x3B4               0x3B4
#define FLAG_0x3B5               0x3B5
#define FLAG_0x3B6               0x3B6
#define FLAG_0x3B7               0x3B7
#define FLAG_0x3B8               0x3B8
#define FLAG_0x3B9               0x3B9
#define FLAG_0x3BA               0x3BA
#define FLAG_0x3BB               0x3BB
#define FLAG_0x3BC               0x3BC
#define FLAG_0x3BD               0x3BD
#define FLAG_0x3BE               0x3BE
#define FLAG_0x3BF               0x3BF
#define FLAG_0x3C0               0x3C0
#define FLAG_0x3C1               0x3C1
#define FLAG_0x3C2               0x3C2
#define FLAG_0x3C3               0x3C3
#define FLAG_0x3C4               0x3C4
#define FLAG_0x3C5               0x3C5
#define FLAG_0x3C6               0x3C6
#define FLAG_0x3C7               0x3C7
#define FLAG_0x3C8               0x3C8
#define FLAG_0x3C9               0x3C9
#define FLAG_0x3CA               0x3CA
#define FLAG_0x3CB               0x3CB
#define FLAG_0x3CC               0x3CC
#define FLAG_0x3CD               0x3CD
#define FLAG_0x3CE               0x3CE
#define FLAG_0x3CF               0x3CF
#define FLAG_0x3D0               0x3D0
#define FLAG_0x3D1               0x3D1
#define FLAG_0x3D2               0x3D2
#define FLAG_0x3D3               0x3D3
#define FLAG_0x3D4               0x3D4
#define FLAG_0x3D5               0x3D5
#define FLAG_0x3D6               0x3D6
#define FLAG_0x3D7               0x3D7
#define FLAG_MYSTERY_GIFT_DONE   0x3D8
#define FLAG_MYSTERY_GIFT_1      0x3D9
#define FLAG_MYSTERY_GIFT_2      0x3DA
#define FLAG_MYSTERY_GIFT_3      0x3DB
#define FLAG_MYSTERY_GIFT_4      0x3DC
#define FLAG_MYSTERY_GIFT_5      0x3DD
#define FLAG_MYSTERY_GIFT_6      0x3DE
#define FLAG_MYSTERY_GIFT_7      0x3DF
#define FLAG_MYSTERY_GIFT_8      0x3E0
#define FLAG_MYSTERY_GIFT_9      0x3E1
#define FLAG_MYSTERY_GIFT_10     0x3E2
#define FLAG_MYSTERY_GIFT_11     0x3E3
#define FLAG_MYSTERY_GIFT_12     0x3E4
#define FLAG_MYSTERY_GIFT_13     0x3E5
#define FLAG_MYSTERY_GIFT_14     0x3E6
#define FLAG_MYSTERY_GIFT_15     0x3E7

#define FLAG_HIDDEN_ITEMS_START 1000 // 0x3E8

#define FLAG_HIDDEN_ITEM_VIRIDIAN_FOREST_POTION                            (FLAG_HIDDEN_ITEMS_START +   0)
#define FLAG_HIDDEN_ITEM_VIRIDIAN_FOREST_ANTIDOTE                          (FLAG_HIDDEN_ITEMS_START +   1)
#define FLAG_HIDDEN_ITEM_MT_MOON_B2F_MOON_STONE                            (FLAG_HIDDEN_ITEMS_START +   2)
#define FLAG_HIDDEN_ITEM_MT_MOON_B2F_ETHER                                 (FLAG_HIDDEN_ITEMS_START +   3)
#define FLAG_HIDDEN_ITEM_ROUTE25_ELIXIR                                    (FLAG_HIDDEN_ITEMS_START +   4)
#define FLAG_HIDDEN_ITEM_ROUTE25_ETHER                                     (FLAG_HIDDEN_ITEMS_START +   5)
#define FLAG_HIDDEN_ITEM_ROUTE9_ETHER                                      (FLAG_HIDDEN_ITEMS_START +   6)
#define FLAG_HIDDEN_ITEM_UNUSED_0x07                                       (FLAG_HIDDEN_ITEMS_START +   7)
#define FLAG_HIDDEN_ITEM_SSANNE_B1F_CORRIDOR_HYPER_POTION                  (FLAG_HIDDEN_ITEMS_START +   8)
#define FLAG_HIDDEN_ITEM_ROUTE10_SUPER_POTION                              (FLAG_HIDDEN_ITEMS_START +   9)
#define FLAG_HIDDEN_ITEM_ROUTE10_MAX_ETHER                                 (FLAG_HIDDEN_ITEMS_START +  10)
#define FLAG_HIDDEN_ITEM_ROCKET_HIDEOUT_B1F_PP_UP                          (FLAG_HIDDEN_ITEMS_START +  11)
#define FLAG_HIDDEN_ITEM_ROCKET_HIDEOUT_B3F_NUGGET                         (FLAG_HIDDEN_ITEMS_START +  12)
#define FLAG_HIDDEN_ITEM_ROCKET_HIDEOUT_B4F_NEST_BALL                      (FLAG_HIDDEN_ITEMS_START +  13)
#define FLAG_HIDDEN_ITEM_POKEMON_TOWER_5F_BIG_MUSHROOM                     (FLAG_HIDDEN_ITEMS_START +  14)
#define FLAG_HIDDEN_ITEM_ROUTE13_PP_UP                                     (FLAG_HIDDEN_ITEMS_START +  15)
#define FLAG_HIDDEN_ITEM_UNUSED_0x10                                       (FLAG_HIDDEN_ITEMS_START +  16)
#define FLAG_HIDDEN_ITEM_ROUTE17_RARE_CANDY                                (FLAG_HIDDEN_ITEMS_START +  17)
#define FLAG_HIDDEN_ITEM_ROUTE17_FULL_RESTORE                              (FLAG_HIDDEN_ITEMS_START +  18)
#define FLAG_HIDDEN_ITEM_ROUTE17_PP_UP                                     (FLAG_HIDDEN_ITEMS_START +  19)
#define FLAG_HIDDEN_ITEM_ROUTE17_MAX_REVIVE                                (FLAG_HIDDEN_ITEMS_START +  20)
#define FLAG_HIDDEN_ITEM_ROUTE17_MAX_ELIXIR                                (FLAG_HIDDEN_ITEMS_START +  21)
#define FLAG_HIDDEN_ITEM_SAFARI_ZONE_CENTER_LEAF_STONE                     (FLAG_HIDDEN_ITEMS_START +  22)
#define FLAG_HIDDEN_ITEM_SAFARI_ZONE_WEST_REVIVE                           (FLAG_HIDDEN_ITEMS_START +  23)
#define FLAG_HIDDEN_ITEM_SILPH_CO_5F_ELIXIR                                (FLAG_HIDDEN_ITEMS_START +  24)
#define FLAG_HIDDEN_ITEM_SILPH_CO_9F_MAX_POTION                            (FLAG_HIDDEN_ITEMS_START +  25)
#define FLAG_HIDDEN_ITEM_SAFFRON_CITY_COPYCATS_HOUSE_2F_NUGGET             (FLAG_HIDDEN_ITEMS_START +  26)
#define FLAG_HIDDEN_ITEM_POWER_PLANT_MAX_ELIXIR                            (FLAG_HIDDEN_ITEMS_START +  27)
#define FLAG_HIDDEN_ITEM_POWER_PLANT_THUNDER_STONE                         (FLAG_HIDDEN_ITEMS_START +  28)
#define FLAG_HIDDEN_ITEM_SEAFOAM_ISLANDS_B3F_NUGGET                        (FLAG_HIDDEN_ITEMS_START +  29)
#define FLAG_HIDDEN_ITEM_SEAFOAM_ISLANDS_B4F_WATER_STONE                   (FLAG_HIDDEN_ITEMS_START +  30)
#define FLAG_HIDDEN_ITEM_POKEMON_MANSION_1F_MOON_STONE                     (FLAG_HIDDEN_ITEMS_START +  31)
#define FLAG_HIDDEN_ITEM_POKEMON_MANSION_3F_RARE_CANDY                     (FLAG_HIDDEN_ITEMS_START +  32)
#define FLAG_HIDDEN_ITEM_POKEMON_MANSION_B1F_ELIXIR                        (FLAG_HIDDEN_ITEMS_START +  33)
#define FLAG_HIDDEN_ITEM_ROUTE23_FULL_RESTORE                              (FLAG_HIDDEN_ITEMS_START +  34)
#define FLAG_HIDDEN_ITEM_ROUTE23_ULTRA_BALL                                (FLAG_HIDDEN_ITEMS_START +  35)
#define FLAG_HIDDEN_ITEM_ROUTE23_MAX_ETHER                                 (FLAG_HIDDEN_ITEMS_START +  36)
#define FLAG_HIDDEN_ITEM_VICTORY_ROAD_1F_ULTRA_BALL                        (FLAG_HIDDEN_ITEMS_START +  37)
#define FLAG_HIDDEN_ITEM_VICTORY_ROAD_1F_FULL_RESTORE                      (FLAG_HIDDEN_ITEMS_START +  38)
#define FLAG_HIDDEN_ITEM_CERULEAN_CAVE_1F_ULTRA_BALL                       (FLAG_HIDDEN_ITEMS_START +  39)
#define FLAG_HIDDEN_ITEM_UNUSED_0x28                                       (FLAG_HIDDEN_ITEMS_START +  40)
#define FLAG_HIDDEN_ITEM_ROUTE11_ESCAPE_ROPE                               (FLAG_HIDDEN_ITEMS_START +  41)
#define FLAG_HIDDEN_ITEM_ROUTE12_HYPER_POTION                              (FLAG_HIDDEN_ITEMS_START +  42)
#define FLAG_HIDDEN_ITEM_UNUSED_0x2B                                       (FLAG_HIDDEN_ITEMS_START +  43)
#define FLAG_HIDDEN_ITEM_UNUSED_0x2C                                       (FLAG_HIDDEN_ITEMS_START +  44)
#define FLAG_HIDDEN_ITEM_UNUSED_0x2D                                       (FLAG_HIDDEN_ITEMS_START +  45)
#define FLAG_HIDDEN_ITEM_UNUSED_0x2E                                       (FLAG_HIDDEN_ITEMS_START +  46)
#define FLAG_HIDDEN_ITEM_CELADON_CITY_PP_UP                                (FLAG_HIDDEN_ITEMS_START +  47)
#define FLAG_HIDDEN_ITEM_VERMILION_CITY_MAX_ETHER                          (FLAG_HIDDEN_ITEMS_START +  48)
#define FLAG_HIDDEN_ITEM_CERULEAN_CITY_RARE_CANDY                          (FLAG_HIDDEN_ITEMS_START +  49)
#define FLAG_HIDDEN_ITEM_ROUTE4_GREAT_BALL                                 (FLAG_HIDDEN_ITEMS_START +  50)
#define FLAG_HIDDEN_ITEM_CELADON_CITY_GAME_CORNER_COINS                    (FLAG_HIDDEN_ITEMS_START +  51)
#define FLAG_HIDDEN_ITEM_CELADON_CITY_GAME_CORNER_COINS_2                  (FLAG_HIDDEN_ITEMS_START +  52)
#define FLAG_HIDDEN_ITEM_CELADON_CITY_GAME_CORNER_COINS_3                  (FLAG_HIDDEN_ITEMS_START +  53)
#define FLAG_HIDDEN_ITEM_CELADON_CITY_GAME_CORNER_COINS_4                  (FLAG_HIDDEN_ITEMS_START +  54)
#define FLAG_HIDDEN_ITEM_CELADON_CITY_GAME_CORNER_COINS_5                  (FLAG_HIDDEN_ITEMS_START +  55)
#define FLAG_HIDDEN_ITEM_CELADON_CITY_GAME_CORNER_COINS_6                  (FLAG_HIDDEN_ITEMS_START +  56)
#define FLAG_HIDDEN_ITEM_CELADON_CITY_GAME_CORNER_COINS_7                  (FLAG_HIDDEN_ITEMS_START +  57)
#define FLAG_HIDDEN_ITEM_CELADON_CITY_GAME_CORNER_COINS_8                  (FLAG_HIDDEN_ITEMS_START +  58)
#define FLAG_HIDDEN_ITEM_CELADON_CITY_GAME_CORNER_COINS_9                  (FLAG_HIDDEN_ITEMS_START +  59)
#define FLAG_HIDDEN_ITEM_CELADON_CITY_GAME_CORNER_COINS_10                 (FLAG_HIDDEN_ITEMS_START +  60)
#define FLAG_HIDDEN_ITEM_CELADON_CITY_GAME_CORNER_COINS_11                 (FLAG_HIDDEN_ITEMS_START +  61)
#define FLAG_HIDDEN_ITEM_CELADON_CITY_GAME_CORNER_COINS_12                 (FLAG_HIDDEN_ITEMS_START +  62)
#define FLAG_HIDDEN_ITEM_SEVEN_ISLAND_SEVAULT_CANYON_CHERI_BERRY           (FLAG_HIDDEN_ITEMS_START +  63)
#define FLAG_HIDDEN_ITEM_SEVEN_ISLAND_TANOBY_RUINS_HEART_SCALE_4           (FLAG_HIDDEN_ITEMS_START +  64)
#define FLAG_HIDDEN_ITEM_SEVEN_ISLAND_TANOBY_RUINS_HEART_SCALE             (FLAG_HIDDEN_ITEMS_START +  65)
#define FLAG_HIDDEN_ITEM_SEVEN_ISLAND_TANOBY_RUINS_HEART_SCALE_2           (FLAG_HIDDEN_ITEMS_START +  66)
#define FLAG_HIDDEN_ITEM_SEVEN_ISLAND_TANOBY_RUINS_HEART_SCALE_3           (FLAG_HIDDEN_ITEMS_START +  67)
#define FLAG_HIDDEN_ITEM_FIVE_ISLAND_ROCKET_WAREHOUSE_NEST_BALL            (FLAG_HIDDEN_ITEMS_START +  68)
#define FLAG_HIDDEN_ITEM_FIVE_ISLAND_ROCKET_WAREHOUSE_NET_BALL             (FLAG_HIDDEN_ITEMS_START +  69)
#define FLAG_HIDDEN_ITEM_UNDERGROUND_PATH_NORTH_SOUTH_TUNNEL_POTION        (FLAG_HIDDEN_ITEMS_START +  70)
#define FLAG_HIDDEN_ITEM_UNDERGROUND_PATH_NORTH_SOUTH_TUNNEL_ANTIDOTE      (FLAG_HIDDEN_ITEMS_START +  71)
#define FLAG_HIDDEN_ITEM_UNDERGROUND_PATH_NORTH_SOUTH_TUNNEL_PARALYZE_HEAL (FLAG_HIDDEN_ITEMS_START +  72)
#define FLAG_HIDDEN_ITEM_UNDERGROUND_PATH_NORTH_SOUTH_TUNNEL_AWAKENING     (FLAG_HIDDEN_ITEMS_START +  73)
#define FLAG_HIDDEN_ITEM_UNDERGROUND_PATH_NORTH_SOUTH_TUNNEL_BURN_HEAL     (FLAG_HIDDEN_ITEMS_START +  74)
#define FLAG_HIDDEN_ITEM_UNDERGROUND_PATH_NORTH_SOUTH_TUNNEL_ICE_HEAL      (FLAG_HIDDEN_ITEMS_START +  75)
#define FLAG_HIDDEN_ITEM_UNDERGROUND_PATH_NORTH_SOUTH_TUNNEL_ETHER         (FLAG_HIDDEN_ITEMS_START +  76)
#define FLAG_HIDDEN_ITEM_UNDERGROUND_PATH_EAST_WEST_TUNNEL_POTION          (FLAG_HIDDEN_ITEMS_START +  77)
#define FLAG_HIDDEN_ITEM_UNDERGROUND_PATH_EAST_WEST_TUNNEL_ANTIDOTE        (FLAG_HIDDEN_ITEMS_START +  78)
#define FLAG_HIDDEN_ITEM_UNDERGROUND_PATH_EAST_WEST_TUNNEL_PARALYZE_HEAL   (FLAG_HIDDEN_ITEMS_START +  79)
#define FLAG_HIDDEN_ITEM_UNDERGROUND_PATH_EAST_WEST_TUNNEL_AWAKENING       (FLAG_HIDDEN_ITEMS_START +  80)
#define FLAG_HIDDEN_ITEM_UNDERGROUND_PATH_EAST_WEST_TUNNEL_BURN_HEAL       (FLAG_HIDDEN_ITEMS_START +  81)
#define FLAG_HIDDEN_ITEM_UNDERGROUND_PATH_EAST_WEST_TUNNEL_ICE_HEAL        (FLAG_HIDDEN_ITEMS_START +  82)
#define FLAG_HIDDEN_ITEM_UNDERGROUND_PATH_EAST_WEST_TUNNEL_ETHER           (FLAG_HIDDEN_ITEMS_START +  83)
#define FLAG_HIDDEN_ITEM_MT_MOON_B1F_TINY_MUSHROOM                         (FLAG_HIDDEN_ITEMS_START +  84)
#define FLAG_HIDDEN_ITEM_MT_MOON_B1F_TINY_MUSHROOM_2                       (FLAG_HIDDEN_ITEMS_START +  85)
#define FLAG_HIDDEN_ITEM_MT_MOON_B1F_TINY_MUSHROOM_3                       (FLAG_HIDDEN_ITEMS_START +  86)
#define FLAG_HIDDEN_ITEM_MT_MOON_B1F_BIG_MUSHROOM                          (FLAG_HIDDEN_ITEMS_START +  87)
#define FLAG_HIDDEN_ITEM_MT_MOON_B1F_BIG_MUSHROOM_2                        (FLAG_HIDDEN_ITEMS_START +  88)
#define FLAG_HIDDEN_ITEM_MT_MOON_B1F_BIG_MUSHROOM_3                        (FLAG_HIDDEN_ITEMS_START +  89)
#define FLAG_HIDDEN_ITEM_THREE_ISLAND_BERRY_FOREST_RAZZ_BERRY              (FLAG_HIDDEN_ITEMS_START +  90)
#define FLAG_HIDDEN_ITEM_THREE_ISLAND_BERRY_FOREST_BLUK_BERRY              (FLAG_HIDDEN_ITEMS_START +  91)
#define FLAG_HIDDEN_ITEM_THREE_ISLAND_BERRY_FOREST_NANAB_BERRY             (FLAG_HIDDEN_ITEMS_START +  92)
#define FLAG_HIDDEN_ITEM_THREE_ISLAND_BERRY_FOREST_WEPEAR_BERRY            (FLAG_HIDDEN_ITEMS_START +  93)
#define FLAG_HIDDEN_ITEM_THREE_ISLAND_BERRY_FOREST_ORAN_BERRY              (FLAG_HIDDEN_ITEMS_START +  94)
#define FLAG_HIDDEN_ITEM_THREE_ISLAND_BERRY_FOREST_CHERI_BERRY             (FLAG_HIDDEN_ITEMS_START +  95)
#define FLAG_HIDDEN_ITEM_THREE_ISLAND_BERRY_FOREST_CHESTO_BERRY            (FLAG_HIDDEN_ITEMS_START +  96)
#define FLAG_HIDDEN_ITEM_THREE_ISLAND_BERRY_FOREST_PECHA_BERRY             (FLAG_HIDDEN_ITEMS_START +  97)
#define FLAG_HIDDEN_ITEM_THREE_ISLAND_BERRY_FOREST_RAWST_BERRY             (FLAG_HIDDEN_ITEMS_START +  98)
#define FLAG_HIDDEN_ITEM_THREE_ISLAND_BERRY_FOREST_ASPEAR_BERRY            (FLAG_HIDDEN_ITEMS_START +  99)
#define FLAG_HIDDEN_ITEM_THREE_ISLAND_BERRY_FOREST_PERSIM_BERRY            (FLAG_HIDDEN_ITEMS_START + 100)
#define FLAG_HIDDEN_ITEM_THREE_ISLAND_BERRY_FOREST_PINAP_BERRY             (FLAG_HIDDEN_ITEMS_START + 101)
#define FLAG_HIDDEN_ITEM_THREE_ISLAND_BERRY_FOREST_LUM_BERRY               (FLAG_HIDDEN_ITEMS_START + 102)
#define FLAG_HIDDEN_ITEM_ONE_ISLAND_TREASURE_BEACH_STARDUST                (FLAG_HIDDEN_ITEMS_START + 103)
#define FLAG_HIDDEN_ITEM_ONE_ISLAND_TREASURE_BEACH_STARDUST_2              (FLAG_HIDDEN_ITEMS_START + 104)
#define FLAG_HIDDEN_ITEM_ONE_ISLAND_TREASURE_BEACH_PEARL                   (FLAG_HIDDEN_ITEMS_START + 105)
#define FLAG_HIDDEN_ITEM_ONE_ISLAND_TREASURE_BEACH_PEARL_2                 (FLAG_HIDDEN_ITEMS_START + 106)
#define FLAG_HIDDEN_ITEM_ONE_ISLAND_TREASURE_BEACH_ULTRA_BALL              (FLAG_HIDDEN_ITEMS_START + 107)
#define FLAG_HIDDEN_ITEM_ONE_ISLAND_TREASURE_BEACH_ULTRA_BALL_2            (FLAG_HIDDEN_ITEMS_START + 108)
#define FLAG_HIDDEN_ITEM_ONE_ISLAND_TREASURE_BEACH_STAR_PIECE              (FLAG_HIDDEN_ITEMS_START + 109)
#define FLAG_HIDDEN_ITEM_ONE_ISLAND_TREASURE_BEACH_BIG_PEARL               (FLAG_HIDDEN_ITEMS_START + 110)
#define FLAG_HIDDEN_ITEM_TWO_ISLAND_CAPE_BRINK_RARE_CANDY                  (FLAG_HIDDEN_ITEMS_START + 111)
#define FLAG_HIDDEN_ITEM_PEWTER_CITY_POKE_BALL                             (FLAG_HIDDEN_ITEMS_START + 112)
#define FLAG_HIDDEN_ITEM_ROUTE3_ORAN_BERRY                                 (FLAG_HIDDEN_ITEMS_START + 113)
#define FLAG_HIDDEN_ITEM_ROUTE4_PERSIM_BERRY                               (FLAG_HIDDEN_ITEMS_START + 114)
#define FLAG_HIDDEN_ITEM_ROUTE24_PECHA_BERRY                               (FLAG_HIDDEN_ITEMS_START + 115)
#define FLAG_HIDDEN_ITEM_ROUTE25_ORAN_BERRY                                (FLAG_HIDDEN_ITEMS_START + 116)
#define FLAG_HIDDEN_ITEM_ROUTE25_BLUK_BERRY                                (FLAG_HIDDEN_ITEMS_START + 117)
#define FLAG_HIDDEN_ITEM_ROUTE6_SITRUS_BERRY                               (FLAG_HIDDEN_ITEMS_START + 118)
#define FLAG_HIDDEN_ITEM_ROUTE6_RARE_CANDY                                 (FLAG_HIDDEN_ITEMS_START + 119)
#define FLAG_HIDDEN_ITEM_SSANNE_KITCHEN_PECHA_BERRY                        (FLAG_HIDDEN_ITEMS_START + 120)
#define FLAG_HIDDEN_ITEM_SSANNE_KITCHEN_CHERI_BERRY                        (FLAG_HIDDEN_ITEMS_START + 121)
#define FLAG_HIDDEN_ITEM_SSANNE_KITCHEN_CHESTO_BERRY                       (FLAG_HIDDEN_ITEMS_START + 122)
#define FLAG_HIDDEN_ITEM_ROUTE9_RARE_CANDY                                 (FLAG_HIDDEN_ITEMS_START + 123)
#define FLAG_HIDDEN_ITEM_UNUSED_0x7C                                       (FLAG_HIDDEN_ITEMS_START + 124)
#define FLAG_HIDDEN_ITEM_ROUTE10_PERSIM_BERRY                              (FLAG_HIDDEN_ITEMS_START + 125)
#define FLAG_HIDDEN_ITEM_ROUTE10_CHERI_BERRY                               (FLAG_HIDDEN_ITEMS_START + 126)
#define FLAG_HIDDEN_ITEM_ROUTE8_RAWST_BERRY                                (FLAG_HIDDEN_ITEMS_START + 127)
#define FLAG_HIDDEN_ITEM_ROUTE8_LUM_BERRY                                  (FLAG_HIDDEN_ITEMS_START + 128)
#define FLAG_HIDDEN_ITEM_ROUTE8_LEPPA_BERRY                                (FLAG_HIDDEN_ITEMS_START + 129)
#define FLAG_HIDDEN_ITEM_ROUTE12_RARE_CANDY                                (FLAG_HIDDEN_ITEMS_START + 130)
#define FLAG_HIDDEN_ITEM_ROUTE12_LEFTOVERS                                 (FLAG_HIDDEN_ITEMS_START + 131)
#define FLAG_HIDDEN_ITEM_ROUTE16_LEFTOVERS                                 (FLAG_HIDDEN_ITEMS_START + 132)
#define FLAG_HIDDEN_ITEM_FUCHSIA_CITY_MAX_REVIVE                           (FLAG_HIDDEN_ITEMS_START + 133)
#define FLAG_HIDDEN_ITEM_ROCKET_HIDEOUT_B4F_NET_BALL                       (FLAG_HIDDEN_ITEMS_START + 134)
#define FLAG_HIDDEN_ITEM_SILPH_CO_2F_ULTRA_BALL                            (FLAG_HIDDEN_ITEMS_START + 135)
#define FLAG_HIDDEN_ITEM_SILPH_CO_3F_PROTEIN                               (FLAG_HIDDEN_ITEMS_START + 136)
#define FLAG_HIDDEN_ITEM_SILPH_CO_4F_IRON                                  (FLAG_HIDDEN_ITEMS_START + 137)
#define FLAG_HIDDEN_ITEM_SILPH_CO_5F_PP_UP                                 (FLAG_HIDDEN_ITEMS_START + 138)
#define FLAG_HIDDEN_ITEM_SILPH_CO_6F_CARBOS                                (FLAG_HIDDEN_ITEMS_START + 139)
#define FLAG_HIDDEN_ITEM_SILPH_CO_7F_ZINC                                  (FLAG_HIDDEN_ITEMS_START + 140)
#define FLAG_HIDDEN_ITEM_SILPH_CO_8F_NUGGET                                (FLAG_HIDDEN_ITEMS_START + 141)
#define FLAG_HIDDEN_ITEM_SILPH_CO_9F_CALCIUM                               (FLAG_HIDDEN_ITEMS_START + 142)
#define FLAG_HIDDEN_ITEM_SILPH_CO_10F_HP_UP                                (FLAG_HIDDEN_ITEMS_START + 143)
#define FLAG_HIDDEN_ITEM_SILPH_CO_11F_REVIVE                               (FLAG_HIDDEN_ITEMS_START + 144)
#define FLAG_HIDDEN_ITEM_ROUTE23_LUM_BERRY                                 (FLAG_HIDDEN_ITEMS_START + 145)
#define FLAG_HIDDEN_ITEM_ROUTE23_SITRUS_BERRY                              (FLAG_HIDDEN_ITEMS_START + 146)
#define FLAG_HIDDEN_ITEM_ROUTE23_ASPEAR_BERRY                              (FLAG_HIDDEN_ITEMS_START + 147)
#define FLAG_HIDDEN_ITEM_ROUTE23_LEPPA_BERRY                               (FLAG_HIDDEN_ITEMS_START + 148)
#define FLAG_HIDDEN_ITEM_ROUTE14_ZINC                                      (FLAG_HIDDEN_ITEMS_START + 149)
#define FLAG_HIDDEN_ITEM_ROUTE9_CHESTO_BERRY                               (FLAG_HIDDEN_ITEMS_START + 150)
#define FLAG_HIDDEN_ITEM_ROUTE10_NANAB_BERRY                               (FLAG_HIDDEN_ITEMS_START + 151)
#define FLAG_HIDDEN_ITEM_ROUTE7_WEPEAR_BERRY                               (FLAG_HIDDEN_ITEMS_START + 152)
#define FLAG_HIDDEN_ITEM_ROUTE20_STARDUST                                  (FLAG_HIDDEN_ITEMS_START + 153)
#define FLAG_HIDDEN_ITEM_ROUTE21_NORTH_PEARL                               (FLAG_HIDDEN_ITEMS_START + 154)
#define FLAG_HIDDEN_ITEM_ROUTE23_MAX_ELIXIR                                (FLAG_HIDDEN_ITEMS_START + 155)
#define FLAG_HIDDEN_ITEM_ROUTE4_RAZZ_BERRY                                 (FLAG_HIDDEN_ITEMS_START + 156)
#define FLAG_HIDDEN_ITEM_ROUTE14_PINAP_BERRY                               (FLAG_HIDDEN_ITEMS_START + 157)
#define FLAG_HIDDEN_ITEM_MT_EMBER_EXTERIOR_FIRE_STONE                      (FLAG_HIDDEN_ITEMS_START + 158)
#define FLAG_HIDDEN_ITEM_POKEMON_TOWER_7F_SOOTHE_BELL                      (FLAG_HIDDEN_ITEMS_START + 159)
#define FLAG_HIDDEN_ITEM_NAVEL_ROCK_SUMMIT_SACRED_ASH                      (FLAG_HIDDEN_ITEMS_START + 160)
#define FLAG_HIDDEN_ITEM_TWO_ISLAND_CAPE_BRINK_PP_MAX                      (FLAG_HIDDEN_ITEMS_START + 161)
#define FLAG_HIDDEN_ITEM_MT_EMBER_EXTERIOR_ULTRA_BALL                      (FLAG_HIDDEN_ITEMS_START + 162)
#define FLAG_HIDDEN_ITEM_THREE_ISLAND_DUNSPARCE_TUNNEL_NUGGET              (FLAG_HIDDEN_ITEMS_START + 163)
#define FLAG_HIDDEN_ITEM_THREE_ISLAND_PP_UP                                (FLAG_HIDDEN_ITEMS_START + 164)
#define FLAG_HIDDEN_ITEM_THREE_ISLAND_BOND_BRIDGE_MAX_REPEL                (FLAG_HIDDEN_ITEMS_START + 165)
#define FLAG_HIDDEN_ITEM_THREE_ISLAND_BOND_BRIDGE_PEARL                    (FLAG_HIDDEN_ITEMS_START + 166)
#define FLAG_HIDDEN_ITEM_THREE_ISLAND_BOND_BRIDGE_STARDUST                 (FLAG_HIDDEN_ITEMS_START + 167)
#define FLAG_HIDDEN_ITEM_FOUR_ISLAND_PEARL                                 (FLAG_HIDDEN_ITEMS_START + 168)
#define FLAG_HIDDEN_ITEM_FOUR_ISLAND_ULTRA_BALL                            (FLAG_HIDDEN_ITEMS_START + 169)
#define FLAG_HIDDEN_ITEM_FIVE_ISLAND_MEMORIAL_PILLAR_BIG_PEARL             (FLAG_HIDDEN_ITEMS_START + 170)
#define FLAG_HIDDEN_ITEM_FIVE_ISLAND_MEMORIAL_PILLAR_RAZZ_BERRY            (FLAG_HIDDEN_ITEMS_START + 171)
#define FLAG_HIDDEN_ITEM_FIVE_ISLAND_MEMORIAL_PILLAR_SITRUS_BERRY          (FLAG_HIDDEN_ITEMS_START + 172)
#define FLAG_HIDDEN_ITEM_FIVE_ISLAND_MEMORIAL_PILLAR_BLUK_BERRY            (FLAG_HIDDEN_ITEMS_START + 173)
#define FLAG_HIDDEN_ITEM_FIVE_ISLAND_RESORT_GORGEOUS_NEST_BALL             (FLAG_HIDDEN_ITEMS_START + 174)
#define FLAG_HIDDEN_ITEM_FIVE_ISLAND_RESORT_GORGEOUS_STARDUST              (FLAG_HIDDEN_ITEMS_START + 175)
#define FLAG_HIDDEN_ITEM_FIVE_ISLAND_RESORT_GORGEOUS_STAR_PIECE            (FLAG_HIDDEN_ITEMS_START + 176)
#define FLAG_HIDDEN_ITEM_FIVE_ISLAND_RESORT_GORGEOUS_STARDUST_2            (FLAG_HIDDEN_ITEMS_START + 177)
#define FLAG_HIDDEN_ITEM_SIX_ISLAND_OUTCAST_ISLAND_STAR_PIECE              (FLAG_HIDDEN_ITEMS_START + 178)
#define FLAG_HIDDEN_ITEM_SIX_ISLAND_OUTCAST_ISLAND_NET_BALL                (FLAG_HIDDEN_ITEMS_START + 179)
#define FLAG_HIDDEN_ITEM_SIX_ISLAND_GREEN_PATH_ULTRA_BALL                  (FLAG_HIDDEN_ITEMS_START + 180)
#define FLAG_HIDDEN_ITEM_SIX_ISLAND_WATER_PATH_ASPEAR_BERRY                (FLAG_HIDDEN_ITEMS_START + 181)
#define FLAG_HIDDEN_ITEM_SIX_ISLAND_WATER_PATH_ORAN_BERRY                  (FLAG_HIDDEN_ITEMS_START + 182)
#define FLAG_HIDDEN_ITEM_SIX_ISLAND_WATER_PATH_PINAP_BERRY                 (FLAG_HIDDEN_ITEMS_START + 183)
#define FLAG_HIDDEN_ITEM_SIX_ISLAND_LEPPA_BERRY                            (FLAG_HIDDEN_ITEMS_START + 184)
#define FLAG_HIDDEN_ITEM_SEVEN_ISLAND_TRAINER_TOWER_BIG_PEARL              (FLAG_HIDDEN_ITEMS_START + 185)
#define FLAG_HIDDEN_ITEM_SEVEN_ISLAND_TRAINER_TOWER_PEARL                  (FLAG_HIDDEN_ITEMS_START + 186)
#define FLAG_HIDDEN_ITEM_SEVEN_ISLAND_TRAINER_TOWER_NANAB_BERRY            (FLAG_HIDDEN_ITEMS_START + 187)
#define FLAG_HIDDEN_ITEM_SEVEN_ISLAND_SEVAULT_CANYON_ENTRANCE_RAWST_BERRY  (FLAG_HIDDEN_ITEMS_START + 188)
#define FLAG_HIDDEN_ITEM_VIRIDIAN_CITY_GYM_MACHO_BRACE                     (FLAG_HIDDEN_ITEMS_START + 189)
#define FLAG_HIDDEN_ITEM_SSANNE_EXTERIOR_LAVA_COOKIE                       (FLAG_HIDDEN_ITEMS_START + 190)

// Unused hidden item flags
#define FLAG_GOT_BRICK_PIECE            0x4A7
#define FLAG_HIDE_MANSION_OAK           0x4A8
#define FLAG_HIDE_MANSION_MEW           0x4A9
#define FLAG_DEFEATED_MANSION_OAK       0x4AA
#define FLAG_FOUGHT_MANSION_MEW         0x4AB
#define FLAG_HARD_MODE                  0x4AC
#define FLAG_GOT_FOSSIL_MON_GIFT        0x4AD // FRLG Legacy: Fuchsia fossil-mon gift
// 0x4AE: formerly FLAG_JOHTO_CIRCUIT_CLEARED (Crown Isles, removed in v3). Unused; E4 round 2 uses FLAG_E4_ROUND2_CLEARED.
#define FLAG_HIDE_SUPPLY_GENTLEMAN      0x4AF // Randomizer SUPPLY MAN = OFF

// Boss clear flags, 1200
#define FLAG_DEFEATED_BROCK           0x4B0
#define FLAG_DEFEATED_MISTY           0x4B1
#define FLAG_DEFEATED_LT_SURGE        0x4B2
#define FLAG_DEFEATED_ERIKA           0x4B3
#define FLAG_DEFEATED_KOGA            0x4B4
#define FLAG_DEFEATED_SABRINA         0x4B5
#define FLAG_DEFEATED_BLAINE          0x4B6
#define FLAG_DEFEATED_LEADER_GIOVANNI 0x4B7
#define FLAG_DEFEATED_LORELEI         0x4B8
#define FLAG_DEFEATED_BRUNO           0x4B9
#define FLAG_DEFEATED_AGATHA          0x4BA
#define FLAG_DEFEATED_LANCE           0x4BB
#define FLAG_DEFEATED_CHAMP           0x4BC

// FRLG Legacy: persistent cut-tree flags. A felled tree sets its flag so
// it never grows back; 0x4EA-0x4FF remain free.
#define FLAG_CUT_TREE_01                0x4BD
#define FLAG_CUT_TREE_02                0x4BE
#define FLAG_CUT_TREE_03                0x4BF
#define FLAG_CUT_TREE_04                0x4C0
#define FLAG_CUT_TREE_05                0x4C1
#define FLAG_CUT_TREE_06                0x4C2
#define FLAG_CUT_TREE_07                0x4C3
#define FLAG_CUT_TREE_08                0x4C4
#define FLAG_CUT_TREE_09                0x4C5
#define FLAG_CUT_TREE_10                0x4C6
#define FLAG_CUT_TREE_11                0x4C7
#define FLAG_CUT_TREE_12                0x4C8
#define FLAG_CUT_TREE_13                0x4C9
#define FLAG_CUT_TREE_14                0x4CA
#define FLAG_CUT_TREE_15                0x4CB
#define FLAG_CUT_TREE_16                0x4CC
#define FLAG_CUT_TREE_17                0x4CD
#define FLAG_CUT_TREE_18                0x4CE
#define FLAG_CUT_TREE_19                0x4CF
#define FLAG_CUT_TREE_20                0x4D0
#define FLAG_CUT_TREE_21                0x4D1
#define FLAG_CUT_TREE_22                0x4D2
#define FLAG_CUT_TREE_23                0x4D3
#define FLAG_CUT_TREE_24                0x4D4
#define FLAG_CUT_TREE_25                0x4D5
#define FLAG_CUT_TREE_26                0x4D6
#define FLAG_CUT_TREE_27                0x4D7
#define FLAG_CUT_TREE_28                0x4D8
#define FLAG_CUT_TREE_29                0x4D9
#define FLAG_CUT_TREE_30                0x4DA
#define FLAG_CUT_TREE_31                0x4DB
#define FLAG_CUT_TREE_32                0x4DC
#define FLAG_CUT_TREE_33                0x4DD
#define FLAG_CUT_TREE_34                0x4DE
#define FLAG_CUT_TREE_35                0x4DF
#define FLAG_CUT_TREE_36                0x4E0
#define FLAG_CUT_TREE_37                0x4E1
#define FLAG_CUT_TREE_38                0x4E2
#define FLAG_CUT_TREE_39                0x4E3
#define FLAG_CUT_TREE_40                0x4E4
#define FLAG_CUT_TREE_41                0x4E5
#define FLAG_CUT_TREE_42                0x4E6
#define FLAG_CUT_TREE_43                0x4E7
#define FLAG_CUT_TREE_44                0x4E8
#define FLAG_CUT_TREE_45                0x4E9
// FRLG Legacy: postgame rematch-progression tracking. The 8 KANTO_REMATCH flags
// mark that a Kanto gym leader has been re-beaten in the current stage; they are
// cleared when the Johto Isles are cleared so Tier 3 re-tracks them.
#define FLAG_KANTO_REMATCH_BROCK        0x4EA
#define FLAG_KANTO_REMATCH_MISTY        0x4EB
#define FLAG_KANTO_REMATCH_LT_SURGE     0x4EC
#define FLAG_KANTO_REMATCH_ERIKA        0x4ED
#define FLAG_KANTO_REMATCH_KOGA         0x4EE
#define FLAG_KANTO_REMATCH_SABRINA      0x4EF
#define FLAG_KANTO_REMATCH_BLAINE       0x4F0
#define FLAG_KANTO_REMATCH_GIOVANNI     0x4F1
#define FLAG_E4_REMATCH_CLEARED         0x4F2 // beat the E4 rematch -> unlocks the Johto Isles
#define FLAG_E4_TIER3_CLEARED           0x4F3 // beat the E4 Tier 3 (endgame)
#define FLAG_0x4F4                      0x4F4
#define FLAG_0x4F5                      0x4F5
#define FLAG_0x4F6                      0x4F6
#define FLAG_0x4F7                      0x4F7
#define FLAG_0x4F8                      0x4F8
#define FLAG_0x4F9                      0x4F9
#define FLAG_0x4FA                      0x4FA
#define FLAG_0x4FB                      0x4FB
#define FLAG_0x4FC                      0x4FC
#define FLAG_0x4FD                      0x4FD
#define FLAG_0x4FE                      0x4FE
#define FLAG_0x4FF                      0x4FF

#define TRAINER_FLAGS_START      (FLAG_0x4FF + 1)
#define FLAG_BEAT_HOENN_FLANNERY    (TRAINER_FLAGS_START + TRAINER_HOENN_FLANNERY)
#define FLAG_BEAT_HOENN_WALLACE    (TRAINER_FLAGS_START + TRAINER_HOENN_WALLACE)
#define FLAG_BEAT_HOENN_ROXANNE    (TRAINER_FLAGS_START + TRAINER_HOENN_ROXANNE)
#define FLAG_BEAT_HOENN_BRAWLY    (TRAINER_FLAGS_START + TRAINER_HOENN_BRAWLY)
#define FLAG_BEAT_HOENN_TATE_LIZA    (TRAINER_FLAGS_START + TRAINER_HOENN_TATE_LIZA)
#define FLAG_BEAT_HOENN_NORMAN    (TRAINER_FLAGS_START + TRAINER_HOENN_NORMAN)
#define FLAG_BEAT_HOENN_WATTSON    (TRAINER_FLAGS_START + TRAINER_HOENN_WATTSON)
#define FLAG_BEAT_HOENN_WINONA    (TRAINER_FLAGS_START + TRAINER_HOENN_WINONA)
#define FLAG_BEAT_JOHTO_FALKNER    (TRAINER_FLAGS_START + TRAINER_JOHTO_FALKNER)
#define FLAG_BEAT_JOHTO_BUGSY    (TRAINER_FLAGS_START + TRAINER_JOHTO_BUGSY)
#define FLAG_BEAT_JOHTO_WHITNEY    (TRAINER_FLAGS_START + TRAINER_JOHTO_WHITNEY)
#define FLAG_BEAT_JOHTO_MORTY    (TRAINER_FLAGS_START + TRAINER_JOHTO_MORTY)
#define FLAG_BEAT_JOHTO_CHUCK    (TRAINER_FLAGS_START + TRAINER_JOHTO_CHUCK)
#define FLAG_BEAT_JOHTO_JASMINE    (TRAINER_FLAGS_START + TRAINER_JOHTO_JASMINE)
#define FLAG_BEAT_JOHTO_PRYCE    (TRAINER_FLAGS_START + TRAINER_JOHTO_PRYCE)
#define FLAG_BEAT_JOHTO_CLAIR    (TRAINER_FLAGS_START + TRAINER_JOHTO_CLAIR)
#define TRAINER_FLAGS_LEGACY_COUNT 768 // ids 0-767 keep their original flags at 0x500-0x7FF; higher ids use the extension block
#define TRAINER_FLAGS_END        (TRAINER_FLAGS_START + TRAINER_FLAGS_LEGACY_COUNT - 1) // 0x7FF

// SYSTEM FLAGS

#define SYS_FLAGS (TRAINER_FLAGS_END + 1) // 0x800

// Temporary system flags
#define FLAG_SYS_SAFARI_MODE                                        (SYS_FLAGS + 0x0)
#define FLAG_SYS_VS_SEEKER_CHARGING                                 (SYS_FLAGS + 0x1)
#define FLAG_SYS_CRUISE_MODE                                        (SYS_FLAGS + 0x2)
#define FLAG_SYS_WHITE_FLUTE_ACTIVE                                 (SYS_FLAGS + 0x3)
#define FLAG_SYS_BLACK_FLUTE_ACTIVE                                 (SYS_FLAGS + 0x4)
#define FLAG_SYS_USE_STRENGTH                                       (SYS_FLAGS + 0x5)
#define FLAG_SYS_FLASH_ACTIVE                                       (SYS_FLAGS + 0x6)
#define FLAG_SYS_SPECIAL_WILD_BATTLE                                (SYS_FLAGS + 0x7)

#define FLAG_SYS_QL_DEPARTED                                        (SYS_FLAGS + 0x8)
#define FLAG_0x809                                                  (SYS_FLAGS + 0x9)
#define FLAG_0x80A                                                  (SYS_FLAGS + 0xA)
#define FLAG_0x80B                                                  (SYS_FLAGS + 0xB)
#define FLAG_0x80C                                                  (SYS_FLAGS + 0xC)
#define FLAG_0x80D                                                  (SYS_FLAGS + 0xD)
#define FLAG_0x80E                                                  (SYS_FLAGS + 0xE)
#define FLAG_0x80F                                                  (SYS_FLAGS + 0xF)
#define FLAG_0x810                                                  (SYS_FLAGS + 0x10)
#define FLAG_0x811                                                  (SYS_FLAGS + 0x11)
#define FLAG_0x812                                                  (SYS_FLAGS + 0x12)
#define FLAG_0x813                                                  (SYS_FLAGS + 0x13)
#define FLAG_0x814                                                  (SYS_FLAGS + 0x14)
#define FLAG_0x815                                                  (SYS_FLAGS + 0x15)
#define FLAG_0x816                                                  (SYS_FLAGS + 0x16)
#define FLAG_0x817                                                  (SYS_FLAGS + 0x17)
#define FLAG_0x818                                                  (SYS_FLAGS + 0x18)
#define FLAG_0x819                                                  (SYS_FLAGS + 0x19)
#define FLAG_0x81A                                                  (SYS_FLAGS + 0x1A)
#define FLAG_0x81B                                                  (SYS_FLAGS + 0x1B)
#define FLAG_0x81C                                                  (SYS_FLAGS + 0x1C)
#define FLAG_0x81D                                                  (SYS_FLAGS + 0x1D)
#define FLAG_0x81E                                                  (SYS_FLAGS + 0x1E)
#define FLAG_0x81F                                                  (SYS_FLAGS + 0x1F)

// Permanent system flags
#define PERMA_SYS_FLAGS_START                                       (FLAG_0x81F + 1)

#define FLAG_BADGE01_GET                                            (SYS_FLAGS + 0x20)
#define FLAG_BADGE02_GET                                            (SYS_FLAGS + 0x21)
#define FLAG_BADGE03_GET                                            (SYS_FLAGS + 0x22)
#define FLAG_BADGE04_GET                                            (SYS_FLAGS + 0x23)
#define FLAG_BADGE05_GET                                            (SYS_FLAGS + 0x24)
#define FLAG_BADGE06_GET                                            (SYS_FLAGS + 0x25)
#define FLAG_BADGE07_GET                                            (SYS_FLAGS + 0x26)
#define FLAG_BADGE08_GET                                            (SYS_FLAGS + 0x27)
#define NUM_BADGES                                                  (1 + FLAG_BADGE08_GET - FLAG_BADGE01_GET)

#define FLAG_SYS_POKEMON_GET                                        (SYS_FLAGS + 0x28)
#define FLAG_SYS_POKEDEX_GET                                        (SYS_FLAGS + 0x29)
#define FLAG_0x82A                                                  (SYS_FLAGS + 0x2A)
#define FLAG_0x82B                                                  (SYS_FLAGS + 0x2B)
#define FLAG_SYS_GAME_CLEAR                                         (SYS_FLAGS + 0x2C)
#define FLAG_SYS_SET_TRAINER_CARD_PROFILE                           (SYS_FLAGS + 0x2D)
#define FLAG_0x82E                                                  (SYS_FLAGS + 0x2E)
#define FLAG_SYS_B_DASH                                             (SYS_FLAGS + 0x2F)
#define FLAG_SYS_ON_CYCLING_ROAD                                    (SYS_FLAGS + 0x30)
#define FLAG_0x831                                                  (SYS_FLAGS + 0x31)
#define FLAG_0x832                                                  (SYS_FLAGS + 0x32)
#define FLAG_0x833                                                  (SYS_FLAGS + 0x33)
#define FLAG_SYS_NOT_SOMEONES_PC                                    (SYS_FLAGS + 0x34)
#define FLAG_0x835                                                  (SYS_FLAGS + 0x35)
#define FLAG_0x836                                                  (SYS_FLAGS + 0x36)
#define FLAG_SYS_RESET_RTC_ENABLE                                   (SYS_FLAGS + 0x37)
#define FLAG_0x838                                                  (SYS_FLAGS + 0x38) // Set, never read
#define FLAG_SYS_MYSTERY_GIFT_ENABLED                               (SYS_FLAGS + 0x39)
#define FLAG_0x83A                                                  (SYS_FLAGS + 0x3A)
#define FLAG_SYS_RIBBON_GET                                         (SYS_FLAGS + 0x3B)
#define FLAG_SYS_SAW_HELP_SYSTEM_INTRO                              (SYS_FLAGS + 0x3C)
#define FLAG_0x83D                                                  (SYS_FLAGS + 0x3D)
#define FLAG_OPENED_START_MENU                                      (SYS_FLAGS + 0x3E)
#define FLAG_0x83F                                                  (SYS_FLAGS + 0x3F)
#define FLAG_SYS_NATIONAL_DEX                                       (SYS_FLAGS + 0x40)
#define FLAG_SYS_PC_STORAGE_DISABLED                                (SYS_FLAGS + 0x41)
#define FLAG_SYS_INFORMED_OF_LOCAL_WIRELESS_PLAYER                  (SYS_FLAGS + 0x42)
#define FLAG_SHOWN_BOX_WAS_FULL_MESSAGE                             (SYS_FLAGS + 0x43)
#define FLAG_SYS_CAN_LINK_WITH_RS                                   (SYS_FLAGS + 0x44)
#define FLAG_SYS_SEVII_MAP_123                                      (SYS_FLAGS + 0x45)
#define FLAG_SYS_SEVII_MAP_4567                                     (SYS_FLAGS + 0x46)
#define FLAG_SYS_GOT_BERRY_POUCH                                    (SYS_FLAGS + 0x47)
#define FLAG_SYS_DEOXYS_AWAKENED                                    (SYS_FLAGS + 0x48)
#define FLAG_SYS_UNLOCKED_TANOBY_RUINS                              (SYS_FLAGS + 0x49)
#define FLAG_ENABLE_SHIP_NAVEL_ROCK                                 (SYS_FLAGS + 0x4A)
#define FLAG_ENABLE_SHIP_BIRTH_ISLAND                               (SYS_FLAGS + 0x4B)

// World Map Flags
#define FLAG_WORLD_MAP_PALLET_TOWN                                  (SYS_FLAGS + 0x90)
#define FLAG_WORLD_MAP_VIRIDIAN_CITY                                (SYS_FLAGS + 0x91)
#define FLAG_WORLD_MAP_PEWTER_CITY                                  (SYS_FLAGS + 0x92)
#define FLAG_WORLD_MAP_CERULEAN_CITY                                (SYS_FLAGS + 0x93)
#define FLAG_WORLD_MAP_LAVENDER_TOWN                                (SYS_FLAGS + 0x94)
#define FLAG_WORLD_MAP_VERMILION_CITY                               (SYS_FLAGS + 0x95)
#define FLAG_WORLD_MAP_CELADON_CITY                                 (SYS_FLAGS + 0x96)
#define FLAG_WORLD_MAP_FUCHSIA_CITY                                 (SYS_FLAGS + 0x97)
#define FLAG_WORLD_MAP_CINNABAR_ISLAND                              (SYS_FLAGS + 0x98)
#define FLAG_WORLD_MAP_INDIGO_PLATEAU_EXTERIOR                      (SYS_FLAGS + 0x99)
#define FLAG_WORLD_MAP_SAFFRON_CITY                                 (SYS_FLAGS + 0x9A)
#define FLAG_WORLD_MAP_ONE_ISLAND                                   (SYS_FLAGS + 0x9B)
#define FLAG_WORLD_MAP_TWO_ISLAND                                   (SYS_FLAGS + 0x9C)
#define FLAG_WORLD_MAP_THREE_ISLAND                                 (SYS_FLAGS + 0x9D)
#define FLAG_WORLD_MAP_FOUR_ISLAND                                  (SYS_FLAGS + 0x9E)
#define FLAG_WORLD_MAP_FIVE_ISLAND                                  (SYS_FLAGS + 0x9F)
#define FLAG_WORLD_MAP_SEVEN_ISLAND                                 (SYS_FLAGS + 0xA0)
#define FLAG_WORLD_MAP_SIX_ISLAND                                   (SYS_FLAGS + 0xA1)
#define FLAG_WORLD_MAP_ROUTE4_POKEMON_CENTER_1F                     (SYS_FLAGS + 0xA2)
#define FLAG_WORLD_MAP_ROUTE10_POKEMON_CENTER_1F                    (SYS_FLAGS + 0xA3)
#define FLAG_WORLD_MAP_VIRIDIAN_FOREST                              (SYS_FLAGS + 0xA4)
#define FLAG_WORLD_MAP_MT_MOON_1F                                   (SYS_FLAGS + 0xA5)
#define FLAG_WORLD_MAP_SSANNE_EXTERIOR                              (SYS_FLAGS + 0xA6)
#define FLAG_WORLD_MAP_UNDERGROUND_PATH_NORTH_SOUTH_TUNNEL          (SYS_FLAGS + 0xA7)
#define FLAG_WORLD_MAP_UNDERGROUND_PATH_EAST_WEST_TUNNEL            (SYS_FLAGS + 0xA8)
#define FLAG_WORLD_MAP_DIGLETTS_CAVE_B1F                            (SYS_FLAGS + 0xA9)
#define FLAG_WORLD_MAP_VICTORY_ROAD_1F                              (SYS_FLAGS + 0xAA)
#define FLAG_WORLD_MAP_ROCKET_HIDEOUT_B1F                           (SYS_FLAGS + 0xAB)
#define FLAG_WORLD_MAP_SILPH_CO_1F                                  (SYS_FLAGS + 0xAC)
#define FLAG_WORLD_MAP_POKEMON_MANSION_1F                           (SYS_FLAGS + 0xAD)
#define FLAG_WORLD_MAP_SAFARI_ZONE_CENTER                           (SYS_FLAGS + 0xAE)
#define FLAG_WORLD_MAP_POKEMON_LEAGUE_LORELEIS_ROOM                 (SYS_FLAGS + 0xAF)
#define FLAG_WORLD_MAP_ROCK_TUNNEL_1F                               (SYS_FLAGS + 0xB0)
#define FLAG_WORLD_MAP_SEAFOAM_ISLANDS_1F                           (SYS_FLAGS + 0xB1)
#define FLAG_WORLD_MAP_POKEMON_TOWER_1F                             (SYS_FLAGS + 0xB2)
#define FLAG_WORLD_MAP_CERULEAN_CAVE_1F                             (SYS_FLAGS + 0xB3)
#define FLAG_WORLD_MAP_POWER_PLANT                                  (SYS_FLAGS + 0xB4)
#define FLAG_WORLD_MAP_NAVEL_ROCK_EXTERIOR                          (SYS_FLAGS + 0xB5)
#define FLAG_WORLD_MAP_MT_EMBER_EXTERIOR                            (SYS_FLAGS + 0xB6)
#define FLAG_WORLD_MAP_THREE_ISLAND_BERRY_FOREST                    (SYS_FLAGS + 0xB7)
#define FLAG_WORLD_MAP_FOUR_ISLAND_ICEFALL_CAVE_ENTRANCE            (SYS_FLAGS + 0xB8)
#define FLAG_WORLD_MAP_FIVE_ISLAND_ROCKET_WAREHOUSE                 (SYS_FLAGS + 0xB9)
#define FLAG_WORLD_MAP_TRAINER_TOWER_LOBBY                          (SYS_FLAGS + 0xBA)
#define FLAG_WORLD_MAP_SIX_ISLAND_DOTTED_HOLE_1F                    (SYS_FLAGS + 0xBB)
#define FLAG_WORLD_MAP_FIVE_ISLAND_LOST_CAVE_ENTRANCE               (SYS_FLAGS + 0xBC)
#define FLAG_WORLD_MAP_SIX_ISLAND_PATTERN_BUSH                      (SYS_FLAGS + 0xBD)
#define FLAG_WORLD_MAP_SIX_ISLAND_ALTERING_CAVE                     (SYS_FLAGS + 0xBE)
#define FLAG_WORLD_MAP_SEVEN_ISLAND_TANOBY_RUINS_MONEAN_CHAMBER     (SYS_FLAGS + 0xBF)
#define FLAG_WORLD_MAP_THREE_ISLAND_DUNSPARCE_TUNNEL                (SYS_FLAGS + 0xC0)
#define FLAG_WORLD_MAP_SEVEN_ISLAND_SEVAULT_CANYON_TANOBY_KEY       (SYS_FLAGS + 0xC1)
#define FLAG_WORLD_MAP_BIRTH_ISLAND_EXTERIOR                        (SYS_FLAGS + 0xC2)

#define FLAG_0x8C3                                                  (SYS_FLAGS + 0xC3)
#define FLAG_0x8C4                                                  (SYS_FLAGS + 0xC4)
#define FLAG_0x8C5                                                  (SYS_FLAGS + 0xC5)
#define FLAG_0x8C6                                                  (SYS_FLAGS + 0xC6)
#define FLAG_0x8C7                                                  (SYS_FLAGS + 0xC7)
#define FLAG_0x8C8                                                  (SYS_FLAGS + 0xC8)
#define FLAG_0x8C9                                                  (SYS_FLAGS + 0xC9)
#define FLAG_0x8CA                                                  (SYS_FLAGS + 0xCA)
#define FLAG_0x8CB                                                  (SYS_FLAGS + 0xCB)
#define FLAG_0x8CC                                                  (SYS_FLAGS + 0xCC)
#define FLAG_0x8CD                                                  (SYS_FLAGS + 0xCD)
#define FLAG_0x8CE                                                  (SYS_FLAGS + 0xCE)
#define FLAG_0x8CF                                                  (SYS_FLAGS + 0xCF)
#define FLAG_0x8D0                                                  (SYS_FLAGS + 0xD0)
#define FLAG_0x8D1                                                  (SYS_FLAGS + 0xD1)
#define FLAG_0x8D2                                                  (SYS_FLAGS + 0xD2)
#define FLAG_0x8D3                                                  (SYS_FLAGS + 0xD3)
#define FLAG_0x8D4                                                  (SYS_FLAGS + 0xD4)
#define FLAG_0x8D5                                                  (SYS_FLAGS + 0xD5)
#define FLAG_0x8D6                                                  (SYS_FLAGS + 0xD6)
#define FLAG_0x8D7                                                  (SYS_FLAGS + 0xD7)
#define FLAG_0x8D8                                                  (SYS_FLAGS + 0xD8)
#define FLAG_0x8D9                                                  (SYS_FLAGS + 0xD9)
#define FLAG_0x8DA                                                  (SYS_FLAGS + 0xDA)
#define FLAG_0x8DB                                                  (SYS_FLAGS + 0xDB)
#define FLAG_0x8DC                                                  (SYS_FLAGS + 0xDC)
#define FLAG_0x8DD                                                  (SYS_FLAGS + 0xDD)
#define FLAG_0x8DE                                                  (SYS_FLAGS + 0xDE)
#define FLAG_0x8DF                                                  (SYS_FLAGS + 0xDF)
#define FLAG_0x8E0                                                  (SYS_FLAGS + 0xE0)
#define FLAG_0x8E1                                                  (SYS_FLAGS + 0xE1)
#define FLAG_0x8E2                                                  (SYS_FLAGS + 0xE2)
#define FLAG_0x8E3                                                  (SYS_FLAGS + 0xE3)
#define FLAG_0x8E4                                                  (SYS_FLAGS + 0xE4)
#define FLAG_0x8E5                                                  (SYS_FLAGS + 0xE5)
#define FLAG_0x8E6                                                  (SYS_FLAGS + 0xE6)
#define FLAG_0x8E7                                                  (SYS_FLAGS + 0xE7)
#define FLAG_0x8E8                                                  (SYS_FLAGS + 0xE8)
#define FLAG_0x8E9                                                  (SYS_FLAGS + 0xE9)
#define FLAG_0x8EA                                                  (SYS_FLAGS + 0xEA)
#define FLAG_0x8EB                                                  (SYS_FLAGS + 0xEB)
#define FLAG_0x8EC                                                  (SYS_FLAGS + 0xEC)
#define FLAG_0x8ED                                                  (SYS_FLAGS + 0xED)
#define FLAG_0x8EE                                                  (SYS_FLAGS + 0xEE)
#define FLAG_0x8EF                                                  (SYS_FLAGS + 0xEF)
#define FLAG_0x8F0                                                  (SYS_FLAGS + 0xF0)
#define FLAG_0x8F1                                                  (SYS_FLAGS + 0xF1)
#define FLAG_0x8F2                                                  (SYS_FLAGS + 0xF2)
#define FLAG_0x8F3                                                  (SYS_FLAGS + 0xF3)
#define FLAG_0x8F4                                                  (SYS_FLAGS + 0xF4)
#define FLAG_0x8F5                                                  (SYS_FLAGS + 0xF5)
#define FLAG_0x8F6                                                  (SYS_FLAGS + 0xF6)
#define FLAG_0x8F7                                                  (SYS_FLAGS + 0xF7)
#define FLAG_0x8F8                                                  (SYS_FLAGS + 0xF8)
#define FLAG_0x8F9                                                  (SYS_FLAGS + 0xF9)
#define FLAG_0x8FA                                                  (SYS_FLAGS + 0xFA)
#define FLAG_0x8FB                                                  (SYS_FLAGS + 0xFB)
#define FLAG_0x8FC                                                  (SYS_FLAGS + 0xFC)
#define FLAG_0x8FD                                                  (SYS_FLAGS + 0xFD)
#define FLAG_0x8FE                                                  (SYS_FLAGS + 0xFE)
#define FLAG_0x8FF                                                  (SYS_FLAGS + 0xFF)

#define FLAGS_COUNT (FLAG_0x8FF + 1) // flags stored in SaveBlock1 (unchanged since v2.x)

// v3.0 EXTENDED FLAGS (stored in SaveBlock2.ext, not SaveBlock1). Existing flag numbers never move.
//   0x900-0x10FF  2048 general-purpose flags for Johto / Hoenn scripts
//   0x1100-0x14FF 1024 trainer-defeated flags for trainer ids 768-1791
#define FLAGS_EXT_START             0x900
#define FLAGS_EXT_GENERAL_COUNT     2048
#define FLAG_EXT_GENERAL(n)         (FLAGS_EXT_START + (n))               // n = 0..2047
#define FLAG_SEAM_LAYOUT_MIGRATED   FLAG_EXT_GENERAL(1690) // beta 65: save positions on Route 41 / Route 37 / Route 40 moved to the trimmed layouts (set on new game too)
#define FLAG_ROUTE28_CRYSTAL_MIGRATED FLAG_EXT_GENERAL(1780) // v3 crymap: Route 28 rebuilt to Crystal's 40x18 layout; saves standing on old Route 28 move once to the matching new tile (set on new game too)
#define FLAG_ROUTE38_39_CRYSTAL_MIGRATED FLAG_EXT_GENERAL(1864) // v3 crymap: Routes 38/39 rebuilt to Crystal (40x18 / 20x36); saves standing on the old maps continue once at the gate / farmhouse (set on new game too)
// v3-jint: item balls (Burned Tower, Slowpoke Well, Radio Tower 5F). FLAG_EXT_GENERAL(1865..1874).
#define FLAG_JITEM_BURNEDTOWER_1F_01                 FLAG_EXT_GENERAL(1865) // HpUp
#define FLAG_JITEM_BURNEDTOWER_1F_02                 FLAG_EXT_GENERAL(1866) // Ether
#define FLAG_JITEM_BURNEDTOWER_B1F_01                FLAG_EXT_GENERAL(1867) // UltraBall
#define FLAG_JITEM_BURNEDTOWER_B1F_02                FLAG_EXT_GENERAL(1868) // MaxEther
#define FLAG_JITEM_SLOWPOKEWELL_B1F_01               FLAG_EXT_GENERAL(1869) // SuperPotion
#define FLAG_JITEM_SLOWPOKEWELL_B1F_02               FLAG_EXT_GENERAL(1870) // SuperPotion
#define FLAG_JITEM_SLOWPOKEWELL_B1F_03               FLAG_EXT_GENERAL(1871) // GreatBall
#define FLAG_JITEM_SLOWPOKEWELL_B1F_04               FLAG_EXT_GENERAL(1872) // FullHeal
#define FLAG_JITEM_SLOWPOKEWELL_B2F_01               FLAG_EXT_GENERAL(1873) // KingsRock
#define FLAG_JITEM_GOLDENRODCITY_RADIOTOWER_5F_01    FLAG_EXT_GENERAL(1874) // UltraBall
#define FLAGS_EXT_GENERAL_END       (FLAGS_EXT_START + FLAGS_EXT_GENERAL_COUNT - 1) // 0x10FF
#define TRAINER_FLAGS_EXT_START     (FLAGS_EXT_GENERAL_END + 1)           // 0x1100
#define TRAINER_FLAGS_EXT_COUNT     1024
#define FLAGS_EXT_END               (TRAINER_FLAGS_EXT_START + TRAINER_FLAGS_EXT_COUNT - 1) // 0x14FF
#define NUM_EXT_FLAG_BYTES          ((FLAGS_EXT_END - FLAGS_EXT_START + 1) / 8)
// v3.0 Hoenn trainers: trainer ids 1792-2815 continue the defeated-flag range at 0x1500. These 1024 flags live in the
// formerly reserved tail of SaveExtension (ext.trainerFlags2, 128 bytes), so no save offset or size changes.
#define TRAINER_FLAGS_EXT2_START    (FLAGS_EXT_END + 1)                   // 0x1500
#define TRAINER_FLAGS_EXT2_COUNT    1024
#define FLAGS_EXT2_END              (TRAINER_FLAGS_EXT2_START + TRAINER_FLAGS_EXT2_COUNT - 1) // 0x18FF


// v3.0 Johto core (branch v3-johto-core). Reserved block: FLAG_EXT_GENERAL(0) .. FLAG_EXT_GENERAL(63).
// The 8 Johto badges, in HnS gym order. Gym ORDER IS FREE; the number of these flags set is the "Johto badge count".
#define FLAG_BADGE_JOHTO_ZEPHYR     FLAG_EXT_GENERAL(0)  // Falkner, Violet
#define FLAG_BADGE_JOHTO_HIVE       FLAG_EXT_GENERAL(1)  // Bugsy, Azalea
#define FLAG_BADGE_JOHTO_PLAIN      FLAG_EXT_GENERAL(2)  // Whitney, Goldenrod
#define FLAG_BADGE_JOHTO_FOG        FLAG_EXT_GENERAL(3)  // Morty, Ecruteak
#define FLAG_BADGE_JOHTO_STORM      FLAG_EXT_GENERAL(4)  // Chuck, Cianwood
#define FLAG_BADGE_JOHTO_MINERAL    FLAG_EXT_GENERAL(5)  // Jasmine, Olivine
#define FLAG_BADGE_JOHTO_GLACIER    FLAG_EXT_GENERAL(6)  // Pryce, Mahogany
#define FLAG_BADGE_JOHTO_RISING     FLAG_EXT_GENERAL(7)  // Clair, Blackthorn
#define FLAG_BADGE_JOHTO_FIRST      FLAG_BADGE_JOHTO_ZEPHYR
#define FLAG_BADGE_JOHTO_LAST       FLAG_BADGE_JOHTO_RISING
#define NUM_JOHTO_BADGES            8
// Leader TM already given (so a rematch never repeats it)
#define FLAG_JOHTO_GOT_TM_ZEPHYR    FLAG_EXT_GENERAL(8)
#define FLAG_JOHTO_GOT_TM_HIVE      FLAG_EXT_GENERAL(9)
#define FLAG_JOHTO_GOT_TM_PLAIN     FLAG_EXT_GENERAL(10)
#define FLAG_JOHTO_GOT_TM_FOG       FLAG_EXT_GENERAL(11)
#define FLAG_JOHTO_GOT_TM_STORM     FLAG_EXT_GENERAL(12)
#define FLAG_JOHTO_GOT_TM_MINERAL   FLAG_EXT_GENERAL(13)
#define FLAG_JOHTO_GOT_TM_GLACIER   FLAG_EXT_GENERAL(14)
#define FLAG_JOHTO_GOT_TM_RISING    FLAG_EXT_GENERAL(15)
// Goldenrod Dept Store / Cianwood Pharmacy bookkeeping (spare: 16-31)

// v3.0 Johto Rocket arc (branch v3-rocket). Takes FLAG_EXT_GENERAL(16..27). Story state lives in VAR_ROCKET_ARC.
#define FLAG_ROCKET_LANCE_REFUSED       FLAG_EXT_GENERAL(16) // told Lance "no" at Lake of Rage (he asks again)
#define FLAG_HIDE_LAKE_RAGE_LANCE       FLAG_EXT_GENERAL(17) // Lance at the lake (set by the map's OnTransition unless the state needs him)
#define FLAG_HIDE_LAKE_RAGE_GIOVANNI    FLAG_EXT_GENERAL(18) // "old man" (Giovanni in disguise) at the lake
#define FLAG_HIDE_LAKE_RAGE_GYARADOS    FLAG_EXT_GENERAL(19) // the red Gyarados, set once beaten
#define FLAG_HIDE_MAHOGANY_SHOP_LANCE   FLAG_EXT_GENERAL(20) // Lance / Ariana in the Mahogany shop scene
#define FLAG_HIDE_MAHOGANY_SHOP_ARIANA  FLAG_EXT_GENERAL(21)
#define FLAG_HIDE_RADIO_TOWER_ROCKETS   FLAG_EXT_GENERAL(22) // every takeover object in the Radio Tower (grunts, fake director, Archer, Ariana)
#define FLAG_HIDE_RADIO_TOWER_GIOVANNI  FLAG_EXT_GENERAL(23)
#define FLAG_HIDE_RADIO_TOWER_DIRECTOR  FLAG_EXT_GENERAL(24) // the real Director (visible after Rocket disbands)
#define FLAG_GOT_WHIRL_PADDLE           FLAG_EXT_GENERAL(25)
#define FLAG_GOT_RADIO_TOWER_CARD_KEY   FLAG_EXT_GENERAL(26)
#define FLAG_HIDE_MAHOGANY_SHOP_GUARD   FLAG_EXT_GENERAL(27) // guard in front of the sealed hideout stairs (shown once VAR_ROCKET_ARC >= 3)

// v3.0 region link (branch v3-region-link). Reserved block: FLAG_EXT_GENERAL(128) .. FLAG_EXT_GENERAL(191), VAR_EXT(96..127).
#define FLAG_GOT_JOHTO_TICKET       FLAG_EXT_GENERAL(128) // Celio gave the JOHTO TICKET (S.S. AQUA, Vermilion <-> Olivine)
#define FLAG_GOT_HOENN_TICKET       FLAG_EXT_GENERAL(129) // EventScript_GiveHoennTicket ran (E4 round 2 hook)
#define FLAG_CERULEAN_CAVE_UNSEALED FLAG_EXT_GENERAL(130) // the CERULEAN KEY opened (or an older save was auto-granted) the sealed CERULEAN CAVE door

// v3.0 UI (branch v3-ui). Reserved block: FLAG_EXT_GENERAL(64) .. FLAG_EXT_GENERAL(127), VAR_EXT(64) .. VAR_EXT(95).
//   64..71   the 8 Hoenn badges (placeholders until the Hoenn gyms land), Emerald order
//   72..119  rematch-tier "beaten" flags: 3 regions x 16 (8 leaders x 2 tiers). Layout below.
//   120..125 spare
//   126..127 PLACEHOLDER region tickets (only used if nobody else defines them, see region_tickets below)
#define FLAG_BADGE_HOENN_STONE      FLAG_EXT_GENERAL(64)  // Roxanne, Rustboro
#define FLAG_BADGE_HOENN_KNUCKLE    FLAG_EXT_GENERAL(65)  // Brawly, Dewford
#define FLAG_BADGE_HOENN_DYNAMO     FLAG_EXT_GENERAL(66)  // Wattson, Mauville
#define FLAG_BADGE_HOENN_HEAT       FLAG_EXT_GENERAL(67)  // Flannery, Lavaridge
#define FLAG_BADGE_HOENN_BALANCE    FLAG_EXT_GENERAL(68)  // Norman, Petalburg
#define FLAG_BADGE_HOENN_FEATHER    FLAG_EXT_GENERAL(69)  // Winona, Fortree
#define FLAG_BADGE_HOENN_MIND       FLAG_EXT_GENERAL(70)  // Tate & Liza, Mossdeep
#define FLAG_BADGE_HOENN_RAIN       FLAG_EXT_GENERAL(71)  // Wallace, Sootopolis
#define FLAG_BADGE_HOENN_FIRST      FLAG_BADGE_HOENN_STONE
#define FLAG_BADGE_HOENN_LAST       FLAG_BADGE_HOENN_RAIN
#define NUM_HOENN_BADGES            8

// Rematch tiers. A leader has two rematch tiers beyond the first fight: Gen 1-2 (1 pip on the trainer card) and
// Gen 1-3 (2 pips). The tier-team code sets these when the player WINS that tier's team. Index n = badge slot 0..7
// in the same order as the badge flags of that region (Kanto: FLAG_BADGE01..08_GET; Johto: FLAG_BADGE_JOHTO_*;
// Hoenn: FLAG_BADGE_HOENN_*).
#define TIER_REGION_KANTO           0
#define TIER_REGION_JOHTO           1
#define TIER_REGION_HOENN           2
#define NUM_TIER_REGIONS            3
#define FLAG_TIER_BASE              FLAG_EXT_GENERAL(72)
#define FLAG_TIER_G12(region, n)    (FLAG_TIER_BASE + (region) * 16 + (n))       // Gen 1-2 tier beaten
#define FLAG_TIER_G123(region, n)   (FLAG_TIER_BASE + (region) * 16 + 8 + (n))   // Gen 1-3 tier beaten
// Named versions for scripts (badge slot order). Kanto slot 5 = Koga/Janine, slot 8 = Giovanni/Blue.
#define FLAG_TIER_KANTO_1_G12       FLAG_EXT_GENERAL(72)   // Brock
#define FLAG_TIER_KANTO_2_G12       FLAG_EXT_GENERAL(73)   // Misty
#define FLAG_TIER_KANTO_3_G12       FLAG_EXT_GENERAL(74)   // Lt. Surge
#define FLAG_TIER_KANTO_4_G12       FLAG_EXT_GENERAL(75)   // Erika
#define FLAG_TIER_KANTO_5_G12       FLAG_EXT_GENERAL(76)   // Janine
#define FLAG_TIER_KANTO_6_G12       FLAG_EXT_GENERAL(77)   // Sabrina
#define FLAG_TIER_KANTO_7_G12       FLAG_EXT_GENERAL(78)   // Blaine
#define FLAG_TIER_KANTO_8_G12       FLAG_EXT_GENERAL(79)   // Blue
#define FLAG_TIER_KANTO_1_G123      FLAG_EXT_GENERAL(80)
#define FLAG_TIER_KANTO_2_G123      FLAG_EXT_GENERAL(81)
#define FLAG_TIER_KANTO_3_G123      FLAG_EXT_GENERAL(82)
#define FLAG_TIER_KANTO_4_G123      FLAG_EXT_GENERAL(83)
#define FLAG_TIER_KANTO_5_G123      FLAG_EXT_GENERAL(84)
#define FLAG_TIER_KANTO_6_G123      FLAG_EXT_GENERAL(85)
#define FLAG_TIER_KANTO_7_G123      FLAG_EXT_GENERAL(86)
#define FLAG_TIER_KANTO_8_G123      FLAG_EXT_GENERAL(87)
#define FLAG_TIER_JOHTO_1_G12       FLAG_EXT_GENERAL(88)   // Falkner
#define FLAG_TIER_JOHTO_2_G12       FLAG_EXT_GENERAL(89)   // Bugsy
#define FLAG_TIER_JOHTO_3_G12       FLAG_EXT_GENERAL(90)   // Whitney
#define FLAG_TIER_JOHTO_4_G12       FLAG_EXT_GENERAL(91)   // Morty
#define FLAG_TIER_JOHTO_5_G12       FLAG_EXT_GENERAL(92)   // Chuck
#define FLAG_TIER_JOHTO_6_G12       FLAG_EXT_GENERAL(93)   // Jasmine
#define FLAG_TIER_JOHTO_7_G12       FLAG_EXT_GENERAL(94)   // Pryce
#define FLAG_TIER_JOHTO_8_G12       FLAG_EXT_GENERAL(95)   // Clair
#define FLAG_TIER_JOHTO_1_G123      FLAG_EXT_GENERAL(96)
#define FLAG_TIER_JOHTO_2_G123      FLAG_EXT_GENERAL(97)
#define FLAG_TIER_JOHTO_3_G123      FLAG_EXT_GENERAL(98)
#define FLAG_TIER_JOHTO_4_G123      FLAG_EXT_GENERAL(99)
#define FLAG_TIER_JOHTO_5_G123      FLAG_EXT_GENERAL(100)
#define FLAG_TIER_JOHTO_6_G123      FLAG_EXT_GENERAL(101)
#define FLAG_TIER_JOHTO_7_G123      FLAG_EXT_GENERAL(102)
#define FLAG_TIER_JOHTO_8_G123      FLAG_EXT_GENERAL(103)
#define FLAG_TIER_HOENN_1_G12       FLAG_EXT_GENERAL(104)  // Roxanne
#define FLAG_TIER_HOENN_2_G12       FLAG_EXT_GENERAL(105)  // Brawly
#define FLAG_TIER_HOENN_3_G12       FLAG_EXT_GENERAL(106)  // Wattson
#define FLAG_TIER_HOENN_4_G12       FLAG_EXT_GENERAL(107)  // Flannery
#define FLAG_TIER_HOENN_5_G12       FLAG_EXT_GENERAL(108)  // Norman
#define FLAG_TIER_HOENN_6_G12       FLAG_EXT_GENERAL(109)  // Winona
#define FLAG_TIER_HOENN_7_G12       FLAG_EXT_GENERAL(110)  // Tate & Liza
#define FLAG_TIER_HOENN_8_G12       FLAG_EXT_GENERAL(111)  // Wallace
#define FLAG_TIER_HOENN_1_G123      FLAG_EXT_GENERAL(112)
#define FLAG_TIER_HOENN_2_G123      FLAG_EXT_GENERAL(113)
#define FLAG_TIER_HOENN_3_G123      FLAG_EXT_GENERAL(114)
#define FLAG_TIER_HOENN_4_G123      FLAG_EXT_GENERAL(115)
#define FLAG_TIER_HOENN_5_G123      FLAG_EXT_GENERAL(116)
#define FLAG_TIER_HOENN_6_G123      FLAG_EXT_GENERAL(117)
#define FLAG_TIER_HOENN_7_G123      FLAG_EXT_GENERAL(118)
#define FLAG_TIER_HOENN_8_G123      FLAG_EXT_GENERAL(119)

// v3.0 E4 round 2 + rematch infrastructure (branch v3-e4-round2). Uses FLAG_EXT_GENERAL(180..189) of the region-link block.
#define FLAG_E4_ROUND2_CLEARED      FLAG_EXT_GENERAL(180) // beat Lance at Indigo Plateau (E4 round 2). Gates the Gen 1-3 (round 3) rematches and the Hoenn level-cap branch; gives the Hoenn Ticket
#define FLAG_HIDE_FUCHSIA_KOGA   FLAG_EXT_GENERAL(181) // set from game clear on: Koga has left the Fuchsia Gym (he joins the E4 in round 2); Janine takes his place
#define FLAG_HIDE_TOWER_AGATHA      FLAG_EXT_GENERAL(182) // Agatha at the Pokemon Tower summit (rematch): shown from E4 round 2 on
#define FLAG_HIDE_SILVER_RED        FLAG_EXT_GENERAL(183) // Red at the Mt. Silver summit: shown once E4 round 2 is cleared

// v3.0 Safari Zones + Ranger Pass (branch v3-johto-safari). Uses FLAG_EXT_GENERAL(912)..(975) only.
#define FLAG_RANGER_STAMP_KANTO     FLAG_EXT_GENERAL(912) // Kanto Warden beaten: the RANGER PASS carries the Kanto stamp (Fuchsia gate offers FREE ROAM)
#define FLAG_RANGER_STAMP_JOHTO     FLAG_EXT_GENERAL(913) // Johto stamp on the RANGER PASS: found in the Embedded Tower (Route 47) after Baoba's promo; the Johto gate then offers FREE ROAM
#define FLAG_JOHTO_STAMP_HIDDEN     FLAG_EXT_GENERAL(1695) // Baoba has told you the JOHTO STAMP is hidden in the Embedded Tower (shows the ball there)
#define FLAG_HIDE_JOHTO_STAMP_BALL  FLAG_EXT_GENERAL(1696) // hides the JOHTO STAMP ball in the Embedded Tower; EmbeddedTower's OnTransition clears it once Baoba has spoken, picking the ball up sets it
// v3 scene restores (sceneA): FLAG_EXT_GENERAL(1710)..(1729) are ours
#define FLAG_HIDE_MAHOGANY_MERCHANT    FLAG_EXT_GENERAL(1710) // RAGECANDYBAR merchant gone (set on entering Mahogany once the Rocket hideout is cleared)
#define FLAG_MAHOGANY_MERCHANT_MET     FLAG_EXT_GENERAL(1711) // the merchant has already stopped the player once (the walk-by trigger is one-time)
#define FLAG_WHITNEY_CRYING            FLAG_EXT_GENERAL(1712) // Whitney was beaten and is crying; talk to her again to get the badge
#define FLAG_HIDE_LAKE_LOIS_PRE        FLAG_EXT_GENERAL(1713) // Lake of Rage: LOIS before the red GYARADOS is gone (set by OnTransition once VAR_ROCKET_ARC >= 1)
#define FLAG_HIDE_LAKE_LOIS_POST       FLAG_EXT_GENERAL(1714) // Lake of Rage: LOIS after the red GYARADOS is gone ("what happened to the red GYARADOS?")
#define FLAG_RANGER_STAMP_HOENN     FLAG_EXT_GENERAL(914) // Hoenn stamp (flag only for now; the Hoenn safari comes later)

// Region tickets. The region-link agent (branch v3-region-link) owns these; the placeholders below are used only if
// that branch has not defined them yet. REMOVE the placeholders when region-link merges.
#ifndef FLAG_GOT_JOHTO_TICKET
#define FLAG_GOT_JOHTO_TICKET       FLAG_EXT_GENERAL(126)  // PLACEHOLDER (v3-ui)
#endif
#ifndef FLAG_GOT_HOENN_TICKET
#define FLAG_GOT_HOENN_TICKET       FLAG_EXT_GENERAL(127)  // PLACEHOLDER (v3-ui)
#endif

// Defeated-flag id for any trainer id (C only). Ids 0-767 keep the original range.
#define TRAINER_FLAG_ID(trainerId)  ((trainerId) < TRAINER_FLAGS_LEGACY_COUNT ? \
                                     TRAINER_FLAGS_START + (trainerId) : \
                                     TRAINER_FLAGS_EXT_START + (trainerId) - TRAINER_FLAGS_LEGACY_COUNT) // ids 1792+ land at 0x1500+ (ext2)

// v3.0 babies + canon gifts (branch v3-babies). Uses FLAG_EXT_GENERAL(40) .. FLAG_EXT_GENERAL(47) of the Johto core block.
#define FLAG_JOHTO_GOT_TYROGUE      FLAG_EXT_GENERAL(40)  // Karate King Kiyo, Mt. Mortar B1F
#define FLAG_JOHTO_GOT_EEVEE        FLAG_EXT_GENERAL(41)  // Bill, Goldenrod
#define FLAG_JOHTO_SUDOWOODO_GONE   FLAG_EXT_GENERAL(42)  // Route 36 tree fought (hides the object)
#define FLAG_JOHTO_GOT_WATERING_CAN FLAG_EXT_GENERAL(43)  // Goldenrod flower shop gives the SQUIRTBOTTLE (Squirtbottle)
#define FLAG_JOHTO_GOT_TOGEPI_EGG   FLAG_EXT_GENERAL(44)  // Route 34 Day-Care Man gives a TOGEPI EGG (v3-dialog)

// v3.0 Johto legendaries (branch v3-legends). Uses FLAG_EXT_GENERAL(48) .. FLAG_EXT_GENERAL(63) of the Johto core block.
// The "league cleared" gate itself is FLAG_LEGENDS_JOHTO_LEAGUE_CLEARED in constants/legends.h.
#define FLAG_LEGENDS_FOUGHT_HOOH         FLAG_EXT_GENERAL(48)  // Ho-Oh defeated or caught (it never returns); fleeing leaves it
#define FLAG_LEGENDS_FOUGHT_LUGIA        FLAG_EXT_GENERAL(49)  // Lugia defeated or caught
#define FLAG_LEGENDS_HIDE_HOOH           FLAG_EXT_GENERAL(50)  // hides the Ho-Oh object (Tin Tower Roof); the map script clears it when allowed
#define FLAG_LEGENDS_HIDE_LUGIA          FLAG_EXT_GENERAL(51)  // hides the Lugia object (Whirl Islands chamber)
#define FLAG_LEGENDS_HIDE_CELEBI         FLAG_EXT_GENERAL(52)  // hides the Celebi object (Ilex Forest shrine)
#define FLAG_LEGENDS_GOT_GS_BALL         FLAG_EXT_GENERAL(53)  // Goldenrod Pokecenter gave the GS BALL
#define FLAG_LEGENDS_GOT_RAINBOW_WING    FLAG_EXT_GENERAL(54)  // Tin Tower 1F sage gave the RAINBOW WING
#define FLAG_LEGENDS_GOT_SILVER_WING     FLAG_EXT_GENERAL(55)  // Pewter old man gave the SILVER WING
#define FLAG_LEGENDS_CELEBI_DONE         FLAG_EXT_GENERAL(56)  // Celebi caught or defeated: GS BALL event finished
// (57..63 spare)

// v3.0 Johto cast (branch v3-johto-cast). Uses FLAG_EXT_GENERAL(28) .. FLAG_EXT_GENERAL(39) of the Johto core block.
#define FLAG_CAST_GOLD_MET          FLAG_EXT_GENERAL(28)  // beaten Gold at least once (v3-gold: he has left New Bark = hide flag there, and he stands in the Mt. Silver Pokemon Center)
#define FLAG_CAST_SILVER_MET        FLAG_EXT_GENERAL(29)  // beaten Silver at least once
#define FLAG_CAST_ELM_MET           FLAG_EXT_GENERAL(30)  // beaten Prof. Elm at least once
#define FLAG_CAST_GOLD_COOLDOWN     FLAG_EXT_GENERAL(31)  // unused since v3-gold (Gold has no cooldown any more); id kept, do not reuse
#define FLAG_CAST_SILVER_COOLDOWN   FLAG_EXT_GENERAL(32)
#define FLAG_CAST_ELM_COOLDOWN      FLAG_EXT_GENERAL(33)
#define FLAG_CAST_GOLD_SILVER_HIDE  FLAG_EXT_GENERAL(34)  // v3-gold: hides Gold in the Mt. Silver Pokemon Center (MtSilver_PokemonCenter_OnTransition sets it until FLAG_CAST_GOLD_MET)
#define FLAG_CAST_GOLD_SILVER_MET   FLAG_EXT_GENERAL(35)  // v3-gold: has talked to Gold at Mt. Silver and accepted a rematch (first-time vs later lines)

// Special Flags (Stored in EWRAM (sSpecialFlags, not in the SaveBlock)
#define SPECIAL_FLAGS_START           0x4000
#define FLAG_DONT_SHOW_MAP_NAME_POPUP (SPECIAL_FLAGS_START + 0x0)
#define FLAG_DONT_TRANSITION_MUSIC    (SPECIAL_FLAGS_START + 0x1)
// FLAG_SPECIAL_FLAG_0x4002 - 0x407F also exist and are unused
#define SPECIAL_FLAGS_END             (SPECIAL_FLAGS_START + 0x7F)

#define FLAG_JOHTO_GOT_SHUCKLE      FLAG_EXT_GENERAL(1790) // Cianwood Mania's house: he left his SHUCKLE with you (pcnpc)
#define FLAG_JOHTO_MANIA_DONE       FLAG_EXT_GENERAL(1791) // Mania told you to keep the SHUCKLE (simplified: no return/OT check)

// ---- v3-johto-items flags (FLAG_EXT_GENERAL 384..767) BEGIN ----
#define FLAG_JITEM_VIOLETCITY_01                     FLAG_EXT_GENERAL(384)
#define FLAG_JITEM_VIOLETCITY_02                     FLAG_EXT_GENERAL(385)
#define FLAG_JITEM_VIOLETCITY_03                     FLAG_EXT_GENERAL(386)
#define FLAG_JITEM_VIOLETCITY_T1                     FLAG_EXT_GENERAL(387)
#define FLAG_JITEM_VIOLETCITY_04                     FLAG_EXT_GENERAL(740)
#define FLAG_JHID_MTSILVER_OUTSIDE_01                FLAG_EXT_GENERAL(623)
#define FLAG_JITEM_ROUTE46_01                        FLAG_EXT_GENERAL(622)
#define FLAG_JITEM_LAKEOFRAGE_01                     FLAG_EXT_GENERAL(621)
#define FLAG_JITEM_NATIONALPARK_NORMAL_03            FLAG_EXT_GENERAL(620)
#define FLAG_JHID_AZALEATOWN_01                      FLAG_EXT_GENERAL(388)
#define FLAG_JITEM_AZALEATOWN_T1                     FLAG_EXT_GENERAL(389)
#define FLAG_JITEM_ECRUTEAKCITY_01                   FLAG_EXT_GENERAL(390)
#define FLAG_JHID_ECRUTEAKCITY_01                    FLAG_EXT_GENERAL(391)
#define FLAG_JHID_CIANWOODCITY_01                    FLAG_EXT_GENERAL(392)
#define FLAG_JHID_CIANWOODCITY_02                    FLAG_EXT_GENERAL(393)
#define FLAG_JITEM_ROUTE26_01                        FLAG_EXT_GENERAL(394)
#define FLAG_JITEM_ROUTE26_T1                        FLAG_EXT_GENERAL(395)
#define FLAG_JITEM_ROUTE27_01                        FLAG_EXT_GENERAL(396)
#define FLAG_JITEM_ROUTE27_02                        FLAG_EXT_GENERAL(397)
#define FLAG_JITEM_ROUTE27_03                        FLAG_EXT_GENERAL(398)
#define FLAG_JITEM_ROUTE27_04                        FLAG_EXT_GENERAL(399)
#define FLAG_JHID_ROUTE28_01                         FLAG_EXT_GENERAL(400)
#define FLAG_JITEM_ROUTE29_01                        FLAG_EXT_GENERAL(401)
#define FLAG_JITEM_ROUTE29_T1                        FLAG_EXT_GENERAL(402)
#define FLAG_JITEM_ROUTE30_01                        FLAG_EXT_GENERAL(403)
#define FLAG_JHID_ROUTE30_01                         FLAG_EXT_GENERAL(404)
#define FLAG_JITEM_ROUTE30_T1                        FLAG_EXT_GENERAL(405)
#define FLAG_JITEM_ROUTE30_T2                        FLAG_EXT_GENERAL(406)
#define FLAG_JITEM_ROUTE31_01                        FLAG_EXT_GENERAL(407)
#define FLAG_JITEM_ROUTE31_02                        FLAG_EXT_GENERAL(408)
#define FLAG_JITEM_ROUTE31_T1                        FLAG_EXT_GENERAL(409)
#define FLAG_JITEM_ROUTE32_01                        FLAG_EXT_GENERAL(410)
#define FLAG_JITEM_ROUTE32_02                        FLAG_EXT_GENERAL(411)
#define FLAG_JITEM_ROUTE32_03                        FLAG_EXT_GENERAL(412)
#define FLAG_JITEM_ROUTE32_04                        FLAG_EXT_GENERAL(413)
#define FLAG_JITEM_ROUTE32_05                        FLAG_EXT_GENERAL(414)
#define FLAG_JHID_ROUTE32_01                         FLAG_EXT_GENERAL(415)
#define FLAG_JHID_ROUTE32_02                         FLAG_EXT_GENERAL(416)
#define FLAG_JITEM_ROUTE33_T1                        FLAG_EXT_GENERAL(417)
#define FLAG_JITEM_ROUTE34_01                        FLAG_EXT_GENERAL(418)
#define FLAG_JITEM_ROUTE34_02                        FLAG_EXT_GENERAL(419)
#define FLAG_JITEM_ROUTE34_03                        FLAG_EXT_GENERAL(420)
#define FLAG_JHID_ROUTE34_01                         FLAG_EXT_GENERAL(421)
#define FLAG_JHID_ROUTE34_02                         FLAG_EXT_GENERAL(422)
#define FLAG_JITEM_ROUTE35_01                        FLAG_EXT_GENERAL(423)
#define FLAG_JITEM_ROUTE35_02                        FLAG_EXT_GENERAL(424)
#define FLAG_JITEM_ROUTE35_03                        FLAG_EXT_GENERAL(425)
#define FLAG_JITEM_ROUTE35_T1                        FLAG_EXT_GENERAL(426)
#define FLAG_JITEM_ROUTE36_T1                        FLAG_EXT_GENERAL(427)
#define FLAG_JHID_ROUTE37_01                         FLAG_EXT_GENERAL(428)
#define FLAG_JITEM_ROUTE37_T1                        FLAG_EXT_GENERAL(429)
#define FLAG_JITEM_ROUTE38_01                        FLAG_EXT_GENERAL(430)
#define FLAG_JITEM_ROUTE38_T1                        FLAG_EXT_GENERAL(431)
#define FLAG_JITEM_ROUTE39_01                        FLAG_EXT_GENERAL(432)
#define FLAG_JITEM_ROUTE39_02                        FLAG_EXT_GENERAL(433)
#define FLAG_JHID_ROUTE39_01                         FLAG_EXT_GENERAL(434)
#define FLAG_JITEM_ROUTE39_T1                        FLAG_EXT_GENERAL(435)
#define FLAG_JHID_ROUTE40_01                         FLAG_EXT_GENERAL(436)
#define FLAG_JHID_ROUTE41_01                         FLAG_EXT_GENERAL(437)
#define FLAG_JITEM_ROUTE42_01                        FLAG_EXT_GENERAL(438)
#define FLAG_JITEM_ROUTE42_02                        FLAG_EXT_GENERAL(439)
#define FLAG_JHID_ROUTE42_01                         FLAG_EXT_GENERAL(440)
#define FLAG_JITEM_ROUTE42_T1                        FLAG_EXT_GENERAL(441)
#define FLAG_JITEM_ROUTE43_01                        FLAG_EXT_GENERAL(442)
#define FLAG_JITEM_ROUTE43_T1                        FLAG_EXT_GENERAL(443)
#define FLAG_JITEM_ROUTE43_T2                        FLAG_EXT_GENERAL(444)
#define FLAG_JITEM_ROUTE44_01                        FLAG_EXT_GENERAL(445)
#define FLAG_JITEM_ROUTE44_02                        FLAG_EXT_GENERAL(446)
#define FLAG_JITEM_ROUTE44_03                        FLAG_EXT_GENERAL(447)
#define FLAG_JHID_ROUTE44_01                         FLAG_EXT_GENERAL(448)
#define FLAG_JITEM_ROUTE44_T1                        FLAG_EXT_GENERAL(449)
#define FLAG_JITEM_ROUTE45_01                        FLAG_EXT_GENERAL(450)
#define FLAG_JITEM_ROUTE45_02                        FLAG_EXT_GENERAL(451)
#define FLAG_JITEM_ROUTE45_03                        FLAG_EXT_GENERAL(452)
#define FLAG_JITEM_ROUTE45_04                        FLAG_EXT_GENERAL(453)
#define FLAG_JHID_ROUTE45_01                         FLAG_EXT_GENERAL(454)
#define FLAG_JITEM_ROUTE45_T1                        FLAG_EXT_GENERAL(455)
#define FLAG_JITEM_ROUTE46_T1                        FLAG_EXT_GENERAL(456)
#define FLAG_JITEM_ROUTE47_01                        FLAG_EXT_GENERAL(457)
#define FLAG_JITEM_ROUTE47_02                        FLAG_EXT_GENERAL(458)
#define FLAG_JITEM_ROUTE47_03                        FLAG_EXT_GENERAL(459)
#define FLAG_JITEM_ROUTE47_04                        FLAG_EXT_GENERAL(460)
#define FLAG_JITEM_ROUTE47_05                        FLAG_EXT_GENERAL(461)
#define FLAG_JITEM_ROUTE47_T1                        FLAG_EXT_GENERAL(462)
#define FLAG_JITEM_BELLCHIMETRAIL_01                 FLAG_EXT_GENERAL(463)
#define FLAG_JITEM_DARKCAVE_NORTHSIDE_01             FLAG_EXT_GENERAL(464)
#define FLAG_JITEM_DARKCAVE_NORTHSIDE_02             FLAG_EXT_GENERAL(465)
#define FLAG_JITEM_DARKCAVE_NORTHSIDE_03             FLAG_EXT_GENERAL(466)
#define FLAG_JHID_DARKCAVE_NORTHSIDE_01              FLAG_EXT_GENERAL(467)
#define FLAG_JITEM_DARKCAVE_SOUTHSIDE_01             FLAG_EXT_GENERAL(468)
#define FLAG_JITEM_DARKCAVE_SOUTHSIDE_02             FLAG_EXT_GENERAL(469)
#define FLAG_JITEM_DARKCAVE_SOUTHSIDE_03             FLAG_EXT_GENERAL(470)
#define FLAG_JITEM_GOLDENRODCITY_DEPARTMENTSTOREBASEMENT_01 FLAG_EXT_GENERAL(471)
#define FLAG_JITEM_GOLDENRODCITY_DEPARTMENTSTOREBASEMENT_02 FLAG_EXT_GENERAL(472)
#define FLAG_JITEM_GOLDENRODCITY_DEPARTMENTSTOREBASEMENT_03 FLAG_EXT_GENERAL(473)
#define FLAG_JITEM_GOLDENRODCITY_DEPARTMENTSTOREBASEMENT_04 FLAG_EXT_GENERAL(474)
#define FLAG_JITEM_GOLDENRODCITY_UNDERGROUNDSTORAGE_01 FLAG_EXT_GENERAL(475)
#define FLAG_JITEM_GOLDENRODCITY_UNDERGROUNDSTORAGE_02 FLAG_EXT_GENERAL(476)
#define FLAG_JITEM_GOLDENRODCITY_UNDERGROUNDSTORAGE_03 FLAG_EXT_GENERAL(477)
#define FLAG_JITEM_GOLDENRODCITY_UNDERGROUNDSWITCHES_01 FLAG_EXT_GENERAL(478)
#define FLAG_JITEM_GOLDENRODCITY_UNDERGROUNDSWITCHES_02 FLAG_EXT_GENERAL(479)
#define FLAG_JHID_GOLDENRODCITY_UNDERGROUNDSWITCHES_01 FLAG_EXT_GENERAL(480)
#define FLAG_JHID_GOLDENRODCITY_UNDERGROUNDSWITCHES_02 FLAG_EXT_GENERAL(481)
#define FLAG_JITEM_GOLDENRODCITY_UNDERGROUNDTUNNEL_01 FLAG_EXT_GENERAL(482)
#define FLAG_JITEM_GOLDENRODCITY_UNDERGROUNDTUNNEL_02 FLAG_EXT_GENERAL(483)
#define FLAG_JITEM_GOLDENRODCITY_UNDERGROUNDTUNNEL_03 FLAG_EXT_GENERAL(484)
#define FLAG_JHID_GOLDENRODCITY_UNDERGROUNDTUNNEL_01 FLAG_EXT_GENERAL(485)
#define FLAG_JHID_GOLDENRODCITY_UNDERGROUNDTUNNEL_02 FLAG_EXT_GENERAL(486)
#define FLAG_JHID_GOLDENRODCITY_UNDERGROUNDTUNNEL_03 FLAG_EXT_GENERAL(487)
#define FLAG_JITEM_ICEPATH_1F_01                     FLAG_EXT_GENERAL(488)
#define FLAG_JITEM_ICEPATH_1F_02                     FLAG_EXT_GENERAL(489)
#define FLAG_JITEM_ICEPATH_B1F_01                    FLAG_EXT_GENERAL(490)
#define FLAG_JITEM_ICEPATH_B1F_02                    FLAG_EXT_GENERAL(491)
#define FLAG_JHID_ICEPATH_B1F_01                     FLAG_EXT_GENERAL(492)
#define FLAG_JITEM_ICEPATH_B2F_01                    FLAG_EXT_GENERAL(493)
#define FLAG_JITEM_ICEPATH_B2F_02                    FLAG_EXT_GENERAL(494)
#define FLAG_JITEM_ICEPATH_B2F_03                    FLAG_EXT_GENERAL(495)
#define FLAG_JHID_ICEPATH_B2F_01                     FLAG_EXT_GENERAL(496)
#define FLAG_JITEM_ICEPATH_B4F_01                    FLAG_EXT_GENERAL(497)
#define FLAG_JITEM_ILEXFOREST_01                     FLAG_EXT_GENERAL(498)
#define FLAG_JITEM_ILEXFOREST_02                     FLAG_EXT_GENERAL(499)
#define FLAG_JITEM_ILEXFOREST_03                     FLAG_EXT_GENERAL(500)
#define FLAG_JITEM_ILEXFOREST_04                     FLAG_EXT_GENERAL(501)
#define FLAG_JHID_ILEXFOREST_01                      FLAG_EXT_GENERAL(502)
#define FLAG_JHID_ILEXFOREST_02                      FLAG_EXT_GENERAL(503)
#define FLAG_JHID_ILEXFOREST_03                      FLAG_EXT_GENERAL(504)
#define FLAG_JITEM_MTMORTAR_1F_NORTH_01              FLAG_EXT_GENERAL(505)
#define FLAG_JITEM_MTMORTAR_1F_NORTH_02              FLAG_EXT_GENERAL(506)
#define FLAG_JITEM_MTMORTAR_1F_NORTH_03              FLAG_EXT_GENERAL(507)
#define FLAG_JITEM_MTMORTAR_1F_NORTH_04              FLAG_EXT_GENERAL(508)
#define FLAG_JITEM_MTMORTAR_1F_NORTH_05              FLAG_EXT_GENERAL(509)
#define FLAG_JITEM_MTMORTAR_1F_NORTH_06              FLAG_EXT_GENERAL(510)
#define FLAG_JITEM_MTMORTAR_1F_NORTH_07              FLAG_EXT_GENERAL(511)
#define FLAG_JHID_MTMORTAR_1F_NORTH_01               FLAG_EXT_GENERAL(512)
#define FLAG_JITEM_MTMORTAR_1F_SOUTH_01              FLAG_EXT_GENERAL(513)
#define FLAG_JITEM_MTMORTAR_1F_SOUTH_02              FLAG_EXT_GENERAL(514)
#define FLAG_JHID_MTMORTAR_1F_SOUTH_01               FLAG_EXT_GENERAL(515)
#define FLAG_JITEM_MTMORTAR_2F_01                    FLAG_EXT_GENERAL(516)
#define FLAG_JITEM_MTMORTAR_2F_02                    FLAG_EXT_GENERAL(517)
#define FLAG_JITEM_MTMORTAR_2F_03                    FLAG_EXT_GENERAL(518)
#define FLAG_JITEM_MTMORTAR_2F_04                    FLAG_EXT_GENERAL(519)
#define FLAG_JITEM_MTMORTAR_2F_05                    FLAG_EXT_GENERAL(520)
#define FLAG_JITEM_MTMORTAR_2F_06                    FLAG_EXT_GENERAL(521)
#define FLAG_JHID_MTMORTAR_2F_01                     FLAG_EXT_GENERAL(522)
#define FLAG_JITEM_MTMORTAR_B1F_01                   FLAG_EXT_GENERAL(523)
#define FLAG_JITEM_MTMORTAR_B1F_02                   FLAG_EXT_GENERAL(524)
#define FLAG_JITEM_MTMORTAR_B1F_03                   FLAG_EXT_GENERAL(525)
#define FLAG_JITEM_MTMORTAR_B1F_04                   FLAG_EXT_GENERAL(526)
#define FLAG_JITEM_MTMORTAR_B1F_05                   FLAG_EXT_GENERAL(527)
#define FLAG_JITEM_MTMORTAR_B1F_06                   FLAG_EXT_GENERAL(528)
#define FLAG_JHID_MTMORTAR_B1F_01                    FLAG_EXT_GENERAL(529)
#define FLAG_JITEM_MTSILVER_1F_ITEMROOM_01           FLAG_EXT_GENERAL(530)
#define FLAG_JITEM_MTSILVER_1F_ITEMROOM_02           FLAG_EXT_GENERAL(531)
#define FLAG_JITEM_MTSILVER_1F_ITEMROOM_03           FLAG_EXT_GENERAL(532)
#define FLAG_JITEM_MTSILVER_1F_WATERFALLROOM_01      FLAG_EXT_GENERAL(533)
#define FLAG_JITEM_MTSILVER_1F_WATERFALLROOM_02      FLAG_EXT_GENERAL(534)
#define FLAG_JITEM_MTSILVER_1F_WATERFALLROOM_03      FLAG_EXT_GENERAL(535)
#define FLAG_JITEM_MTSILVER_1F_WATERFALLROOM_04      FLAG_EXT_GENERAL(536)
#define FLAG_JHID_MTSILVER_1F_WATERFALLROOM_01       FLAG_EXT_GENERAL(537)
#define FLAG_JHID_MTSILVER_1F_WATERFALLROOM_02       FLAG_EXT_GENERAL(538)
#define FLAG_JITEM_MTSILVER_2F_01                    FLAG_EXT_GENERAL(539)
#define FLAG_JITEM_MTSILVER_2F_02                    FLAG_EXT_GENERAL(540)
#define FLAG_JITEM_MTSILVER_2F_03                    FLAG_EXT_GENERAL(541)
#define FLAG_JHID_MTSILVER_2F_01                     FLAG_EXT_GENERAL(542)
#define FLAG_JITEM_MTSILVER_SNOW_01                  FLAG_EXT_GENERAL(543)
#define FLAG_JITEM_MTSILVER_SNOW_02                  FLAG_EXT_GENERAL(544)
#define FLAG_JHID_MTSILVER_SNOW_01                   FLAG_EXT_GENERAL(545)
#define FLAG_JITEM_NATIONALPARK_NORMAL_01            FLAG_EXT_GENERAL(546)
#define FLAG_JITEM_NATIONALPARK_NORMAL_02            FLAG_EXT_GENERAL(547)
#define FLAG_JHID_NATIONALPARK_NORMAL_01             FLAG_EXT_GENERAL(548)
#define FLAG_JITEM_OLIVINECITY_LIGHTHOUSE_01         FLAG_EXT_GENERAL(549)
#define FLAG_JITEM_OLIVINECITY_LIGHTHOUSE_02         FLAG_EXT_GENERAL(550)
#define FLAG_JITEM_OLIVINECITY_LIGHTHOUSE_03         FLAG_EXT_GENERAL(551)
#define FLAG_JITEM_OLIVINECITY_LIGHTHOUSE_04         FLAG_EXT_GENERAL(552)
#define FLAG_JITEM_OLIVINECITY_LIGHTHOUSE_05         FLAG_EXT_GENERAL(553)
#define FLAG_JHID_OLIVINECITY_LIGHTHOUSE_01          FLAG_EXT_GENERAL(554)
#define FLAG_JITEM_RUINSOFALPH_B1F_01                FLAG_EXT_GENERAL(555)
#define FLAG_JITEM_RUINSOFALPH_B1F_02                FLAG_EXT_GENERAL(556)
#define FLAG_JITEM_RUINSOFALPH_B1F_03                FLAG_EXT_GENERAL(557)
#define FLAG_JITEM_RUINSOFALPH_PUZZLEANDREWARDCHAMBERS_01 FLAG_EXT_GENERAL(558)
#define FLAG_JITEM_RUINSOFALPH_PUZZLEANDREWARDCHAMBERS_02 FLAG_EXT_GENERAL(559)
#define FLAG_JITEM_RUINSOFALPH_PUZZLEANDREWARDCHAMBERS_03 FLAG_EXT_GENERAL(560)
#define FLAG_JITEM_RUINSOFALPH_PUZZLEANDREWARDCHAMBERS_04 FLAG_EXT_GENERAL(561)
#define FLAG_JITEM_RUINSOFALPH_PUZZLEANDREWARDCHAMBERS_05 FLAG_EXT_GENERAL(562)
#define FLAG_JITEM_RUINSOFALPH_PUZZLEANDREWARDCHAMBERS_06 FLAG_EXT_GENERAL(563)
#define FLAG_JITEM_RUINSOFALPH_PUZZLEANDREWARDCHAMBERS_07 FLAG_EXT_GENERAL(564)
#define FLAG_JITEM_RUINSOFALPH_PUZZLEANDREWARDCHAMBERS_08 FLAG_EXT_GENERAL(565)
#define FLAG_JITEM_RUINSOFALPH_PUZZLEANDREWARDCHAMBERS_09 FLAG_EXT_GENERAL(566)
#define FLAG_JITEM_RUINSOFALPH_PUZZLEANDREWARDCHAMBERS_10 FLAG_EXT_GENERAL(567)
#define FLAG_JITEM_RUINSOFALPH_PUZZLEANDREWARDCHAMBERS_11 FLAG_EXT_GENERAL(568)
#define FLAG_JITEM_RUINSOFALPH_PUZZLEANDREWARDCHAMBERS_12 FLAG_EXT_GENERAL(569)
#define FLAG_JITEM_RUINSOFALPH_PUZZLEANDREWARDCHAMBERS_13 FLAG_EXT_GENERAL(570)
#define FLAG_JITEM_RUINSOFALPH_PUZZLEANDREWARDCHAMBERS_14 FLAG_EXT_GENERAL(571)
#define FLAG_JITEM_RUINSOFALPH_PUZZLEANDREWARDCHAMBERS_15 FLAG_EXT_GENERAL(572)
#define FLAG_JITEM_RUINSOFALPH_PUZZLEANDREWARDCHAMBERS_16 FLAG_EXT_GENERAL(573)
#define FLAG_JITEM_SPROUTTOWER_1F_01                 FLAG_EXT_GENERAL(574)
#define FLAG_JITEM_SPROUTTOWER_2F_01                 FLAG_EXT_GENERAL(575)
#define FLAG_JITEM_SPROUTTOWER_3F_01                 FLAG_EXT_GENERAL(576)
#define FLAG_JITEM_SPROUTTOWER_3F_02                 FLAG_EXT_GENERAL(577)
#define FLAG_JITEM_TINTOWER_4F_01                    FLAG_EXT_GENERAL(578)
#define FLAG_JITEM_TINTOWER_4F_02                    FLAG_EXT_GENERAL(579)
#define FLAG_JHID_TINTOWER_4F_01                     FLAG_EXT_GENERAL(580)
#define FLAG_JHID_TINTOWER_5F_01                     FLAG_EXT_GENERAL(581)
#define FLAG_JHID_TINTOWER_5F_02                     FLAG_EXT_GENERAL(1659) // hidden FULL_RESTORE (Crystal TinTower5F 16,14), beside the east 4F ladder
#define FLAG_JITEM_TINTOWER_6F_01                    FLAG_EXT_GENERAL(582)
#define FLAG_JITEM_TINTOWER_8F_01                    FLAG_EXT_GENERAL(583)
#define FLAG_JITEM_TINTOWER_8F_02                    FLAG_EXT_GENERAL(584)
#define FLAG_JITEM_TINTOWER_8F_03                    FLAG_EXT_GENERAL(585)
#define FLAG_JITEM_TINTOWER_9F_01                    FLAG_EXT_GENERAL(586)
#define FLAG_JITEM_TINTOWER_9F_02                    FLAG_EXT_GENERAL(587)
#define FLAG_JITEM_TINTOWER_3F_01                    FLAG_EXT_GENERAL(616)
#define FLAG_JITEM_TINTOWER_4F_03                    FLAG_EXT_GENERAL(617)
#define FLAG_JITEM_TINTOWER_5F_01                    FLAG_EXT_GENERAL(618)
#define FLAG_JITEM_TINTOWER_7F_01                    FLAG_EXT_GENERAL(619)
#define FLAG_JITEM_TOHJOFALLS_CAVERN_01              FLAG_EXT_GENERAL(588)
#define FLAG_JITEM_UNIONCAVE_1F_01                   FLAG_EXT_GENERAL(589)
#define FLAG_JITEM_UNIONCAVE_1F_02                   FLAG_EXT_GENERAL(590)
#define FLAG_JITEM_UNIONCAVE_1F_03                   FLAG_EXT_GENERAL(591)
#define FLAG_JITEM_UNIONCAVE_1F_04                   FLAG_EXT_GENERAL(592)
#define FLAG_JITEM_UNIONCAVE_B1F_01                  FLAG_EXT_GENERAL(593)
#define FLAG_JITEM_UNIONCAVE_B1F_02                  FLAG_EXT_GENERAL(594)
#define FLAG_JITEM_UNIONCAVE_B2F_01                  FLAG_EXT_GENERAL(595)
#define FLAG_JITEM_UNIONCAVE_B2F_02                  FLAG_EXT_GENERAL(596)
#define FLAG_JITEM_UNIONCAVE_B2F_03                  FLAG_EXT_GENERAL(597)
#define FLAG_JITEM_WHIRLISLANDS_1F_01                FLAG_EXT_GENERAL(598)
#define FLAG_JITEM_WHIRLISLANDS_1F_02                FLAG_EXT_GENERAL(599)
#define FLAG_JITEM_WHIRLISLANDS_1F_03                FLAG_EXT_GENERAL(600)
#define FLAG_JITEM_WHIRLISLANDS_1F_04                FLAG_EXT_GENERAL(601)
#define FLAG_JITEM_WHIRLISLANDS_B1F_01               FLAG_EXT_GENERAL(602)
#define FLAG_JITEM_WHIRLISLANDS_B1F_02               FLAG_EXT_GENERAL(603)
#define FLAG_JITEM_WHIRLISLANDS_B1F_03               FLAG_EXT_GENERAL(604)
#define FLAG_JITEM_WHIRLISLANDS_B1F_04               FLAG_EXT_GENERAL(605)
#define FLAG_JITEM_WHIRLISLANDS_B1F_05               FLAG_EXT_GENERAL(606)
#define FLAG_JHID_WHIRLISLANDS_B1F_01                FLAG_EXT_GENERAL(607)
#define FLAG_JHID_WHIRLISLANDS_B1F_02                FLAG_EXT_GENERAL(608)
#define FLAG_JHID_WHIRLISLANDS_B1F_03                FLAG_EXT_GENERAL(609)
#define FLAG_JITEM_WHIRLISLANDS_B2F_01               FLAG_EXT_GENERAL(610)
#define FLAG_JITEM_WHIRLISLANDS_B2F_02               FLAG_EXT_GENERAL(611)
#define FLAG_JITEM_WHIRLISLANDS_DESCENT_01           FLAG_EXT_GENERAL(612)
#define FLAG_JITEM_WHIRLISLANDS_DESCENT_02           FLAG_EXT_GENERAL(613)
#define FLAG_JITEM_WHIRLISLANDS_DESCENT_03           FLAG_EXT_GENERAL(614)
#define FLAG_JGIFT_DARKCAVE_NERD                     FLAG_EXT_GENERAL(615)
// ---- v3-johto-items flags END ----

// ---- v3-beast-story flags (FLAG_EXT_GENERAL 848-879 are this block's) ----
#define FLAG_BEASTS_RELEASED            FLAG_EXT_GENERAL(848) // Burned Tower B1F release scene done; Suicune, Raikou and Entei wait at their homes
#define FLAG_BEASTS_HIDE_CUTSCENE       FLAG_EXT_GENERAL(849) // hides the three beasts standing in Burned Tower B1F (set once released)
#define FLAG_BEASTS_HIDE_SUICUNE        FLAG_EXT_GENERAL(850) // Mt. Silver grotto: hidden until released, and once defeated/caught
#define FLAG_BEASTS_HIDE_RAIKOU         FLAG_EXT_GENERAL(851) // Route 43 storm plateau
#define FLAG_BEASTS_HIDE_ENTEI          FLAG_EXT_GENERAL(852) // Mt. Mortar Entei chamber
#define FLAG_BEASTS_FOUGHT_SUICUNE      FLAG_EXT_GENERAL(853) // battle won or caught: never returns
#define FLAG_BEASTS_FOUGHT_RAIKOU       FLAG_EXT_GENERAL(854)
#define FLAG_BEASTS_FOUGHT_ENTEI        FLAG_EXT_GENERAL(855)
#define FLAG_BEASTS_HIDE_EUSINE         FLAG_EXT_GENERAL(856) // Eusine outside the Burned Tower (Ecruteak): appears once the beasts are released
#define FLAG_BEASTS_HIDE_EUSINE_B1F     FLAG_EXT_GENERAL(1781) // Eusine's Burned Tower B1F object: hidden except during the release scene
#define FLAG_BEASTS_EUSINE_SILVER_DONE  FLAG_EXT_GENERAL(1782) // Eusine beaten at the Mt. Silver grotto: he left; never returns
#define FLAG_BEASTS_HIDE_EUSINE_SILVER  FLAG_EXT_GENERAL(1783) // hides Eusine in the Mt. Silver grotto (OnTransition decides)
#define FLAG_BEASTS_SAW_SUICUNE_RUN     FLAG_EXT_GENERAL(857) // Suicune's lake-run scene has played once; later visits get the short shimmer
// ---- v3-beast-story flags END ----
// ---- v3-item-followups flags ----
#define FLAG_JITEM_TRADED_RED_SCALE                  FLAG_EXT_GENERAL(832)  // Mr. POKeMON swapped the RED SCALE for a LUCKY EGG
#define FLAG_JITEM_GOT_CLEAR_BELL                    FLAG_EXT_GENERAL(833)  // Radio Tower DIRECTOR gave the CLEAR BELL

// ---- v3-beast-entei flags (FLAG_EXT_GENERAL 984..991): Entei's summit (MtMortar_EnteiChamber) ----
#define FLAG_JITEM_MTMORTAR_ENTEICHAMBER_01          FLAG_EXT_GENERAL(984)  // CHARCOAL (Rock Smash pocket)
#define FLAG_JITEM_MTMORTAR_ENTEICHAMBER_02          FLAG_EXT_GENERAL(985)  // FIRE STONE (west wall recess)
#define FLAG_JITEM_MTMORTAR_ENTEICHAMBER_03          FLAG_EXT_GENERAL(986)  // RARE CANDY (summit)
#define FLAG_JHID_MTMORTAR_ENTEICHAMBER_01           FLAG_EXT_GENERAL(987)  // hidden STAR PIECE (summit)
#define FLAG_JHID_MTMORTAR_ENTEICHAMBER_02           FLAG_EXT_GENERAL(988)  // hidden MAX ELIXIR (under the apron ledge)
#include "constants/flags_hoenn_maps.h"
// ---- v3 beast homes: Raikou's storm summit (Route43_StormPlateau). Reserved block FLAG_EXT_GENERAL(992..999). ----
#define FLAG_JITEM_ROUTE43_STORM_PLATEAU_01          FLAG_EXT_GENERAL(992)  // THUNDER STONE, east arm
#define FLAG_JITEM_ROUTE43_STORM_PLATEAU_02          FLAG_EXT_GENERAL(993)  // ETHER, NE bulge
#define FLAG_JHID_ROUTE43_STORM_PLATEAU_01           FLAG_EXT_GENERAL(994)  // hidden, summit
#define FLAG_JHID_ROUTE43_STORM_PLATEAU_02           FLAG_EXT_GENERAL(995)  // hidden, pocket
#define FLAG_JITEM_ROUTE43_STORM_CAVE_2F_01         FLAG_EXT_GENERAL(996)  // ELIXIR, Storm Cave 2F
// ---- v3-beast-suicune hidden items (reserved FLAG_EXT_GENERAL 976..983) ----
#define FLAG_JHID_MTSILVER_SUICUNEGROTTO_01          FLAG_EXT_GENERAL(976)  // Mystic Water, Suicune's rise
#define FLAG_JHID_MTSILVER_SUICUNEGROTTO_02          FLAG_EXT_GENERAL(977)  // Big Pearl, tip of the point

#include "constants/flags_hoenn_interiors.h"
#include "constants/flags_hoenn_trainers.h"
#include "constants/flags_hoenn_npcs.h"
#include "constants/flags_hoenn_jirachi.h"
#include "constants/flags_tanoby.h"
#include "constants/flags_hoenn_legends.h"
#include "constants/flags_np1.h"
#include "constants/flags_np2.h"
#include "constants/flags_rocket2.h"
#include "constants/flags_thill.h"
// ---- v3-johto-gyms flags (FLAG_EXT_GENERAL 880-911 reserved) ----
#define FLAG_BLACKTHORN_BRIDGE_1                     FLAG_EXT_GENERAL(880)  // Blackthorn Gym lava bridges built (persist: rebuilt on map load)
#define FLAG_BLACKTHORN_BRIDGE_2                     FLAG_EXT_GENERAL(881)
#define FLAG_BLACKTHORN_BRIDGE_3                     FLAG_EXT_GENERAL(882)
#define FLAG_BLACKTHORN_BRIDGE_4                     FLAG_EXT_GENERAL(883)

// ---- v3 Hoenn post-Emerald cast (branch v3-hoenn-cast): FLAG_EXT_GENERAL(1616..1679), VAR_EXT(186..191) ----
#define FLAG_HCAST_LAB_DONE            FLAG_EXT_GENERAL(1616) // won the Brendan & May tag battle in Birch's lab (also = VAR_HCAST_LAB_SCENE 1)
#define FLAG_HIDE_HCAST_LAB_RIVALS     FLAG_EXT_GENERAL(1617) // Brendan and May standing in Birch's lab (set by the lab's OnTransition once the tag battle is won)
#define FLAG_HIDE_HCAST_BRENDAN        FLAG_EXT_GENERAL(1618) // Brendan at the Cave of Origin entrance (shown once the tag battle is won)
#define FLAG_HIDE_HCAST_MAY            FLAG_EXT_GENERAL(1619) // May in the Lilycove Contest Hall lobby (shown once the tag battle is won)
#define FLAG_HCAST_BIRCH_MET           FLAG_EXT_GENERAL(1631)
#define FLAG_HCAST_BIRCH_COOLDOWN      FLAG_EXT_GENERAL(1632) // cooldown flags: set by a win, cleared by the map's OnTransition (leave and come back = rematch)
#define FLAG_HCAST_BRENDAN_MET         FLAG_EXT_GENERAL(1633)
#define FLAG_HCAST_BRENDAN_COOLDOWN    FLAG_EXT_GENERAL(1634)
#define FLAG_HCAST_MAY_MET             FLAG_EXT_GENERAL(1635)
#define FLAG_HCAST_MAY_COOLDOWN        FLAG_EXT_GENERAL(1636)
#define FLAG_HCAST_WALLY_MET           FLAG_EXT_GENERAL(1637)
#define FLAG_HCAST_WALLY_COOLDOWN      FLAG_EXT_GENERAL(1638)
#define FLAG_HCAST_PYRE_MET            FLAG_EXT_GENERAL(1628) // Maxie & Archie, Mt. Pyre summit
#define FLAG_HCAST_PYRE_COOLDOWN       FLAG_EXT_GENERAL(1629)
#define FLAG_HCAST_STEVEN_MET          FLAG_EXT_GENERAL(1630) // Steven has flown the player to Sootopolis at least once
// v3.0 Hoenn restore, Pokemon NPCs and people (branch hr1): FLAG_EXT_GENERAL(1133)..(1279) are ours; only numbers not used elsewhere in that range
#define FLAG_HR1_HIDE_LANETTE_PC                        FLAG_EXT_GENERAL(1133) // LANETTE in the Fallarbor Pokemon Center (set when she walks out to her house)
#define FLAG_HR1_HIDE_FORTREE_KECLEON                   FLAG_EXT_GENERAL(1134) // Fortree City invisible KECLEON (set when the DEVON SCOPE sends it fleeing)
#define FLAG_HR1_HIDE_CURATOR                           FLAG_EXT_GENERAL(1135) // Lilycove Museum curator (set once he has led the player up to the paintings, like Emerald's FLAG_HIDE_LILYCOVE_MUSEUM_CURATOR)
#define FLAG_HR1_HIDE_WINSTRATE_VICTOR                  FLAG_EXT_GENERAL(1136) // Route 111 Winstrate VICTOR hidden (Emerald FLAG_HIDE_ROUTE_111_VICTOR_WINSTRATE)
#define FLAG_HR1_HIDE_WINSTRATE_VICTORIA                FLAG_EXT_GENERAL(1137) // Route 111 Winstrate VICTORIA hidden (Emerald FLAG_HIDE_ROUTE_111_VICTORIA_WINSTRATE)
#define FLAG_HR1_HIDE_WINSTRATE_VIVI                    FLAG_EXT_GENERAL(1138) // Route 111 Winstrate VIVI hidden (Emerald FLAG_HIDE_ROUTE_111_VIVI_WINSTRATE)
#define FLAG_HR1_HIDE_WINSTRATE_VICKY                   FLAG_EXT_GENERAL(1139) // Route 111 Winstrate VICKY hidden (Emerald FLAG_HIDE_ROUTE_111_VICKY_WINSTRATE)
#define FLAG_HR1_HIDE_GT_R111_1                         FLAG_EXT_GENERAL(1140) // Gabby & Ty hidden at R111_1 (the schedule shows exactly one spot)
#define FLAG_HR1_HIDE_GT_R111_2                         FLAG_EXT_GENERAL(1141) // Gabby & Ty hidden at R111_2 (the schedule shows exactly one spot)
#define FLAG_HR1_HIDE_GT_R111_3                         FLAG_EXT_GENERAL(1142) // Gabby & Ty hidden at R111_3 (the schedule shows exactly one spot)
#define FLAG_HR1_HIDE_GT_R118_1                         FLAG_EXT_GENERAL(1143) // Gabby & Ty hidden at R118_1 (the schedule shows exactly one spot)
#define FLAG_HR1_HIDE_GT_R118_2                         FLAG_EXT_GENERAL(1144) // Gabby & Ty hidden at R118_2 (the schedule shows exactly one spot)
#define FLAG_HR1_HIDE_GT_R118_3                         FLAG_EXT_GENERAL(1145) // Gabby & Ty hidden at R118_3 (the schedule shows exactly one spot)
#define FLAG_HR1_HIDE_GT_R120_1                         FLAG_EXT_GENERAL(1146) // Gabby & Ty hidden at R120_1 (the schedule shows exactly one spot)
#define FLAG_HR1_HIDE_GT_R120_2                         FLAG_EXT_GENERAL(1147) // Gabby & Ty hidden at R120_2 (the schedule shows exactly one spot)
#define FLAG_HR1_HIDE_R116_GLASSES_MAN                  FLAG_EXT_GENERAL(1148) // Route 116 glasses man (set when he gives up the search and walks off)
#define FLAG_HR1_HIDE_R119_KECLEON1                     FLAG_EXT_GENERAL(1149) // Route119 invisible KECLEON blocker Kecleon1 (set when it is removed)
#define FLAG_HR1_HIDE_R119_KECLEON2                     FLAG_EXT_GENERAL(1150) // Route119 invisible KECLEON blocker Kecleon2 (set when it is removed)
#define FLAG_HR1_HIDE_INSTITUTE_WORKERS                 FLAG_EXT_GENERAL(1151) // Weather Institute workers hidden until the Institute is cleared (TRAINER_HR_SHELLY_WEATHER_INSTITUTE beaten); set/cleared by HR1_WeatherInstitute_OnTransition
#define FLAG_HR1_HIDE_R120_KECLEON_BRIDGE               FLAG_EXT_GENERAL(1152) // Route 120 bridge invisible KECLEON (set when Steven's DEVON SCOPE demonstration removes it)
#define FLAG_HR1_HIDE_R120_STEVEN                       FLAG_EXT_GENERAL(1153) // Route 120 STEVEN (set when he has handed over the DEVON SCOPE and left; also tells OnLoad to clear the bridge)
#define FLAG_HR1_NOT_READY_FOR_BATTLE_R120              FLAG_EXT_GENERAL(1154) // Steven asked 'ready for battle?' and the player said no (Emerald FLAG_NOT_READY_FOR_BATTLE_ROUTE_120)
#define FLAG_HR1_HIDE_R120_KECLEON1                     FLAG_EXT_GENERAL(1155) // Route120 invisible KECLEON blocker Kecleon1 (set when it is removed)
#define FLAG_HR1_HIDE_R120_KECLEON2                     FLAG_EXT_GENERAL(1156) // Route120 invisible KECLEON blocker Kecleon2 (set when it is removed)
#define FLAG_HR1_HIDE_R120_KECLEON3                     FLAG_EXT_GENERAL(1157) // Route120 invisible KECLEON blocker Kecleon3 (set when it is removed)
#define FLAG_HR1_HIDE_R120_KECLEON5                     FLAG_EXT_GENERAL(1158) // Route120 invisible KECLEON blocker Kecleon5 (set when it is removed)
#define FLAG_HR1_HIDE_R120_KECLEON4                     FLAG_EXT_GENERAL(1159) // Route120 invisible KECLEON blocker Kecleon4 (set when it is removed)
#define VAR_HCAST_LAB_SCENE            VAR_EXT(186)           // 0 = Birch's lab tag-battle scene pending, 1 = done

// ---- v3 Hoenn restore (hr2): FLAG_EXT_GENERAL(1200)..(1399) ----
#define FLAG_HR2_GOT_GC_PORYGON                      FLAG_EXT_GENERAL(1227) // Mauville Game Corner: Porygon prize claimed
#define FLAG_HR2_DEFEATED_NM_VOLTORB_3               FLAG_EXT_GENERAL(1226) // New Mauville disguised Voltorb ball 3 beaten/captured (hides it)
#define FLAG_HR2_DEFEATED_NM_VOLTORB_2               FLAG_EXT_GENERAL(1225) // New Mauville disguised Voltorb ball 2 beaten/captured (hides it)
#define FLAG_HR2_DEFEATED_NM_VOLTORB_1               FLAG_EXT_GENERAL(1224) // New Mauville disguised Voltorb ball 1 beaten/captured (hides it)
#define FLAG_HR2_HIDE_STEVEN_BELDUM_BALL             FLAG_EXT_GENERAL(1223) // hides Steven's House BELDUM Poke Ball once taken
#define FLAG_HR2_GOT_BELDUM                          FLAG_EXT_GENERAL(1222) // Steven's House: took the BELDUM ball
#define FLAG_HR2_GOT_TM_SLUDGE_BOMB                  FLAG_EXT_GENERAL(1221) // Dewford Hall man gave TM Sludge Bomb
#define FLAG_HR2_GOT_WHITE_HERB                      FLAG_EXT_GENERAL(1220) // Route 104 florist gave the WHITE HERB
#define FLAG_HR2_MET_TREASURE_HUNTER                 FLAG_EXT_GENERAL(1219) // Route 124 treasure hunter has greeted the player
#define FLAG_HR2_GOT_CASTFORM                        FLAG_EXT_GENERAL(1218) // Weather Institute scientist gave CASTFORM
#define FLAG_HR2_GOT_MENTAL_HERB                     FLAG_EXT_GENERAL(1217) // Fortree boy gave the MENTAL HERB
#define FLAG_HR2_WINGULL_BACK                        FLAG_EXT_GENERAL(1216) // Fortree boy's WINGULL has returned with the MENTAL HERB
#define FLAG_HR2_WINGULL_ERRAND                      FLAG_EXT_GENERAL(1215) // Fortree boy's WINGULL was sent on its errand (returns next time you enter the house)
#define FLAG_HR2_GOT_EXP_SHARE                       FLAG_EXT_GENERAL(1214) // Mr. Stone gave the EXP. SHARE
#define FLAG_HR2_GOT_TM_GIGA_DRAIN                   FLAG_EXT_GENERAL(1213) // Route 123 girl gave TM Giga Drain
#define FLAG_HR2_OLDALE_POTION                       FLAG_EXT_GENERAL(1212) // Oldale Mart employee gave the POTION
#define FLAG_HR2_WINONA_REMATCH_WON                  FLAG_EXT_GENERAL(1211) // won Winona's post-league rematch (egg reward owed until FLAG_HR2_GOT_WINONA_EGG)
#define FLAG_HR2_GOT_WINONA_EGG                      FLAG_EXT_GENERAL(1210) // Winona gave the TOGEPI EGG (reward for winning her post-league rematch)
#define FLAG_HR2_GOT_COIN_CASE_MAUVILLE              FLAG_EXT_GENERAL(1209) // Mauville house woman traded the COIN CASE for HARBOR MAIL
#define FLAG_HR2_GOT_WYNAUT_EGG                      FLAG_EXT_GENERAL(1208) // Lavaridge egg woman gave the WYNAUT EGG
#define FLAG_HR2_TUTOR_EXPLOSION                     FLAG_EXT_GENERAL(1207) // Explosion tutor has taught once (until Hall of Fame makes it unlimited)
#define FLAG_HR2_TUTOR_SUBSTITUTE                    FLAG_EXT_GENERAL(1206) // Substitute tutor has taught once (until Hall of Fame makes it unlimited)
#define FLAG_HR2_TUTOR_ROLLOUT                       FLAG_EXT_GENERAL(1205) // Rollout tutor has taught once (until Hall of Fame makes it unlimited)
#define FLAG_HR2_TUTOR_METRONOME                     FLAG_EXT_GENERAL(1204) // Metronome tutor has taught once (until Hall of Fame makes it unlimited)
#define FLAG_HR2_TRADE_NUMEL                         FLAG_EXT_GENERAL(1203) // Rustboro: Numel (MEL) for Shroomish trade done
#define FLAG_HR2_TRADE_BAGON                         FLAG_EXT_GENERAL(1202) // Pacifidlog: Bagon (SEASOR) for Relicanth trade done
#define FLAG_HR2_TRADE_SNORUNT                       FLAG_EXT_GENERAL(1201) // Mauville PC: Snorunt (NIPPY) for Whismur trade done
#define FLAG_HR2_TRADE_LOUDRED                       FLAG_EXT_GENERAL(1200) // Fortree: Loudred (ECHO) for Kecleon trade done

// v3.0 Hoenn reach (v3-hoenn-reach): FLAG_EXT_GENERAL(1760)..(1799) reserved
#define FLAG_HREACH_TRICK1_OPEN        FLAG_EXT_GENERAL(1760) // retired (v3 Trick House uses VAR_TRICK_HOUSE_SCROLL); kept so old tools still compile
// v3.0 Trick House (v3-trick-house): FLAG_EXT_GENERAL(1761)..(1799) are ours, VAR_EXT(214)..(219)
#define VAR_TRICK_HOUSE_LEVEL          VAR_EXT(214) // puzzles completed (0..8); the Trick Master's progression, prizes at the End room
#define VAR_TRICK_HOUSE_SCROLL         VAR_EXT(215) // 1 once the current puzzle's scroll has been read (exit stairs open); reset when the prize is taken
#define FLAG_TRICK_HOUSE_MASTER_GONE   FLAG_EXT_GENERAL(1761) // hides the Trick Master in the End room (set on his exit and after the last puzzle)
#define FLAG_TRICK_HOUSE_PRIZE_MR_MIME FLAG_EXT_GENERAL(1762) // the MR. MIME of puzzle 8 has been handed over
#define FLAG_ITEM_TRICK_HOUSE_PUZZLE_2_WAVE_MAIL    FLAG_EXT_GENERAL(1763)
#define FLAG_ITEM_TRICK_HOUSE_PUZZLE_2_HARBOR_MAIL  FLAG_EXT_GENERAL(1764)
#define FLAG_ITEM_TRICK_HOUSE_PUZZLE_3_WOOD_MAIL    FLAG_EXT_GENERAL(1765)
#define FLAG_ITEM_TRICK_HOUSE_PUZZLE_3_SHADOW_MAIL  FLAG_EXT_GENERAL(1766)
#define FLAG_ITEM_TRICK_HOUSE_PUZZLE_4_MECH_MAIL    FLAG_EXT_GENERAL(1767)
#define FLAG_ITEM_TRICK_HOUSE_PUZZLE_6_GLITTER_MAIL FLAG_EXT_GENERAL(1768)
#define FLAG_ITEM_TRICK_HOUSE_PUZZLE_7_TROPIC_MAIL  FLAG_EXT_GENERAL(1769)
#define FLAG_ITEM_TRICK_HOUSE_PUZZLE_8_BEAD_MAIL    FLAG_EXT_GENERAL(1770)
// ---- v3-deoxys flags (FLAG_EXT_GENERAL 1800..1823 reserved): the Deoxys space trip (SpaceAsteroid) ----
#define FLAG_SPACE_FOUGHT_DEOXYS                     FLAG_EXT_GENERAL(1800) // Deoxys defeated or caught (never returns); fleeing leaves it
#define FLAG_SPACE_HIDE_DEOXYS                       FLAG_EXT_GENERAL(1801) // hides the Deoxys object; SpaceAsteroid's OnTransition sets it once fought
#define FLAG_JITEM_SPACE_ASTEROID_01                 FLAG_EXT_GENERAL(1802) // STAR PIECE, west hollow of the middle shelf
#define FLAG_JHID_SPACE_ASTEROID_01                  FLAG_EXT_GENERAL(1803) // hidden STARDUST, landing shelf

// ---- v3 Hoenn berry pickups (hr3): FLAG_EXT_GENERAL 1440..1519 (1400..1439 are already taken by the Hoenn hidden items). One flag per berry tree = 'berries already picked' ----
#define FLAG_HBERRY_ROUTE102_T1                          FLAG_EXT_GENERAL(1440) // ORAN BERRY x2 at (24,2) on Route102 (Emerald tree BERRY_TREE_ROUTE_102_ORAN)
#define FLAG_HBERRY_ROUTE102_T2                          FLAG_EXT_GENERAL(1441) // PECHA BERRY x2 at (25,2) on Route102 (Emerald tree BERRY_TREE_ROUTE_102_PECHA)
#define FLAG_HBERRY_ROUTE103_T1                          FLAG_EXT_GENERAL(1442) // CHERI BERRY x2 at (58,5) on Route103 (Emerald tree BERRY_TREE_ROUTE_103_CHERI_1)
#define FLAG_HBERRY_ROUTE103_T2                          FLAG_EXT_GENERAL(1443) // LEPPA BERRY x2 at (59,5) on Route103 (Emerald tree BERRY_TREE_ROUTE_103_LEPPA)
#define FLAG_HBERRY_ROUTE103_T3                          FLAG_EXT_GENERAL(1444) // CHERI BERRY x2 at (60,5) on Route103 (Emerald tree BERRY_TREE_ROUTE_103_CHERI_2)
#define FLAG_HBERRY_ROUTE104_T1                          FLAG_EXT_GENERAL(1445) // CHERI BERRY x2 at (34,6) on Route104 (Emerald tree BERRY_TREE_ROUTE_104_CHERI_1)
#define FLAG_HBERRY_ROUTE104_T2                          FLAG_EXT_GENERAL(1446) // LEPPA BERRY x2 at (36,6) on Route104 (Emerald tree BERRY_TREE_ROUTE_104_LEPPA)
#define FLAG_HBERRY_ROUTE104_T3                          FLAG_EXT_GENERAL(1447) // ORAN BERRY x2 at (22,41) on Route104 (Emerald tree BERRY_TREE_ROUTE_104_ORAN_2)
#define FLAG_HBERRY_ROUTE104_T4                          FLAG_EXT_GENERAL(1448) // PECHA BERRY x2 at (24,41) on Route104 (Emerald tree BERRY_TREE_ROUTE_104_PECHA)
#define FLAG_HBERRY_ROUTE104_T5                          FLAG_EXT_GENERAL(1449) // ORAN BERRY x2 at (3,23) on Route104 (Emerald tree BERRY_TREE_ROUTE_104_ORAN_1)
#define FLAG_HBERRY_ROUTE104_T6                          FLAG_EXT_GENERAL(1450) // CHERI BERRY x2 at (3,25) on Route104 (Emerald tree BERRY_TREE_ROUTE_104_CHERI_2)
#define FLAG_HBERRY_ROUTE110_T1                          FLAG_EXT_GENERAL(1451) // NANAB BERRY x3 at (5,11) on Route110 (Emerald tree BERRY_TREE_ROUTE_110_NANAB_1)
#define FLAG_HBERRY_ROUTE110_T2                          FLAG_EXT_GENERAL(1452) // NANAB BERRY x3 at (6,11) on Route110 (Emerald tree BERRY_TREE_ROUTE_110_NANAB_2)
#define FLAG_HBERRY_ROUTE110_T3                          FLAG_EXT_GENERAL(1453) // NANAB BERRY x3 at (7,11) on Route110 (Emerald tree BERRY_TREE_ROUTE_110_NANAB_3)
#define FLAG_HBERRY_ROUTE111_T1                          FLAG_EXT_GENERAL(1454) // RAZZ BERRY x3 at (22,5) on Route111 (Emerald tree BERRY_TREE_ROUTE_111_RAZZ_1)
#define FLAG_HBERRY_ROUTE111_T2                          FLAG_EXT_GENERAL(1455) // RAZZ BERRY x3 at (23,5) on Route111 (Emerald tree BERRY_TREE_ROUTE_111_RAZZ_2)
#define FLAG_HBERRY_ROUTE111_T3                          FLAG_EXT_GENERAL(1456) // ORAN BERRY x2 at (18,5) on Route111 (Emerald tree BERRY_TREE_ROUTE_111_ORAN_1)
#define FLAG_HBERRY_ROUTE111_T4                          FLAG_EXT_GENERAL(1457) // ORAN BERRY x2 at (19,5) on Route111 (Emerald tree BERRY_TREE_ROUTE_111_ORAN_2)
#define FLAG_HBERRY_ROUTE112_T1                          FLAG_EXT_GENERAL(1458) // RAWST BERRY x2 at (27,6) on Route112 (Emerald tree BERRY_TREE_ROUTE_112_RAWST_2)
#define FLAG_HBERRY_ROUTE112_T2                          FLAG_EXT_GENERAL(1459) // PECHA BERRY x2 at (28,6) on Route112 (Emerald tree BERRY_TREE_ROUTE_112_PECHA_2)
#define FLAG_HBERRY_ROUTE112_T3                          FLAG_EXT_GENERAL(1460) // PECHA BERRY x2 at (29,6) on Route112 (Emerald tree BERRY_TREE_ROUTE_112_PECHA_1)
#define FLAG_HBERRY_ROUTE112_T4                          FLAG_EXT_GENERAL(1461) // RAWST BERRY x2 at (30,6) on Route112 (Emerald tree BERRY_TREE_ROUTE_112_RAWST_1)
#define FLAG_HBERRY_ROUTE114_T1                          FLAG_EXT_GENERAL(1462) // PERSIM BERRY x2 at (31,43) on Route114 (Emerald tree BERRY_TREE_ROUTE_114_PERSIM_2)
#define FLAG_HBERRY_ROUTE114_T2                          FLAG_EXT_GENERAL(1463) // PERSIM BERRY x2 at (31,44) on Route114 (Emerald tree BERRY_TREE_ROUTE_114_PERSIM_3)
#define FLAG_HBERRY_ROUTE114_T3                          FLAG_EXT_GENERAL(1464) // PERSIM BERRY x2 at (31,45) on Route114 (Emerald tree BERRY_TREE_ROUTE_114_PERSIM_1)
#define FLAG_HBERRY_ROUTE115_T1                          FLAG_EXT_GENERAL(1465) // KELPSY BERRY x2 at (12,5) on Route115 (Emerald tree BERRY_TREE_ROUTE_115_KELPSY_1)
#define FLAG_HBERRY_ROUTE115_T2                          FLAG_EXT_GENERAL(1466) // HONDEW BERRY x2 at (13,5) on Route115 (Emerald tree BERRY_TREE_ROUTE_115_KELPSY_2)
#define FLAG_HBERRY_ROUTE115_T3                          FLAG_EXT_GENERAL(1467) // TAMATO BERRY x2 at (14,5) on Route115 (Emerald tree BERRY_TREE_ROUTE_115_KELPSY_3)
#define FLAG_HBERRY_ROUTE115_T4                          FLAG_EXT_GENERAL(1468) // BLUK BERRY x3 at (31,64) on Route115 (Emerald tree BERRY_TREE_ROUTE_115_BLUK_1)
#define FLAG_HBERRY_ROUTE115_T5                          FLAG_EXT_GENERAL(1469) // BLUK BERRY x3 at (31,65) on Route115 (Emerald tree BERRY_TREE_ROUTE_115_BLUK_2)
#define FLAG_HBERRY_ROUTE116_T1                          FLAG_EXT_GENERAL(1470) // PINAP BERRY x3 at (18,2) on Route116 (Emerald tree BERRY_TREE_ROUTE_116_PINAP_1)
#define FLAG_HBERRY_ROUTE116_T2                          FLAG_EXT_GENERAL(1471) // CHESTO BERRY x2 at (19,2) on Route116 (Emerald tree BERRY_TREE_ROUTE_116_CHESTO_1)
#define FLAG_HBERRY_ROUTE116_T3                          FLAG_EXT_GENERAL(1472) // CHESTO BERRY x2 at (20,2) on Route116 (Emerald tree BERRY_TREE_ROUTE_116_CHESTO_2)
#define FLAG_HBERRY_ROUTE116_T4                          FLAG_EXT_GENERAL(1473) // PINAP BERRY x3 at (21,2) on Route116 (Emerald tree BERRY_TREE_ROUTE_116_PINAP_2)
#define FLAG_HBERRY_ROUTE117_T1                          FLAG_EXT_GENERAL(1474) // WEPEAR BERRY x3 at (41,13) on Route117 (Emerald tree BERRY_TREE_ROUTE_117_WEPEAR_3)
#define FLAG_HBERRY_ROUTE117_T2                          FLAG_EXT_GENERAL(1475) // WEPEAR BERRY x3 at (42,13) on Route117 (Emerald tree BERRY_TREE_ROUTE_117_WEPEAR_2)
#define FLAG_HBERRY_ROUTE117_T3                          FLAG_EXT_GENERAL(1476) // WEPEAR BERRY x3 at (43,13) on Route117 (Emerald tree BERRY_TREE_ROUTE_117_WEPEAR_1)
#define FLAG_HBERRY_ROUTE118_T1                          FLAG_EXT_GENERAL(1477) // SITRUS BERRY x2 at (35,5) on Route118 (Emerald tree BERRY_TREE_ROUTE_118_SITRUS_1)
#define FLAG_HBERRY_ROUTE118_T2                          FLAG_EXT_GENERAL(1478) // SITRUS BERRY x2 at (37,5) on Route118 (Emerald tree BERRY_TREE_ROUTE_118_SITRUS_2)
#define FLAG_HBERRY_ROUTE119_T1                          FLAG_EXT_GENERAL(1479) // POMEG BERRY x2 at (24,5) on Route119 (Emerald tree BERRY_TREE_ROUTE_119_POMEG_1)
#define FLAG_HBERRY_ROUTE119_T2                          FLAG_EXT_GENERAL(1480) // QUALOT BERRY x2 at (25,5) on Route119 (Emerald tree BERRY_TREE_ROUTE_119_POMEG_2)
#define FLAG_HBERRY_ROUTE119_T3                          FLAG_EXT_GENERAL(1481) // GREPA BERRY x2 at (26,5) on Route119 (Emerald tree BERRY_TREE_ROUTE_119_POMEG_3)
#define FLAG_HBERRY_ROUTE119_T4                          FLAG_EXT_GENERAL(1482) // HONDEW BERRY x2 at (8,23) on Route119 (Emerald tree BERRY_TREE_ROUTE_119_HONDEW_1)
#define FLAG_HBERRY_ROUTE119_T5                          FLAG_EXT_GENERAL(1483) // TAMATO BERRY x2 at (9,23) on Route119 (Emerald tree BERRY_TREE_ROUTE_119_HONDEW_2)
#define FLAG_HBERRY_ROUTE119_T6                          FLAG_EXT_GENERAL(1484) // SITRUS BERRY x2 at (29,90) on Route119 (Emerald tree BERRY_TREE_ROUTE_119_SITRUS)
#define FLAG_HBERRY_ROUTE119_T7                          FLAG_EXT_GENERAL(1485) // LEPPA BERRY x2 at (30,90) on Route119 (Emerald tree BERRY_TREE_ROUTE_119_LEPPA)
#define FLAG_HBERRY_ROUTE120_T1                          FLAG_EXT_GENERAL(1486) // WEPEAR BERRY x3 at (4,79) on Route120 (Emerald tree BERRY_TREE_ROUTE_120_WEPEAR)
#define FLAG_HBERRY_ROUTE120_T2                          FLAG_EXT_GENERAL(1487) // PINAP BERRY x3 at (5,79) on Route120 (Emerald tree BERRY_TREE_ROUTE_120_PINAP)
#define FLAG_HBERRY_ROUTE120_T3                          FLAG_EXT_GENERAL(1488) // NANAB BERRY x3 at (6,79) on Route120 (Emerald tree BERRY_TREE_ROUTE_120_NANAB)
#define FLAG_HBERRY_ROUTE120_T4                          FLAG_EXT_GENERAL(1489) // RAZZ BERRY x3 at (7,79) on Route120 (Emerald tree BERRY_TREE_ROUTE_120_RAZZ)
#define FLAG_HBERRY_ROUTE120_T5                          FLAG_EXT_GENERAL(1490) // ASPEAR BERRY x2 at (34,24) on Route120 (Emerald tree BERRY_TREE_ROUTE_120_ASPEAR_1)
#define FLAG_HBERRY_ROUTE120_T6                          FLAG_EXT_GENERAL(1491) // ASPEAR BERRY x2 at (35,24) on Route120 (Emerald tree BERRY_TREE_ROUTE_120_ASPEAR_2)
#define FLAG_HBERRY_ROUTE120_T7                          FLAG_EXT_GENERAL(1492) // ASPEAR BERRY x2 at (36,24) on Route120 (Emerald tree BERRY_TREE_ROUTE_120_ASPEAR_3)
#define FLAG_HBERRY_ROUTE120_T8                          FLAG_EXT_GENERAL(1493) // PECHA BERRY x2 at (9,92) on Route120 (Emerald tree BERRY_TREE_ROUTE_120_PECHA_1)
#define FLAG_HBERRY_ROUTE120_T9                          FLAG_EXT_GENERAL(1494) // PECHA BERRY x2 at (10,92) on Route120 (Emerald tree BERRY_TREE_ROUTE_120_PECHA_2)
#define FLAG_HBERRY_ROUTE120_T10                         FLAG_EXT_GENERAL(1495) // PECHA BERRY x2 at (11,92) on Route120 (Emerald tree BERRY_TREE_ROUTE_120_PECHA_3)
#define FLAG_HBERRY_ROUTE121_T1                          FLAG_EXT_GENERAL(1496) // PERSIM BERRY x2 at (14,2) on Route121 (Emerald tree BERRY_TREE_ROUTE_121_PERSIM)
#define FLAG_HBERRY_ROUTE121_T2                          FLAG_EXT_GENERAL(1497) // ASPEAR BERRY x2 at (15,2) on Route121 (Emerald tree BERRY_TREE_ROUTE_121_ASPEAR)
#define FLAG_HBERRY_ROUTE121_T3                          FLAG_EXT_GENERAL(1498) // RAWST BERRY x2 at (16,2) on Route121 (Emerald tree BERRY_TREE_ROUTE_121_RAWST)
#define FLAG_HBERRY_ROUTE121_T4                          FLAG_EXT_GENERAL(1499) // CHESTO BERRY x2 at (17,2) on Route121 (Emerald tree BERRY_TREE_ROUTE_121_CHESTO)
#define FLAG_HBERRY_ROUTE121_T5                          FLAG_EXT_GENERAL(1500) // NANAB BERRY x3 at (65,14) on Route121 (Emerald tree BERRY_TREE_ROUTE_121_NANAB_1)
#define FLAG_HBERRY_ROUTE121_T6                          FLAG_EXT_GENERAL(1501) // NANAB BERRY x3 at (66,14) on Route121 (Emerald tree BERRY_TREE_ROUTE_121_NANAB_2)
#define FLAG_HBERRY_ROUTE123_T1                          FLAG_EXT_GENERAL(1502) // POMEG BERRY x2 at (11,3) on Route123 (Emerald tree BERRY_TREE_ROUTE_123_POMEG_3)
#define FLAG_HBERRY_ROUTE123_T2                          FLAG_EXT_GENERAL(1503) // POMEG BERRY x2 at (12,3) on Route123 (Emerald tree BERRY_TREE_ROUTE_123_POMEG_4)
#define FLAG_HBERRY_ROUTE123_T3                          FLAG_EXT_GENERAL(1504) // GREPA BERRY x2 at (14,3) on Route123 (Emerald tree BERRY_TREE_ROUTE_123_GREPA_1)
#define FLAG_HBERRY_ROUTE123_T4                          FLAG_EXT_GENERAL(1505) // GREPA BERRY x2 at (15,3) on Route123 (Emerald tree BERRY_TREE_ROUTE_123_GREPA_2)
#define FLAG_HBERRY_ROUTE123_T5                          FLAG_EXT_GENERAL(1506) // LEPPA BERRY x2 at (81,1) on Route123 (Emerald tree BERRY_TREE_ROUTE_123_LEPPA_1)
#define FLAG_HBERRY_ROUTE123_T6                          FLAG_EXT_GENERAL(1507) // LEPPA BERRY x2 at (83,1) on Route123 (Emerald tree BERRY_TREE_ROUTE_123_LEPPA_2)
#define FLAG_HBERRY_ROUTE123_T7                          FLAG_EXT_GENERAL(1508) // HONDEW BERRY x2 at (14,5) on Route123 (Emerald tree BERRY_TREE_ROUTE_123_GREPA_3)
#define FLAG_HBERRY_ROUTE123_T8                          FLAG_EXT_GENERAL(1509) // HONDEW BERRY x2 at (15,5) on Route123 (Emerald tree BERRY_TREE_ROUTE_123_GREPA_4)
#define FLAG_HBERRY_ROUTE123_T9                          FLAG_EXT_GENERAL(1510) // TAMATO BERRY x2 at (17,5) on Route123 (Emerald tree BERRY_TREE_ROUTE_123_QUALOT_2)
#define FLAG_HBERRY_ROUTE123_T10                         FLAG_EXT_GENERAL(1511) // TAMATO BERRY x2 at (18,5) on Route123 (Emerald tree BERRY_TREE_ROUTE_123_QUALOT_3)
#define FLAG_HBERRY_ROUTE123_T11                         FLAG_EXT_GENERAL(1512) // QUALOT BERRY x2 at (17,3) on Route123 (Emerald tree BERRY_TREE_ROUTE_123_QUALOT_4)
#define FLAG_HBERRY_ROUTE123_T12                         FLAG_EXT_GENERAL(1513) // QUALOT BERRY x2 at (18,3) on Route123 (Emerald tree BERRY_TREE_ROUTE_123_QUALOT_1)
#define FLAG_HBERRY_ROUTE123_T13                         FLAG_EXT_GENERAL(1514) // KELPSY BERRY x2 at (11,5) on Route123 (Emerald tree BERRY_TREE_ROUTE_123_POMEG_1)
#define FLAG_HBERRY_ROUTE123_T14                         FLAG_EXT_GENERAL(1515) // KELPSY BERRY x2 at (12,5) on Route123 (Emerald tree BERRY_TREE_ROUTE_123_POMEG_2)
#define FLAG_HBERRY_ROUTE123_T15                         FLAG_EXT_GENERAL(1516) // PECHA BERRY x2 at (109,13) on Route123 (Emerald tree BERRY_TREE_ROUTE_123_PECHA)
#define FLAG_HBERRY_ROUTE123_T16                         FLAG_EXT_GENERAL(1517) // SITRUS BERRY x2 at (110,13) on Route123 (Emerald tree BERRY_TREE_ROUTE_123_SITRUS)
#define FLAG_HBERRY_ROUTE123_T17                         FLAG_EXT_GENERAL(1518) // RAWST BERRY x2 at (111,13) on Route123 (Emerald tree BERRY_TREE_ROUTE_123_RAWST)
#define FLAG_HBERRY_FLOWERSHOP_PAIL_GIRL                 FLAG_EXT_GENERAL(1519) // the Wailmer Pail girl at the Pretty Petal flower shop has given her SITRUS BERRY
#define FLAG_SPACE_SEEN_LAUNCH_INTRO                 FLAG_EXT_GENERAL(1804) // the Space Center scientist has explained the launch once

#define FLAG_HIDE_PALLET_MOM                         FLAG_EXT_GENERAL(1860) // Mom's outdoor object for the RUNNING SHOES scene in Pallet Town (hidden except during it)
#define FLAG_KURT_TOLD_STORY                         FLAG_EXT_GENERAL(1861) // Kurt has told the SLOWPOKE WELL story once; later talks go straight to his BALL shop
#define FLAG_HIDE_RADIO_TOWER_CIVILIANS              FLAG_EXT_GENERAL(1862) // v3-emptysweep: Radio Tower civilians (hidden only while Team Rocket holds the tower, VAR_ROCKET_ARC 3..5)
#define FLAG_GOT_ROUTE43_GATE_TM                     FLAG_EXT_GENERAL(1863) // v3-emptysweep: the Route 43 gate officer's TM36 (Crystal's SLUDGE BOMB gift), once
#define FLAG_HIDE_MAHOGANY_SHOP_GRANNY               FLAG_EXT_GENERAL(1880) // the old owner (shown only once VAR_ROCKET_ARC >= 3)
#define FLAG_HIDE_MAHOGANY_SHOP_ROCKETS              FLAG_EXT_GENERAL(1881) // the disguised Rocket pharmacist + black belt (shown while VAR_ROCKET_ARC < 3)
#define FLAG_SOLVED_KABUTO_PUZZLE                    FLAG_EXT_GENERAL(1890) // Ruins of Alph: the Kabuto chamber slide puzzle is solved (floor hole open + reward room door opens)
#define FLAG_SOLVED_OMANYTE_PUZZLE                   FLAG_EXT_GENERAL(1891)
#define FLAG_SOLVED_AERODACTYL_PUZZLE                FLAG_EXT_GENERAL(1892)
#define FLAG_SOLVED_HOOH_PUZZLE                      FLAG_EXT_GENERAL(1893)
#define FLAG_GOT_TM26_ROUTE26                        FLAG_EXT_GENERAL(2024) // Route 26 house resident gave TM26 Earthquake (one-time)

// ---- v3-legend-scenes flags (FLAG_EXT_GENERAL 2000..2047): "this legendary's full entrance scene has played once"; later tries get the short version ----
#define FLAG_LSCENE_RAIKOU                           FLAG_EXT_GENERAL(2000)
#define FLAG_LSCENE_ENTEI                            FLAG_EXT_GENERAL(2001)
#define FLAG_LSCENE_HOOH                             FLAG_EXT_GENERAL(2002)
#define FLAG_LSCENE_LUGIA                            FLAG_EXT_GENERAL(2003)
#define FLAG_LSCENE_DEOXYS                           FLAG_EXT_GENERAL(2004)
#define FLAG_LSCENE_CELEBI                           FLAG_EXT_GENERAL(2005)
#define FLAG_LSCENE_JIRACHI                          FLAG_EXT_GENERAL(2006)

// ---- v3-jmisc (FLAG_EXT_GENERAL 2080..2099): hidden items, Root/Claw fossil pick ----
#define FLAG_JHID_LAKEOFRAGE_01                      FLAG_EXT_GENERAL(1660) // hidden FULL_RESTORE
#define FLAG_JHID_LAKEOFRAGE_02                      FLAG_EXT_GENERAL(1661) // hidden RARE_CANDY
#define FLAG_JHID_LAKEOFRAGE_03                      FLAG_EXT_GENERAL(1662) // hidden MAX_POTION
#define FLAG_JHID_DRAGONSDEN_CAVERN_01               FLAG_EXT_GENERAL(1663) // hidden REVIVE
#define FLAG_JHID_DRAGONSDEN_CAVERN_02               FLAG_EXT_GENERAL(1664) // hidden MAX_ELIXIR
#define FLAG_JHID_DRAGONSDEN_CAVERN_03               FLAG_EXT_GENERAL(1665) // hidden CALCIUM
#define FLAG_JFOSSIL_CHOSE_ROOT                      FLAG_EXT_GENERAL(1666) // Mirage Tower 4F: took the ROOT FOSSIL
#define FLAG_JFOSSIL_CHOSE_CLAW                      FLAG_EXT_GENERAL(1667) // Mirage Tower 4F: took the CLAW FOSSIL
#define FLAG_JFOSSIL_MIRAGE_GONE                     FLAG_EXT_GENERAL(1668) // the Mirage Tower has sunk into the sand for good
#define FLAG_HIDE_JFOSSIL_4F_ROOT                    FLAG_EXT_GENERAL(1669) // object hide: 4F ROOT FOSSIL
#define FLAG_HIDE_JFOSSIL_4F_CLAW                    FLAG_EXT_GENERAL(1670) // object hide: 4F CLAW FOSSIL
#define FLAG_HIDE_JFOSSIL_UNDERPASS                  FLAG_EXT_GENERAL(1671) // object hide: Desert Underpass fossil (shown once a 4F fossil was taken)
#define FLAG_JFOSSIL_UNDERPASS_TAKEN                 FLAG_EXT_GENERAL(1672) // the Desert Underpass fossil was picked up
#define FLAG_JFOSSIL_DEVON_WAIT                      FLAG_EXT_GENERAL(1673) // Devon Corp 2F: fossil handed over, regenerating
#define FLAG_JFOSSIL_DEVON_READY                     FLAG_EXT_GENERAL(1674) // Devon Corp 2F: fossil #Pokemon is ready to collect
#define FLAG_JFOSSIL_DEVON_CLAW                      FLAG_EXT_GENERAL(1675) // Devon Corp 2F: the fossil being revived is CLAW (clear = ROOT)

// v3 Route 39 Moomoo quest (branch v3-moomoo, Crystal Route39Barn/Farmhouse): FLAG_EXT_GENERAL(2031)..(2033), VAR_EXT(120)
#define FLAG_HEALED_MOOMOO                   FLAG_EXT_GENERAL(2031) // MOOMOO the MILTANK was fed 7 ORAN BERRIES and is healthy again
#define FLAG_TALKED_TO_FARMER_ABOUT_MOOMOO   FLAG_EXT_GENERAL(2032) // the farmer explained the sick MILTANK (lets you feed her)
#define FLAG_GOT_TM_FROM_MOOMOO_FARM         FLAG_EXT_GENERAL(2033) // the farmer's wife gave TM44 REST (Crystal gave TM13 SNORE; no Snore TM here)
// v3 Union Cave B2F Lapras (branch v3-lapras): always in the water, no weekday check
#define FLAG_JOHTO_GOT_ODD_EGG               FLAG_EXT_GENERAL(2035) // Route 34 house: old man gave the ODD EGG (random baby)
#define FLAG_FOUGHT_UNION_LAPRAS             FLAG_EXT_GENERAL(2034) // LAPRAS was knocked out or caught (it never returns); running leaves it in the water
// v3 scene restores (sceneB): FLAG_EXT_GENERAL(1730)..(1759) are ours
#define FLAG_ITEM_DRAGONS_DEN_DRAGON_FANG  FLAG_EXT_GENERAL(1730) // Dragon's Den item ball
#define FLAG_ITEM_DRAGONS_DEN_MAX_POTION   FLAG_EXT_GENERAL(1731) // Dragon's Den item ball
#define FLAG_ITEM_DRAGONS_DEN_PP_MAX       FLAG_EXT_GENERAL(1732) // Dragon's Den item ball
#define FLAG_DRAGON_SHRINE_QUIZ_PASSED     FLAG_EXT_GENERAL(1733) // the Elder's questions are done (his approval; Elder 2/3 lines switch to past tense)
#define FLAG_DRAGON_SHRINE_QUIZ_WRONG      FLAG_EXT_GENERAL(1734) // at least one answer needed a second try (no EXTREMESPEED on the DRATINI)
#define FLAG_DRAGON_SHRINE_GOT_DRATINI     FLAG_EXT_GENERAL(1735) // the Elder's DRATINI was handed over
#define FLAG_HAIRCUT_DONE_THIS_VISIT       FLAG_EXT_GENERAL(1736) // Goldenrod Underground: one haircut per visit (cleared by the map's OnTransition)
#define FLAG_GOT_HIDDEN_POWER_TM           FLAG_EXT_GENERAL(1737) // Lake of Rage meditating man gave TM10
#define FLAG_LAKE_GURU_TOLD_HISTORY        FLAG_EXT_GENERAL(1738) // Lake of Rage Fishing Guru gave his lake history speech once
#define FLAG_HIDE_LAKE_RAGE_GIOVANNI_REVEAL FLAG_EXT_GENERAL(1739) // Giovanni without the disguise (Lake of Rage reveal)

// ---- v3-npc flags (FLAG_EXT_GENERAL 256..383) BEGIN ----
#define FLAG_JNPC_AZALEATOWN_HOUSE1_APPRENTICE       FLAG_EXT_GENERAL(256)
#define FLAG_JNPC_CHERRYGROVE_FISHERMAN              FLAG_EXT_GENERAL(257)
#define FLAG_JNPC_OLIVINEHOUSE3_FISHER               FLAG_EXT_GENERAL(258)
#define FLAG_JNPC_ROUTE27_WOMAN                      FLAG_EXT_GENERAL(259)
#define FLAG_JNPC_ROUTE28_CELEBRITY                  FLAG_EXT_GENERAL(260)
#define FLAG_JNPC_ROUTE30_BERRYMAN                   FLAG_EXT_GENERAL(261)
#define FLAG_JNPC_ROUTE32_ROAR                       FLAG_EXT_GENERAL(262)
#define FLAG_JNPC_ROUTE39FARM_FARMERF                FLAG_EXT_GENERAL(263)
// ---- v3-npc flags END ----

#endif // GUARD_CONSTANTS_FLAGS_H
