# A finished build that waits for an earlier milestone activates by itself later.
$execute if score #quiet sb.pv matches 0 run title @s actionbar {"text":"$(text)","color":"yellow"}
$function skyblock:preview/keep {site:"$(site)"}
