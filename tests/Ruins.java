import java.util.HashSet;
import java.util.List;
import java.util.stream.Stream;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.gametest.framework.GameTestHelper;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.entity.item.ItemEntity;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.level.ChunkPos;
import net.minecraft.world.level.GameType;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.entity.BrushableBlockEntity;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.Vec3;

class Ruins extends SkyblockTests {
    private static final String TICK = "function skyblock:ruins/tick";

    private static void placeLoom(GameTestHelper test, ServerPlayer player, Site site) {
        set(test, site.one("loom"), Blocks.AIR);
        placeLookingAt(player, Vec3.atBottomCenterOf(site.one("stand")), Vec3.atBottomCenterOf(site.one("loom")),
            Items.LOOM);
        test.assertTrue(test.getLevel().getBlockState(site.one("loom")).is(Blocks.LOOM), "loom in " + site.name());
    }

    private static boolean active(GameTestHelper test, Site site) {
        var found = markers(test, site.one("loom"), "sb.ru");
        test.assertTrue(found.size() <= 1, site.name() + ": " + found.size() + " markers");
        return found.size() == 1 && found.get(0).entityTags().contains("sb.ru.on");
    }

    private static List<BlockPos> digSites(Site site) {
        return Stream.concat(site.all("dig_rare").stream(), site.all("dig_common").stream()).toList();
    }

    /** The loot table of a find, or an empty string for plain gravel. */
    private static String find(GameTestHelper test, BlockPos pos) {
        return test.getLevel().getBlockEntity(pos) instanceof BrushableBlockEntity find
            ? find.saveWithoutMetadata(test.getLevel().registryAccess()).getStringOr("LootTable", "") : "";
    }

    private static int finds(GameTestHelper test, Site site) {
        return (int) digSites(site).stream().filter(pos -> !find(test, pos).isEmpty()).count();
    }

    private static int score(GameTestHelper test, String holder) {
        return score(test, holder, "sb.ru");
    }

    @SuppressWarnings("removal")
    static void test(GameTestHelper test) {
        var level = test.getLevel();
        var player = test.makeMockServerPlayerInLevel();
        player.setGameMode(GameType.SURVIVAL);
        var sites = sites("ruins");
        var good = List.of(sites.get("ruins_0"), sites.get("ruins_1"), sites.get("ruins_2"), sites.get("ruins_3"));
        var first = good.get(0);
        var bad = sites.get("ruins_bad");
        sites.keySet().forEach(name -> command(test, "function skyblock_test:" + name));

        test.startSequence().thenWaitUntil(() -> {
            for (var site : sites.values()) {
                test.assertTrue(level.areEntitiesLoaded(ChunkPos.pack(site.one("loom"))), "entities not loaded");
            }
        }).thenExecute(() -> {
            command(test, "scoreboard players set #founded sb.ru 0");
            command(test, "scoreboard players set #done sb.ms 0");
            command(test, "scoreboard players set #founded sb.be 1");
            placeLoom(test, player, first);
            test.assertTrue(score(test, "#best") == 0 && !active(test, first), "the mineshaft comes first, misses "
                + score(test, "#best"));
            command(test, "scoreboard players set #done sb.ms 1");
            command(test, "scoreboard players set #founded sb.be 0");
            placeLoom(test, player, first);
            test.assertTrue(!active(test, first), "the beach comes first");
            command(test, "scoreboard players set #founded sb.be 1");

            set(test, bad.one("glazed"), Blocks.STONE);
            set(test, bad.one("road"), Blocks.AIR);
            placeLoom(test, player, bad);
            test.assertTrue(score(test, "#best") == 2 && score(test, "#glazed") == 1 && score(test, "#road") == 1
                && score(test, "#best_id") == bad.turns() && !active(test, bad), "missing parts are reported, not "
                + score(test, "#best"));

            // The preview of an unfinished ruin activates it once it is complete.
            test.assertTrue(markers(test, bad.one("loom"), "sb.pv").size() == 1, "unfinished ruin keeps its preview");
            command(test, "function skyblock:preview/tick");
            test.assertTrue(!active(test, bad), "still unfinished");

            for (var site : good) {
                placeLoom(test, player, site);
                test.assertTrue(active(test, site) && score(test, "#best_id") == site.turns(),
                    site.name() + ": misses " + score(test, "#best") + " in rotation " + score(test, "#best_id"));
                test.assertTrue(finds(test, site) == (site == first ? 2 : 0), site.name() + ": first finds only once");
            }
            test.assertTrue(done(test, player, "ruins/plans") && done(test, player, "ruins/first"), "advancements");
            placeLoom(test, player, first);
            test.assertTrue(active(test, first) && finds(test, first) == 2, "replacing the loom buries nothing");

            command(test, "setblock " + bad.one("glazed").getX() + " " + bad.one("glazed").getY() + " "
                + bad.one("glazed").getZ() + " minecraft:red_glazed_terracotta");
            set(test, bad.one("road"), Blocks.STONE);
            command(test, "function skyblock:preview/tick");
            test.assertTrue(active(test, bad) && markers(test, bad.one("loom"), "sb.pv").isEmpty(),
                "a finished ruin activates by itself");
            set(test, bad.one("loom"), Blocks.AIR);

            // Unsupported gravel must stay plain: it would fall as soon as it changes.
            var loose = good.get(1).all("dig_common").get(0);
            level.setBlock(loose.below(), Blocks.AIR.defaultBlockState(), 2 | 16);
            command(test, "execute positioned " + loose.getX() + " " + loose.getY() + " " + loose.getZ()
                + " run function skyblock:ruins/bury_common");
            test.assertTrue(level.getBlockState(loose).is(Blocks.GRAVEL), "unsupported gravel stays plain");
            set(test, loose.below(), Blocks.STONE);
            repeat(test, 23, TICK);
            test.assertTrue(finds(test, good.get(2)) == 0, "no find before 24 pulses");
            repeat(test, 1, TICK);
            test.assertTrue(finds(test, good.get(2)) == 1, "one find after 24 pulses");

            long start = System.nanoTime();
            repeat(test, 24 * 150, TICK);
            System.out.printf("ruins tick: %.3f ms for %d ruins%n", (System.nanoTime() - start) / 3.6e9, good.size());
            for (var site : good) {
                test.assertTrue(finds(test, site) >= 17, site.name() + ": finds pile up, " + finds(test, site));
                for (var pos : site.all("dig_common")) {
                    test.assertTrue(!find(test, pos).endsWith("rare"), "rare find outside the room");
                }
            }
            test.assertTrue(good.stream().flatMap(site -> site.all("dig_rare").stream())
                .anyMatch(pos -> find(test, pos).endsWith("trail_ruins_rare")), "rare finds in the room");

            var loot = new HashSet<String>();
            for (var pos : digSites(first)) {
                if (!(level.getBlockEntity(pos) instanceof BrushableBlockEntity find)) continue;
                for (int i = 0; i < 40 && level.getBlockState(pos).is(Blocks.SUSPICIOUS_GRAVEL); i++) {
                    find.brush(level.getGameTime() + 11L * i, level, player, Direction.UP, new ItemStack(Items.BRUSH));
                }
                test.assertTrue(level.getBlockState(pos).is(Blocks.GRAVEL), "brushing leaves gravel");
                for (var item : level.getEntitiesOfClass(ItemEntity.class, new AABB(pos).inflate(2))) {
                    loot.add(item.getItem().getItem().toString());
                    item.discard();
                }
            }
            test.assertTrue(loot.size() >= 6, "brushing gives finds: " + loot);

            set(test, first.one("tower_terracotta"), Blocks.AIR);
            repeat(test, 24 * 10, TICK);
            test.assertTrue(!active(test, first) && finds(test, first) == 0, "a damaged ruin pauses");
            set(test, first.one("tower_terracotta"), Blocks.TERRACOTTA);
            repeat(test, 24 * 10, TICK);
            test.assertTrue(active(test, first) && finds(test, first) > 2, "a repaired ruin buries finds again");

            set(test, good.get(3).one("loom"), Blocks.AIR);
            command(test, "reload");
        }).thenIdle(120).thenExecute(() -> {
            test.assertTrue(markers(test, good.get(3).one("loom"), "sb.ru").isEmpty(), "no loom, no ruin");
            test.assertTrue(active(test, first), "ruins survive reload");
            var late = test.makeMockServerPlayerInLevel();
            command(test, "function skyblock:ruins/sync");
            test.assertTrue(done(test, late, "ruins/first"), "late joiners receive the shared advancement");

            test.assertTrue(!done(test, player, "ruins/all"), "collection not complete");
            for (String item : List.of("burn", "danger", "friend", "heart", "heartbreak", "howl", "sheaf")) {
                command(test, "give @a minecraft:" + item + "_pottery_sherd");
            }
            for (String item : List.of("wayfinder", "raiser", "shaper", "host")) {
                command(test, "give @a minecraft:" + item + "_armor_trim_smithing_template");
            }
            command(test, "give @a minecraft:music_disc_relic");
        }).thenWaitUntil(() -> test.assertTrue(done(test, player, "ruins/all"), "all rare finds"))
            .thenExecute(() -> System.out.println("SB_PASS ruins")).thenSucceed();
    }
}
