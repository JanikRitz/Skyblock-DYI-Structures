scoreboard players set #size sb.be 0
scoreboard players set #left sb.be -1
execute if score #left sb.be matches -1 unless block ^1 ^-2 ^ #skyblock:beach_open run scoreboard players set #left sb.be 0
execute if score #left sb.be matches -1 unless block ^2 ^-2 ^ #skyblock:beach_open run scoreboard players set #left sb.be 1
execute if score #left sb.be matches -1 unless block ^3 ^-2 ^ #skyblock:beach_open run scoreboard players set #left sb.be 2
execute if score #left sb.be matches -1 unless block ^4 ^-2 ^ #skyblock:beach_open run scoreboard players set #left sb.be 3
execute if score #left sb.be matches -1 unless block ^5 ^-2 ^ #skyblock:beach_open run scoreboard players set #left sb.be 4
execute if score #left sb.be matches -1 unless block ^6 ^-2 ^ #skyblock:beach_open run scoreboard players set #left sb.be 5
execute if score #left sb.be matches -1 unless block ^7 ^-2 ^ #skyblock:beach_open run scoreboard players set #left sb.be 6
execute if score #left sb.be matches -1 unless block ^8 ^-2 ^ #skyblock:beach_open run scoreboard players set #left sb.be 7
execute if score #left sb.be matches -1 unless block ^9 ^-2 ^ #skyblock:beach_open run scoreboard players set #left sb.be 8
execute if score #left sb.be matches -1 unless block ^10 ^-2 ^ #skyblock:beach_open run scoreboard players set #left sb.be 9
execute if score #left sb.be matches -1 unless block ^11 ^-2 ^ #skyblock:beach_open run scoreboard players set #left sb.be 10
execute if score #left sb.be matches -1 unless block ^12 ^-2 ^ #skyblock:beach_open run scoreboard players set #left sb.be 11
execute if score #left sb.be matches -1 unless block ^13 ^-2 ^ #skyblock:beach_open run scoreboard players set #left sb.be 12
execute if score #left sb.be matches -1 unless block ^14 ^-2 ^ #skyblock:beach_open run scoreboard players set #left sb.be 13
execute if score #left sb.be matches -1 unless block ^15 ^-2 ^ #skyblock:beach_open run scoreboard players set #left sb.be 14
function skyblock:beach/generated/shore_left
scoreboard players set #right sb.be -1
execute if score #right sb.be matches -1 unless block ^-1 ^-2 ^ #skyblock:beach_open run scoreboard players set #right sb.be 0
execute if score #right sb.be matches -1 unless block ^-2 ^-2 ^ #skyblock:beach_open run scoreboard players set #right sb.be 1
execute if score #right sb.be matches -1 unless block ^-3 ^-2 ^ #skyblock:beach_open run scoreboard players set #right sb.be 2
execute if score #right sb.be matches -1 unless block ^-4 ^-2 ^ #skyblock:beach_open run scoreboard players set #right sb.be 3
execute if score #right sb.be matches -1 unless block ^-5 ^-2 ^ #skyblock:beach_open run scoreboard players set #right sb.be 4
execute if score #right sb.be matches -1 unless block ^-6 ^-2 ^ #skyblock:beach_open run scoreboard players set #right sb.be 5
execute if score #right sb.be matches -1 unless block ^-7 ^-2 ^ #skyblock:beach_open run scoreboard players set #right sb.be 6
execute if score #right sb.be matches -1 unless block ^-8 ^-2 ^ #skyblock:beach_open run scoreboard players set #right sb.be 7
execute if score #right sb.be matches -1 unless block ^-9 ^-2 ^ #skyblock:beach_open run scoreboard players set #right sb.be 8
execute if score #right sb.be matches -1 unless block ^-10 ^-2 ^ #skyblock:beach_open run scoreboard players set #right sb.be 9
execute if score #right sb.be matches -1 unless block ^-11 ^-2 ^ #skyblock:beach_open run scoreboard players set #right sb.be 10
execute if score #right sb.be matches -1 unless block ^-12 ^-2 ^ #skyblock:beach_open run scoreboard players set #right sb.be 11
execute if score #right sb.be matches -1 unless block ^-13 ^-2 ^ #skyblock:beach_open run scoreboard players set #right sb.be 12
execute if score #right sb.be matches -1 unless block ^-14 ^-2 ^ #skyblock:beach_open run scoreboard players set #right sb.be 13
execute if score #right sb.be matches -1 unless block ^-15 ^-2 ^ #skyblock:beach_open run scoreboard players set #right sb.be 14
function skyblock:beach/generated/shore_right
scoreboard players set #far sb.be -1
execute if score #far sb.be matches -1 unless block ^ ^-2 ^1 #skyblock:beach_open run scoreboard players set #far sb.be 0
execute if score #far sb.be matches -1 unless block ^ ^-2 ^2 #skyblock:beach_open run scoreboard players set #far sb.be 1
execute if score #far sb.be matches -1 unless block ^ ^-2 ^3 #skyblock:beach_open run scoreboard players set #far sb.be 2
execute if score #far sb.be matches -1 unless block ^ ^-2 ^4 #skyblock:beach_open run scoreboard players set #far sb.be 3
execute if score #far sb.be matches -1 unless block ^ ^-2 ^5 #skyblock:beach_open run scoreboard players set #far sb.be 4
scoreboard players set #depth sb.be -1
execute if score #depth sb.be matches -1 unless block ^ ^-2 ^ #skyblock:beach_open run scoreboard players set #depth sb.be 0
execute if score #depth sb.be matches -1 unless block ^ ^-3 ^ #skyblock:beach_open run scoreboard players set #depth sb.be 1
execute if score #depth sb.be matches -1 unless block ^ ^-4 ^ #skyblock:beach_open run scoreboard players set #depth sb.be 2
execute if score #depth sb.be matches -1 unless block ^ ^-5 ^ #skyblock:beach_open run scoreboard players set #depth sb.be 3
execute if score #depth sb.be matches -1 unless block ^ ^-6 ^ #skyblock:beach_open run scoreboard players set #depth sb.be 4
execute if score #depth sb.be matches -1 unless block ^ ^-7 ^ #skyblock:beach_open run scoreboard players set #depth sb.be 5
scoreboard players set #rows sb.be -1
execute if score #rows sb.be matches -1 unless block ^ ^-2 ^-2 #skyblock:beach_shore run scoreboard players set #rows sb.be 0
execute if score #rows sb.be matches -1 unless block ^ ^-2 ^-3 #skyblock:beach_shore run scoreboard players set #rows sb.be 1
execute if score #rows sb.be matches -1 unless block ^ ^-2 ^-4 #skyblock:beach_shore run scoreboard players set #rows sb.be 2
execute if score #rows sb.be matches -1 unless block ^ ^-2 ^-5 #skyblock:beach_shore run scoreboard players set #rows sb.be 3
execute if score #rows sb.be matches -1 unless block ^ ^-2 ^-6 #skyblock:beach_shore run scoreboard players set #rows sb.be 4
execute if score #rows sb.be matches -1 unless block ^ ^-2 ^-7 #skyblock:beach_shore run scoreboard players set #rows sb.be 5
execute if score #rows sb.be matches -1 unless block ^ ^-2 ^-8 #skyblock:beach_shore run scoreboard players set #rows sb.be 6
execute if score #far sb.be matches -1 if block ^ ^-2 ^5 minecraft:water[level=0] run scoreboard players set #size sb.be 1
execute if score #depth sb.be matches -1 if block ^ ^-7 ^ minecraft:water[level=0] run scoreboard players set #size sb.be 1
execute if score #far sb.be matches -1 run function skyblock:beach/generated/open_sea
execute if score #far sb.be matches ..0 run scoreboard players set #far sb.be 1
execute if score #depth sb.be matches ..2 run scoreboard players set #depth sb.be 3
execute if score #rows sb.be matches -1 run scoreboard players set #rows sb.be 6
execute if score #rows sb.be matches ..2 run scoreboard players set #rows sb.be 3
function skyblock:beach/generated/width
execute if score #width sb.be matches 15.. run function skyblock:beach/generated/too_wide
