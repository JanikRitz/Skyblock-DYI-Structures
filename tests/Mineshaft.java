import java.util.ArrayList;
import java.util.List;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.gametest.framework.GameTestHelper;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.entity.Marker;
import net.minecraft.world.item.Items;
import net.minecraft.world.level.ChunkPos;
import net.minecraft.world.level.GameType;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.Vec3;

class Mineshaft extends SkyblockTests {
    private static final int Y = 150;

    /** One tunnel; the direction is the way the player looks while placing the lodestone. */
    record Mine(BlockPos anchor, Direction ahead) {
        BlockPos at(int left, int up, int forward) {
            return anchor.relative(ahead.getCounterClockWise(), left).above(up).relative(ahead, forward);
        }
    }

    private static boolean interior(int left, int up) {
        return Math.abs(left) < 2 && up > 0 && up < 4;
    }

    private static Block arch(int left, int up) {
        return up == 3 ? Blocks.OAK_LOG : left == 0 ? Blocks.AIR : Blocks.OAK_FENCE;
    }

    /** Builds everything except the lodestone. */
    private static void build(GameTestHelper test, Mine mine) {
        for (int left = -2; left <= 2; left++) {
            for (int up = 0; up <= 4; up++) {
                for (int forward = -1; forward <= 1; forward++) {
                    var block = !interior(left, up) ? Blocks.STONE : forward == 0 ? arch(left, up) : Blocks.AIR;
                    test.getLevel().setBlockAndUpdate(mine.at(left, up, forward), block.defaultBlockState());
                }
            }
        }
        test.getLevel().setBlockAndUpdate(mine.anchor, Blocks.AIR.defaultBlockState());
    }

    private static void placeAnchor(GameTestHelper test, ServerPlayer player, Mine mine) {
        var feet = Vec3.atBottomCenterOf(mine.at(0, 1, -1));
        placeLookingAt(player, feet, Vec3.atCenterOf(mine.anchor).add(mine.ahead.getUnitVec3().scale(0.5)),
            Items.LODESTONE);
        test.assertTrue(test.getLevel().getBlockState(mine.anchor).is(Blocks.LODESTONE), "lodestone placed " + mine);
    }

    private static List<Marker> markers(GameTestHelper test, Mine mine) {
        return test.getLevel().getEntitiesOfClass(Marker.class, new AABB(mine.anchor),
            marker -> marker.entityTags().contains("sb.ms"));
    }

    private static boolean active(GameTestHelper test, Mine mine) {
        var found = markers(test, mine);
        test.assertTrue(found.size() == 1, "one marker at " + mine + ", found " + found.size());
        return found.get(0).entityTags().contains("sb.ms.on");
    }

    private static void set(GameTestHelper test, BlockPos pos, Block block) {
        test.getLevel().setBlockAndUpdate(pos, block.defaultBlockState());
    }

    /** Checks an active mine block by block and counts its ore. */
    private static int[] ores(GameTestHelper test, Mine mine) {
        int[] ores = new int[2];
        for (int left = -2; left <= 2; left++) {
            for (int up = 0; up <= 4; up++) {
                for (int forward = -1; forward <= 1; forward++) {
                    var state = test.getLevel().getBlockState(mine.at(left, up, forward));
                    var where = mine + " at " + left + " " + up + " " + forward + ": " + state;
                    if (left == 0 && up == 0 && forward == 0) {
                        test.assertTrue(state.is(Blocks.LODESTONE), where);
                    } else if (interior(left, up)) {
                        test.assertTrue(state.is(forward == 0 ? arch(left, up) : Blocks.AIR), where);
                    } else {
                        if (state.is(Blocks.COAL_ORE)) ores[0]++;
                        else if (state.is(Blocks.IRON_ORE)) ores[1]++;
                        else test.assertTrue(state.is(Blocks.STONE), where);
                    }
                }
            }
        }
        return ores;
    }

    /** Places the lodestone while aiming all over the visible faces of the hole; returns missed placements. */
    private static int aim(GameTestHelper test, ServerPlayer player, Mine mine) {
        int placed = 0;
        int missed = 0;
        for (int stand = -3; stand <= -1; stand++) {
            for (double side = -0.45; side <= 0.45; side += 0.09) {
                for (double depth = 0.02; depth < 1; depth += 0.025) {
                    set(test, mine.anchor, Blocks.AIR);
                    command(test, "kill @e[type=minecraft:marker,tag=sb.ms]");
                    var ahead = mine.ahead.getUnitVec3();
                    var across = mine.ahead.getClockWise().getUnitVec3();
                    var target = Vec3.atCenterOf(mine.anchor).add(ahead.scale(0.5)).add(across.scale(side))
                        .add(0, 0.5 - depth, 0);
                    placeLookingAt(player, Vec3.atBottomCenterOf(mine.anchor).add(0, 1, 0).add(ahead.scale(stand)),
                        target, Items.LODESTONE);
                    if (test.getLevel().getBlockState(mine.anchor).is(Blocks.LODESTONE)) {
                        placed++;
                        if (markers(test, mine).size() != 1) missed++;
                    }
                }
            }
        }
        test.assertTrue(placed > 100, "aiming test placed only " + placed);
        System.out.println("mineshaft aim: " + missed + " of " + placed + " placements missed");
        return missed;
    }

    static void test(GameTestHelper test) {
        var level = test.getLevel();
        var player = (ServerPlayer) test.makeMockServerPlayerInLevel();
        player.setGameMode(GameType.SURVIVAL);
        var mines = new ArrayList<Mine>();
        var facings = List.of(Direction.NORTH, Direction.EAST, Direction.SOUTH, Direction.WEST);
        for (int i = 0; i < 4; i++) {
            mines.add(new Mine(new BlockPos(208 + 12 * i, Y, 8), facings.get(i)));
        }
        // A longer mine: three modules in a row.
        for (int i = 0; i < 3; i++) {
            mines.add(new Mine(new BlockPos(208, Y, 26 + 3 * i), Direction.SOUTH));
        }
        var bad = new Mine(new BlockPos(232, Y, 28), Direction.NORTH);
        var range = new Mine(new BlockPos(248, Y, 28), Direction.EAST);
        var first = mines.get(0);

        test.startSequence().thenWaitUntil(() -> {
            for (var mine : mines) {
                test.assertTrue(level.areEntitiesLoaded(ChunkPos.pack(mine.anchor)), "entities not loaded");
            }
            test.assertTrue(level.areEntitiesLoaded(ChunkPos.pack(range.anchor)), "entities not loaded");
        }).thenExecute(() -> {
            build(test, range);
            for (int step = 2; step <= 3; step++) set(test, range.at(0, 0, -step), Blocks.STONE);
            test.assertTrue(aim(test, player, range) == 0, "every lodestone placement registers");

            mines.forEach(mine -> build(test, mine));
            build(test, bad);
            set(test, bad.at(1, 2, 0), Blocks.AIR);
            mines.forEach(mine -> placeAnchor(test, player, mine));
            placeAnchor(test, player, bad);
        }).thenIdle(30).thenExecute(() -> {
            for (var mine : mines) test.assertTrue(active(test, mine), "active " + mine);
            test.assertTrue(done(test, player, "mineshaft"), "mineshaft advancement");
            test.assertTrue(!active(test, bad), "a missing fence keeps the mine inactive");
            set(test, bad.at(1, 2, 0), Blocks.OAK_FENCE);

            for (int i = 0; i < 400; i++) command(test, "function skyblock:mineshaft/grow");
            int coal = 0;
            int iron = 0;
            for (var mine : mines) {
                int[] ores = ores(test, mine);
                coal += ores[0];
                iron += ores[1];
            }
            test.assertTrue(iron > 0 && coal > iron, "ore mix: " + coal + " coal, " + iron + " iron");
            System.out.println("mineshaft ores: " + coal + " coal, " + iron + " iron");

            long start = System.nanoTime();
            for (int i = 0; i < 100; i++) command(test, "function skyblock:mineshaft/scan");
            System.out.printf("mineshaft scan: %.3f ms for %d modules%n",
                (System.nanoTime() - start) / 1e8, mines.size() + 2);

            set(test, first.at(-2, 2, 1), Blocks.AIR);
        }).thenIdle(30).thenExecute(() -> {
            test.assertTrue(active(test, bad), "completing the arch activates the mine");
            test.assertTrue(active(test, first), "mining a shell block keeps the mine active");
            for (int i = 0; i < 600; i++) command(test, "function skyblock:mineshaft/grow");
            test.assertTrue(!level.getBlockState(first.at(-2, 2, 1)).isAir(), "a mined block heals");
            set(test, first.at(-2, 1, -1), Blocks.AIR);
            set(test, first.at(1, 1, 0), Blocks.AIR);
        }).thenIdle(30).thenExecute(() -> {
            test.assertTrue(!active(test, first), "a broken arch deactivates the mine");
            set(test, first.at(1, 1, 0), Blocks.OAK_FENCE);
        }).thenIdle(30).thenExecute(() -> {
            test.assertTrue(active(test, first), "repairing the arch reactivates a mine that contains ore");
            set(test, mines.get(1).anchor, Blocks.AIR);
            command(test, "reload");
        }).thenIdle(60).thenExecute(() -> {
            test.assertTrue(markers(test, mines.get(1)).isEmpty(), "breaking the lodestone removes the mine");
            test.assertTrue(active(test, first), "mines survive reload");
            System.out.println("SB_PASS mineshaft");
        }).thenSucceed();
    }
}
