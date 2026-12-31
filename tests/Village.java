import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;
import java.util.Set;
import java.util.TreeSet;
import net.minecraft.advancements.triggers.CriteriaTriggers;
import net.minecraft.core.BlockPos;
import net.minecraft.gametest.framework.GameTestHelper;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.Container;
import net.minecraft.world.entity.npc.villager.Villager;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.level.ChunkPos;
import net.minecraft.world.level.GameType;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.Vec3;

class Village extends SkyblockTests {
    private static final Set<String> JOBS = Set.of("farmer", "fisherman", "shepherd", "fletcher");
    private static final BlockPos YARD = new BlockPos(270, 150, 110);

    record House(String name, int turns, BlockPos door, BlockPos outside, BlockPos inside, BlockPos center,
                 BlockPos bell, BlockPos chest, BlockPos wall, BlockPos bed) {
    }

    private static List<House> houses() {
        var houses = new ArrayList<House>();
        try {
            for (String line : Files.readAllLines(Path.of("houses.txt"))) {
                String[] part = line.split(" ");
                var pos = new BlockPos[8];
                for (int i = 0; i < pos.length; i++) {
                    pos[i] = new BlockPos(Integer.parseInt(part[2 + 3 * i]), Integer.parseInt(part[3 + 3 * i]),
                        Integer.parseInt(part[4 + 3 * i]));
                }
                houses.add(new House(part[0], Integer.parseInt(part[1]), pos[0], pos[1], pos[2], pos[3], pos[4],
                    pos[5], pos[6], pos[7]));
            }
        } catch (IOException e) {
            throw new RuntimeException(e);
        }
        return houses;
    }

    private static House house(List<House> houses, String name) {
        return houses.stream().filter(house -> house.name.equals(name)).findFirst().orElseThrow();
    }

    private static void hangDoor(GameTestHelper test, ServerPlayer player, House house, boolean fromInside) {
        var level = test.getLevel();
        level.setBlockAndUpdate(house.door, Blocks.AIR.defaultBlockState());
        level.setBlockAndUpdate(house.door.above(), Blocks.AIR.defaultBlockState());
        placeLookingAt(player, Vec3.atBottomCenterOf(fromInside ? house.inside : house.outside),
            Vec3.atBottomCenterOf(house.door), Items.OAK_DOOR);
        test.assertTrue(level.getBlockState(house.door).is(Blocks.OAK_DOOR), "door hung on " + house.name);
        player.teleportTo(house.outside.getX() + 0.5, house.outside.getY(), house.outside.getZ() + 0.5);
    }

    private static int score(GameTestHelper test, String holder) {
        return score(test, holder, "sb.vi");
    }

    private static List<Villager> villagers(GameTestHelper test, BlockPos center, double radius) {
        return test.getLevel().getEntitiesOfClass(Villager.class, new AABB(center).inflate(radius));
    }

    private static String job(Villager villager) {
        return villager.getVillagerData().profession().unwrapKey().orElseThrow().identifier().getPath();
    }

    private static int filled(GameTestHelper test, House house) {
        var chest = (Container) test.getLevel().getBlockEntity(house.chest);
        int filled = 0;
        for (int slot = 0; slot < chest.getContainerSize(); slot++) if (!chest.getItem(slot).isEmpty()) filled++;
        return filled;
    }

    @SuppressWarnings("removal")
    static void test(GameTestHelper test) {
        var level = test.getLevel();
        var player = test.makeMockServerPlayerInLevel();
        player.setGameMode(GameType.SURVIVAL);
        var houses = houses();
        var first = house(houses, "house_0");
        var bad = house(houses, "bad");
        var far = house(houses, "far");
        var before = new int[1];
        houses.forEach(house -> command(test, "function skyblock_test:" + house.name));

        test.startSequence().thenWaitUntil(() -> {
            for (var house : houses) {
                test.assertTrue(level.areEntitiesLoaded(ChunkPos.pack(house.door)), "entities not loaded");
            }
        }).thenExecute(() -> {
            command(test, "scoreboard players set #first sb.pa 0");
            command(test, "scoreboard players set #founded sb.vi 0");
            hangDoor(test, player, first, false);
            test.assertTrue(score(test, "#best") == 0 && score(test, "#founded") == 0, "a pasture comes first");
            command(test, "scoreboard players set #first sb.pa 1");

            // One wall block and one bed are missing.
            hangDoor(test, player, bad, false);
            test.assertTrue(score(test, "#best") == 2 && score(test, "#best_id") == bad.turns
                && score(test, "#wall") == 1 && score(test, "#bed_miss") == 1, "missing parts are reported, not "
                + score(test, "#best"));

            for (int slot = 0; slot < 19; slot++) {
                command(test, "item replace block " + first.chest.getX() + " " + first.chest.getY() + " "
                    + first.chest.getZ() + " container." + slot + " with minecraft:stone");
            }
            hangDoor(test, player, first, false);
            test.assertTrue(score(test, "#best") == 1 && score(test, "#chest_miss") == 1, "chest needs free slots");
            test.assertTrue(villagers(test, first.center, 40).isEmpty(), "no villagers yet");
            ((Container) level.getBlockEntity(first.chest)).clearContent();

            hangDoor(test, player, first, false);
            test.assertTrue(score(test, "#founded") == 1, "village founded, misses " + score(test, "#best"));
            var settlers = villagers(test, first.center, 1.5);
            test.assertTrue(settlers.size() == 2, "two villagers in the house, found " + settlers.size());
            test.assertTrue(level.getBlockState(first.bell).is(Blocks.BELL), "bell on its stand");
            test.assertTrue(filled(test, first) > 0, "house loot in the chest");
            test.assertTrue(done(test, player, "village/plans") && done(test, player, "village/first"), "advancements");

            before[0] = filled(test, first);
            hangDoor(test, player, first, true);
            test.assertTrue(villagers(test, first.center, 48).size() == 2 && filled(test, first) == before[0],
                "hanging the door again gives nothing");

            for (int turns = 1; turns < 4; turns++) {
                var house = house(houses, "house_" + turns);
                hangDoor(test, player, house, turns == 2);
                test.assertTrue(score(test, "#best") == 0 && score(test, "#best_id") == turns,
                    house.name + ": misses " + score(test, "#best") + " in rotation " + score(test, "#best_id"));
                test.assertTrue(level.getBlockState(house.bell).isAir() && filled(test, house) == 0,
                    "later houses give no bell or loot");
            }
            test.assertTrue(villagers(test, first.center, 48).size() == 2, "later houses nearby add no villagers");

            hangDoor(test, player, far, false);
            test.assertTrue(villagers(test, far.center, 1.5).size() == 2, "a house without villagers is resettled");
            villagers(test, far.center, 1.5).forEach(Villager::discard);
            hangDoor(test, player, far, false);
            test.assertTrue(villagers(test, far.center, 1.5).size() == 2, "lost villagers can be replaced");

            test.assertTrue(markers(test, bad.door, "sb.pv").size() == 1, "unfinished house keeps its preview");
            set(test, bad.wall, Blocks.OAK_PLANKS);
            command(test, "setblock " + bad.bed.getX() + " " + bad.bed.getY() + " " + bad.bed.getZ()
                + " minecraft:red_bed[part=head]");
            hangDoor(test, player, first, false);
            player.teleportTo(bad.outside.getX(), bad.outside.getY(), bad.outside.getZ());
            command(test, "function skyblock:preview/tick");
            test.assertTrue(score(test, "#best") == 0 && markers(test, bad.door, "sb.pv").isEmpty(),
                "a finished house ends its preview, misses " + score(test, "#best"));

            // Every job site in the open, with more villagers than unlocked jobs.
            int x = YARD.getX();
            int z = YARD.getZ();
            command(test, "fill " + x + " 149 " + z + " " + (x + 12) + " 149 " + (z + 6) + " minecraft:stone");
            var sites = List.of("composter", "barrel", "loom", "fletching_table", "lectern", "smithing_table",
                "blast_furnace", "stonecutter", "cartography_table", "cauldron", "smoker", "grindstone", "brewing_stand");
            for (int i = 0; i < sites.size(); i++) {
                command(test, "setblock " + (x + i) + " 150 " + z + " minecraft:" + sites.get(i));
            }
            for (int i = 0; i < 9; i++) command(test, "summon minecraft:villager " + (x + 2 + i) + " 150 " + (z + 3));
            command(test, "time set day");
        }).thenWaitUntil(() -> {
            test.assertTrue(villagers(test, first.center, 16).stream().anyMatch(v -> job(v).equals("farmer")),
                "a settler takes the composter");
            var jobs = new TreeSet<String>();
            villagers(test, YARD.offset(6, 0, 3), 9).forEach(villager -> jobs.add(job(villager)));
            test.assertTrue(jobs.containsAll(JOBS), "unlocked jobs are taken: " + jobs);
        }).thenIdle(400).thenExecute(() -> {
            var jobs = new TreeSet<String>();
            villagers(test, YARD.offset(6, 0, 3), 20).forEach(villager -> jobs.add(job(villager)));
            jobs.remove("none");
            test.assertTrue(jobs.equals(JOBS), "only the four village jobs are open: " + jobs);
            System.out.println("village jobs: " + jobs);

            test.assertTrue(!done(test, player, "village/jobs"), "no trades yet");
            villagers(test, YARD.offset(6, 0, 3), 20).stream().filter(v -> job(v).equals("farmer")).forEach(
                villager -> CriteriaTriggers.TRADE.trigger(player, villager, new ItemStack(Items.EMERALD)));
            test.assertTrue(!done(test, player, "village/jobs"), "a farmer alone is not enough");
            for (var villager : villagers(test, YARD.offset(6, 0, 3), 20)) {
                CriteriaTriggers.TRADE.trigger(player, villager, new ItemStack(Items.EMERALD));
            }
            test.assertTrue(done(test, player, "village/jobs"), "trading with all four jobs");
            command(test, "reload");
        }).thenIdle(60).thenExecute(() -> {
            test.assertTrue(score(test, "#founded") == 1, "the village survives reload");
            var late = test.makeMockServerPlayerInLevel();
            command(test, "function skyblock:village/sync");
            test.assertTrue(done(test, late, "village/first"), "late joiners receive the shared advancement");
            command(test, "scoreboard players set #first sb.pa 0");
            System.out.println("SB_PASS village");
        }).thenSucceed();
    }
}
