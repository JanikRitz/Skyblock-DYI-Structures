import java.util.HashMap;
import java.util.List;
import java.util.Map;
import net.minecraft.core.BlockPos;
import net.minecraft.gametest.framework.GameTestHelper;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.Container;
import net.minecraft.world.entity.animal.turtle.Turtle;
import net.minecraft.world.item.Items;
import net.minecraft.world.level.ChunkPos;
import net.minecraft.world.level.GameType;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.Vec3;

class Beach extends SkyblockTests {
    private static final String TICK = "function skyblock:beach/tick";

    private static void placeBarrel(GameTestHelper test, ServerPlayer player, Site site) {
        set(test, site.one("barrel"), Blocks.AIR);
        placeLookingAt(player, Vec3.atBottomCenterOf(site.one("stand")), Vec3.atBottomCenterOf(site.one("barrel")),
            Items.BARREL);
        test.assertTrue(test.getLevel().getBlockState(site.one("barrel")).is(Blocks.BARREL), "barrel on " + site.name());
    }

    private static boolean active(GameTestHelper test, Site site) {
        var found = markers(test, site.one("barrel"), "sb.be");
        test.assertTrue(found.size() <= 1, site.name() + ": " + found.size() + " markers");
        return found.size() == 1 && found.get(0).entityTags().contains("sb.be.on");
    }

    private static boolean previewed(GameTestHelper test, Site site) {
        return !markers(test, site.one("barrel"), "sb.pv").isEmpty();
    }

    private static int count(GameTestHelper test, Site site, String cell, Block block) {
        return (int) site.all(cell).stream().filter(pos -> test.getLevel().getBlockState(pos).is(block)).count();
    }

    private static int turtles(GameTestHelper test) {
        return test.getLevel().getEntitiesOfClass(Turtle.class, new AABB(-20, 0, 100, 120, 200, 260)).size();
    }

    private static int score(GameTestHelper test, String holder) {
        return score(test, holder, "sb.be");
    }

    private static void waves(GameTestHelper test, Site site, int times) {
        var pos = site.one("barrel");
        repeat(test, times, "execute positioned " + pos.getX() + " " + pos.getY() + " " + pos.getZ()
            + " as @e[type=minecraft:marker,tag=sb.be.on,distance=..0.6] at @s run function skyblock:beach/wave");
    }

    private static void checkEroded(GameTestHelper test, Site site) {
        int sand = count(test, site, "shore", Blocks.SAND);
        int gravel = count(test, site, "seabed", Blocks.GRAVEL);
        int clay = count(test, site, "seabed", Blocks.CLAY);
        test.assertTrue(sand == site.all("shore").size() && gravel + clay == site.all("seabed").size()
            && gravel > 0 && clay > 0, site.name() + ": " + sand + " sand, " + gravel + " gravel, " + clay + " clay");
    }

    /** Every block around the site that the sea must not change. */
    private static Map<BlockPos, BlockState> surroundings(GameTestHelper test, Site site) {
        var blocks = new HashMap<BlockPos, BlockState>();
        for (var pos : BlockPos.betweenClosed(site.one("barrel").offset(-16, -9, -16), site.one("barrel").offset(16, 4, 16))) {
            if (!site.all("shore").contains(pos) && !site.all("seabed").contains(pos)) {
                blocks.put(pos.immutable(), test.getLevel().getBlockState(pos));
            }
        }
        return blocks;
    }

    @SuppressWarnings("removal")
    static void test(GameTestHelper test) {
        var level = test.getLevel();
        var player = test.makeMockServerPlayerInLevel();
        player.setGameMode(GameType.SURVIVAL);
        var sites = sites("beach");
        // Smallest without supports, largest, medium with the dock on the other side, smallest,
        // irregular banks, no banks at all.
        var good = List.of(sites.get("beach_0"), sites.get("beach_1"), sites.get("beach_2"), sites.get("beach_3"),
            sites.get("beach_natural"), sites.get("beach_open"));
        var sizes = List.of(List.of(5, 1, 3, 3), List.of(14, 4, 5, 6), List.of(8, 2, 4, 4), List.of(5, 1, 3, 3),
            List.of(9, 3, 4, 3), List.of(6, 3, 3, 3));
        var first = good.get(0);
        var largest = good.get(1);
        var old = good.get(3);
        var bad = sites.get("beach_bad");
        var high = sites.get("beach_high");
        var wide = sites.get("beach_wide");
        var plan = sites.get("beach_plan");
        var puddle = sites.get("beach_puddle");
        var natural = good.get(4);
        sites.keySet().forEach(name -> command(test, "function skyblock_test:" + name));

        test.startSequence().thenIdle(20).thenWaitUntil(() -> {
            for (var site : sites.values()) {
                test.assertTrue(level.areEntitiesLoaded(ChunkPos.pack(site.one("barrel"))), "entities not loaded");
            }
        }).thenExecute(() -> {
            command(test, "scoreboard players set #founded sb.be 0");
            command(test, "scoreboard players set #camp sb.camp 0");
            placeBarrel(test, player, first);
            test.assertTrue(score(test, "#miss") == 0 && !active(test, first), "the camp comes first, misses "
                + score(test, "#miss"));
            command(test, "scoreboard players set #camp sb.camp 1");

            set(test, bad.one("seabed"), Blocks.OAK_PLANKS);
            set(test, bad.one("oak_planks"), Blocks.AIR);
            placeBarrel(test, player, bad);
            test.assertTrue(score(test, "#miss") == 2 && score(test, "#seabed") == 1 && score(test, "#dock") == 1
                && !active(test, bad) && previewed(test, bad), "missing parts are reported, not " + score(test, "#miss"));
            placeBarrel(test, player, high);
            test.assertTrue(score(test, "#miss") == 0 && !active(test, high), "a beach in the sky is refused");
            placeBarrel(test, player, wide);
            test.assertTrue(score(test, "#size") == 1 && !active(test, wide), "15 blocks are too wide");
            placeBarrel(test, player, puddle);
            test.assertTrue(score(test, "#small") == 1 && score(test, "#miss") == 1 && score(test, "#deep") == 12
                && !active(test, puddle), "12 deep blocks are too few, counted " + score(test, "#deep"));
            test.assertTrue(turtles(test) == 0 && score(test, "#founded") == 0, "no reward yet");

            for (int i = 0; i < good.size(); i++) {
                var site = good.get(i);
                placeBarrel(test, player, site);
                var size = List.of(score(test, "#width"), score(test, "#far"), score(test, "#depth"), score(test, "#rows"));
                test.assertTrue(active(test, site) && size.equals(sizes.get(i)), site.name() + ": misses "
                    + score(test, "#miss") + ", measured " + size);
                var barrel = (Container) level.getBlockEntity(site.one("barrel"));
                boolean reward = barrel.countItem(Items.SUGAR_CANE) == 1 && barrel.countItem(Items.KELP) == 1;
                test.assertTrue(site == first ? reward : barrel.isEmpty(), site.name() + ": plants only once");
                for (var cell : List.of(site.one("shore"), site.all("water").get(site.all("water").size() - 1))) {
                    test.assertTrue(level.getBiome(cell).unwrapKey().orElseThrow().identifier().toString()
                        .equals("skyblock:beach"), site.name() + ": beach biome at " + cell);
                }
            }
            test.assertTrue(turtles(test) == 2, "two turtles, found " + turtles(test));
            test.assertTrue(done(test, player, "beach/plans") && done(test, player, "beach/first"), "advancements");
            test.assertTrue(!previewed(test, first), "an active beach needs no preview");

            // Only the shore and the dock exist: the preview shows the rest and notices when it is built.
            placeBarrel(test, player, plan);
            test.assertTrue(previewed(test, plan) && score(test, "#width") == 7 && score(test, "#shore") == 0
                && score(test, "#water") == 63, "the shore plans the width: " + score(test, "#width") + " wide, "
                + score(test, "#water") + " water");
            command(test, "function skyblock:preview/tick");
            test.assertTrue(previewed(test, plan) && !active(test, plan), "the preview stays");
            command(test, "function skyblock_test:beach_plan_rest");
            player.teleportTo(plan.one("stand").getX(), plan.one("stand").getY(), plan.one("stand").getZ());
            command(test, "function skyblock:preview/tick");
            test.assertTrue(active(test, plan) && !previewed(test, plan), "a finished beach activates by itself, misses "
                + score(test, "#miss"));

            set(test, bad.one("barrel"), Blocks.AIR);
            command(test, "function skyblock:preview/tick");
            test.assertTrue(!previewed(test, bad), "breaking the barrel ends the preview");

            // A beach from before the variable size only knows its rotation.
            command(test, "kill " + markers(test, old.one("barrel"), "sb.be").get(0).getStringUUID());
            command(test, "summon minecraft:marker " + (old.one("barrel").getX() + 0.5) + " " + (old.one("barrel").getY() + 0.5)
                + " " + (old.one("barrel").getZ() + 0.5) + " {Tags:[\"sb.be\",\"sb.be.on\",\"sb.be.r3\"]}");

            // Kelp and seagrass grow in the pond and must not count as damage.
            set(test, first.all("water").get(0), Blocks.KELP);
            set(test, first.all("water").get(6), Blocks.SEAGRASS);
            repeat(test, 5, TICK);
            test.assertTrue(count(test, first, "shore", Blocks.SAND) == 0, "no wave before six pulses");
            repeat(test, 1, TICK);
            test.assertTrue(count(test, first, "shore", Blocks.SAND) == 1
                && count(test, largest, "shore", Blocks.SAND) > 1, "a wave moves more on a large beach");
            long start = System.nanoTime();
            repeat(test, 60, TICK);
            System.out.printf("beach tick: %.3f ms for %d beaches%n", (System.nanoTime() - start) / 6e7, good.size() + 1);
            var before = surroundings(test, largest);
            var banks = surroundings(test, natural);
            for (var site : good) {
                waves(test, site, 500);
                checkEroded(test, site);
            }
            test.assertTrue(before.equals(surroundings(test, largest)), "nothing else changes");
            test.assertTrue(banks.equals(surroundings(test, natural)), "banks and the ground below them stay");

            set(test, first.all("shore").get(2), Blocks.AIR);
            set(test, first.all("seabed").get(7), Blocks.AIR);
        }).thenIdle(40).thenExecute(() -> {
            good.forEach(site -> checkEroded(test, site == first ? old : site));
            waves(test, first, 500);
            test.assertTrue(active(test, first), "digging keeps the beach active");
            checkEroded(test, first);

            set(test, first.all("solid").get(0), Blocks.AIR);
            repeat(test, 1, TICK);
            test.assertTrue(active(test, first), "the banks are not checked");
            set(test, first.all("oak_planks").get(0), Blocks.AIR);
            set(test, first.all("shore").get(14), Blocks.COBBLESTONE);
            repeat(test, 1, TICK);
            waves(test, first, 300);
            test.assertTrue(!active(test, first) && level.getBlockState(first.all("shore").get(14)).is(Blocks.COBBLESTONE),
                "a broken dock pauses the erosion");
            set(test, first.all("solid").get(0), Blocks.STONE);
            set(test, first.all("oak_planks").get(0), Blocks.OAK_PLANKS);
        }).thenIdle(40).thenExecute(() -> {
            repeat(test, 1, TICK);
            waves(test, first, 500);
            test.assertTrue(active(test, first), "repair resumes it");
            checkEroded(test, first);

            placeBarrel(test, player, first);
            test.assertTrue(active(test, first), "a replaced barrel reactivates an eroded beach");
            test.assertTrue(((Container) level.getBlockEntity(first.one("barrel"))).isEmpty() && turtles(test) == 2,
                "no second reward");
            set(test, largest.one("barrel"), Blocks.AIR);
            command(test, "reload");
        }).thenIdle(120).thenExecute(() -> {
            test.assertTrue(markers(test, largest.one("barrel"), "sb.be").isEmpty(), "no barrel, no beach");
            test.assertTrue(active(test, first), "beaches survive reload");
            var late = test.makeMockServerPlayerInLevel();
            command(test, "function skyblock:beach/sync");
            test.assertTrue(done(test, late, "beach/first"), "late joiners receive the shared advancement");
            System.out.println("SB_PASS beach");
        }).thenSucceed();
    }
}
