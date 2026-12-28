execute store success score #camp_bound sb.camp run summon minecraft:marker ~ ~ ~ {Tags:["sb.camp.chest"]}
execute if score #camp_bound sb.camp matches 1 run tag @s add sb.camp.bound
