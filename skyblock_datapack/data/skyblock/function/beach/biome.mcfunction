# Biome borders blur by a few blocks, so four shifted copies add a margin around the pond.
# This fails harmlessly until the world was reopened with the new biome.
$execute positioned ^3 ^2 ^3 run fillbiome ^$(left) ^$(seabed) ^$(far) ^$(right) ^ ^$(back) skyblock:beach
$execute positioned ^3 ^2 ^-3 run fillbiome ^$(left) ^$(seabed) ^$(far) ^$(right) ^ ^$(back) skyblock:beach
$execute positioned ^-3 ^2 ^3 run fillbiome ^$(left) ^$(seabed) ^$(far) ^$(right) ^ ^$(back) skyblock:beach
$execute positioned ^-3 ^2 ^-3 run fillbiome ^$(left) ^$(seabed) ^$(far) ^$(right) ^ ^$(back) skyblock:beach
$execute positioned ^ ^-3 ^ run fillbiome ^$(left) ^$(seabed) ^$(far) ^$(right) ^ ^$(back) skyblock:beach
