# Skyblock DIY Structures

<img src="skyblock_datapack/pack.png" alt="The starting island with a tent, a campfire and an oak tree" width="260" align="right">

A vanilla Skyblock datapack for **Minecraft Java Edition 26.3** in which you unlock the world by
rebuilding it. You start on a small island with a tent, a tree and a cold campfire. Build a
structure yourself, block by block, and the datapack brings it to life: stone turns into ore,
animals move into their pens, and the sea grinds cobblestone into sand.

- **No mods or resource pack.** Only vanilla blocks, items and mobs.
- **Build it yourself.** Structures are checked, not generated for you.
- **Guidance in the game.** The *Skyblock Guide* advancement tab gives hints, and most unfinished
  builds mark their missing blocks.
- **Renewable by design.** The [planned progression](research/ItemProgression.md) has a route to
  all 1534 obtainable vanilla items.

> [!NOTE]
> This is a work in progress. The starting island and the first Overworld tier are playable. Later
> tiers, including the Nether and the End, are designed but not implemented yet.

## Structures

These six kinds of structures are playable. Click an image for the full blueprint with materials
and every layer. The drawings are schematics, not screenshots.

<table>
  <tr>
    <td align="center" width="33%">
      <a href="https://janikritz.github.io/Skyblock-DYI-Structures/research/structures/camp-preview.html"><img src="docs/previews/camp.svg" alt="Restored camp on the starting island" width="260"></a><br>
      <strong>Abandoned Camp</strong><br>
      Relight the camp for lava, ice and a sapling.
    </td>
    <td align="center" width="33%">
      <a href="https://janikritz.github.io/Skyblock-DYI-Structures/research/structures/mineshaft-preview.html"><img src="docs/previews/mineshaft.svg" alt="Cutaway of the mineshaft tunnel" width="260"></a><br>
      <strong>Mineshaft</strong><br>
      Its stone slowly turns into coal and iron ore.
    </td>
    <td align="center" width="33%">
      <a href="https://janikritz.github.io/Skyblock-DYI-Structures/research/structures/pasture-previews.html"><img src="docs/previews/pasture-cow.svg" alt="Cow pasture with its porch and trough" width="260"></a><br>
      <strong>Animal Pastures</strong><br>
      Six different pens, each bringing a pair of animals.
    </td>
  </tr>
  <tr>
    <td align="center">
      <a href="https://janikritz.github.io/Skyblock-DYI-Structures/research/structures/village-preview.html"><img src="docs/previews/village.svg" alt="Village house with farm plot and meeting place" width="260"></a><br>
      <strong>Village</strong><br>
      Two villagers move in, with four professions to choose from.
    </td>
    <td align="center">
      <a href="https://janikritz.github.io/Skyblock-DYI-Structures/research/structures/beach-preview.html"><img src="docs/previews/beach.svg" alt="Beach with a pond and a dock" width="260"></a><br>
      <strong>Beach</strong><br>
      Turtles, fish, and cobblestone eroding to sand, gravel and clay.
    </td>
    <td align="center">
      <a href="https://janikritz.github.io/Skyblock-DYI-Structures/research/structures/trail-ruins-preview.html"><img src="docs/previews/trail-ruins.svg" alt="Trail ruins with a tower, a room and a road" width="260"></a><br>
      <strong>Trail Ruins</strong><br>
      Gravel turns suspicious; brush it for sherds and trims.
    </td>
  </tr>
</table>

<details>
<summary><strong>Look inside the structures</strong></summary>

| Camp | Village house |
| :---: | :---: |
| <img src="docs/previews/camp-cutaway.svg" alt="Camp without the tent roof and leaves" width="260"> | <img src="docs/previews/village-cutaway.svg" alt="Village house without its roof and front walls" width="260"> |

| Beach | Trail ruins |
| :---: | :---: |
| <img src="docs/previews/beach-cutaway.svg" alt="Beach without its front banks" width="260"> | <img src="docs/previews/trail-ruins-cutaway.svg" alt="Trail ruins without the front walls of the room" width="260"> |

</details>

<details>
<summary><strong>See the other five pastures</strong></summary>

| Pig | Sheep | Chicken |
| :---: | :---: | :---: |
| <img src="docs/previews/pasture-pig.svg" alt="Pig pasture" width="260"> | <img src="docs/previews/pasture-sheep.svg" alt="Sheep pasture" width="260"> | <img src="docs/previews/pasture-chicken.svg" alt="Chicken pasture" width="260"> |

| Horse | Donkey |
| :---: | :---: |
| <img src="docs/previews/pasture-horse.svg" alt="Horse pasture" width="260"> | <img src="docs/previews/pasture-donkey.svg" alt="Donkey pasture" width="260"> |

</details>

## Installation

The datapack replaces the Overworld's terrain, so add it while **creating a new world**.

1. Download this repository with **Code > Download ZIP** and extract it, or clone it.
2. In Minecraft 26.3, choose **Create New World > More > Data Packs**.
3. Drag the `skyblock_datapack` folder onto the window and move the pack to **Selected**.
4. Create the world. You start on the island.

To get a single zip file for sharing or for a server, run `.\package.ps1` in PowerShell. It
writes `dist\empty_world_skyblock.zip`.

## First steps

1. Break the cold campfire for charcoal and save three logs to craft a new one.
2. Put down a crafting table near the tent, keep the red cushion and the chest where they are, and
   place the campfire where the old one was. The chest receives a lava bucket, an ice block and an
   oak sapling.
3. Build a cobblestone generator, and collect iron nuggets from zombies.
4. Build your first pasture, mineshaft or beach. A pasture leads to the village; a mineshaft and
   a beach lead to the trail ruins.

The [player guide](skyblock_datapack/README.md) explains the rules and rewards of every structure.

## Roadmap

| Tier | Main line | Status |
| --- | --- | --- |
| 0 - Starter island | Abandoned Camp | Playable |
| 1 - Early Overworld | Pastures, Mineshaft, Beach, Village, Trail Ruins | Playable, being playtested |
| 2 - Developed Overworld | Mineshaft Depths, Trial Chambers, Village Professions | Designed |
| 3 - Advanced Overworld | Deep Dark, Pale Garden, Dripstone Cave, Ruined Portal | Designed |
| 4 - Nether | Nether Wastes, Blaze Spawner, Fortress Crossroads, Bastion | Designed |
| 5 - End | Stronghold, The End, End City | Designed |

Optional biomes and structures add more in most tiers. See the [plan](PLAN.md) for the design and the
[tasks](TASKS.md) for open work.

## Development

| Path | Contents |
| --- | --- |
| [`skyblock_datapack/`](skyblock_datapack) | The datapack |
| [`research/`](research) | Structure ideas, item progression and experiments |
| [`tools/`](tools) | Python generators, the progression checker and tests |
| [`tests/`](tests) | GameTests that run in a real Minecraft server |
| [`docs/previews/`](docs/previews) | Generated images for this page |

The tools need Python 3.11 or newer and no extra packages. Common commands:

```powershell
python tools/progression.py       # check that every item stays obtainable
python tools/gametest.py          # test the structures; needs a local Minecraft 26.3 installation
python tools/readme_previews.py   # update the images above after changing a blueprint
```

Do not edit files in `generated` folders by hand; change and rerun their generator instead. All
commands are listed in the [progression notes](research/progression/README.md#running-the-tool).

## License

[MIT](LICENSE): use, change and share it freely, as long as you keep the license notice.

The biome files in [`data/minecraft/worldgen/biome/`](skyblock_datapack/data/minecraft/worldgen/biome)
are based on another Skyblock datapack and on vanilla Minecraft data, so this license does not cover
them. This project is not affiliated with Mojang or Microsoft.
