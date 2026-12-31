import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;
import java.util.stream.Stream;
import net.minecraft.world.level.ChunkPos;
import net.minecraft.commands.arguments.EntityAnchorArgument;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.core.registries.Registries;
import net.minecraft.gametest.framework.GameTestHelper;
import net.minecraft.gametest.framework.TestFunctionLoader;
import net.minecraft.resources.Identifier;
import net.minecraft.resources.ResourceKey;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.tags.BlockTags;
import net.minecraft.world.Container;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.entity.Marker;
import net.minecraft.world.entity.animal.Animal;
import net.minecraft.world.entity.decoration.Cushion;
import net.minecraft.world.item.BoneMealItem;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.level.GameType;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.SimpleWaterloggedBlock;
import net.minecraft.world.level.material.Fluids;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.Vec3;
import net.minecraft.world.scores.ScoreHolder;

class Pasture {
    record Pen(String name, String animal, int turns, int gate, BlockPos origin, BlockPos gatePos,
               BlockPos stand, BlockPos trough, BlockPos fence, BlockPos inner, BlockPos outer) {
        AABB interior() {
            return AABB.encapsulatingFullBlocks(inner, outer);
        }

        boolean real() {
            return !name.equals("incomplete") && !name.equals("mixed") && !name.equals("bare");
        }
    }

    private static final String[] ANIMALS = {"cow", "pig", "sheep", "chicken", "horse", "donkey"};

    public static void main(String[] args) throws Exception {
        TestFunctionLoader.registerLoader(register -> register.accept(
            ResourceKey.create(Registries.TEST_FUNCTION, Identifier.parse("skyblock:pasture")), Pasture::test));
        net.minecraft.gametest.Main.main(args);
    }

    private static List<Pen> pens() {
        var pens = new ArrayList<Pen>();
        try {
            for (String line : Files.readAllLines(Path.of("pens.txt"))) {
                String[] part = line.split(" ");
                var pos = new BlockPos[7];
                for (int i = 0; i < 7; i++) {
                    pos[i] = new BlockPos(Integer.parseInt(part[4 + 3 * i]), Integer.parseInt(part[5 + 3 * i]),
                        Integer.parseInt(part[6 + 3 * i]));
                }
                pens.add(new Pen(part[0], part[1], Integer.parseInt(part[2]), Integer.parseInt(part[3]),
                    pos[0], pos[1], pos[2], pos[3], pos[4], pos[5], pos[6]));
            }
        } catch (IOException e) {
            throw new RuntimeException(e);
        }
        return pens;
    }

    private static void command(GameTestHelper test, String command) {
        var server = test.getLevel().getServer();
        server.getCommands().performPrefixedCommand(server.createCommandSourceStack(), command);
    }

    private static int score(GameTestHelper test, String holder) {
        var scoreboard = test.getLevel().getServer().getScoreboard();
        return scoreboard.getOrCreatePlayerScore(ScoreHolder.forNameOnly(holder), scoreboard.getObjective("sb.pa")).get();
    }

    private static boolean done(GameTestHelper test, ServerPlayer player, String id) {
        var advancement = test.getLevel().getServer().getAdvancements().get(Identifier.parse("skyblock:guide/" + id));
        test.assertTrue(advancement != null, "advancement did not load: " + id);
        return player.getAdvancements().getOrStartProgress(advancement).isDone();
    }

    /** Places the final fence gate the way a survival player does. */
    private static void placeGate(GameTestHelper test, ServerPlayer player, Pen pen) {
        test.getLevel().setBlockAndUpdate(pen.gatePos, Blocks.AIR.defaultBlockState());
        player.teleportTo(pen.stand.getX() + 0.5, pen.stand.getY(), pen.stand.getZ() + 0.5);
        player.lookAt(EntityAnchorArgument.Anchor.EYES, Vec3.atCenterOf(pen.gatePos));
        player.setItemInHand(InteractionHand.MAIN_HAND, new ItemStack(Items.OAK_FENCE_GATE, 4));
        var support = pen.gatePos.below();
        var hit = new BlockHitResult(Vec3.atCenterOf(support).add(0, 0.5, 0), Direction.UP, support, false);
        player.gameMode.useItemOn(player, player.level(), player.getMainHandItem(), InteractionHand.MAIN_HAND, hit);
        test.assertTrue(test.getLevel().getBlockState(pen.gatePos).is(Blocks.OAK_FENCE_GATE), "gate placed " + pen.name);
        player.setItemInHand(InteractionHand.MAIN_HAND, ItemStack.EMPTY);
    }

    private static final BlockPos CAMP = new BlockPos(72, 120, 60);

    /** Restores the camp of the real island template the way a survival player does. */
    private static void checkCamp(GameTestHelper test, ServerPlayer player) {
        var level = test.getLevel();
        var fire = CAMP.offset(2, 2, 3);
        var chest = CAMP.offset(1, 2, 2);
        var at = fire.getX() + " " + fire.getY() + " " + fire.getZ();
        var chestAt = chest.getX() + " " + chest.getY() + " " + chest.getZ();
        command(test, "place template skstru_world:skyblock_tent " + CAMP.getX() + " " + CAMP.getY() + " " + CAMP.getZ());
        command(test, "summon minecraft:marker " + at + " {Tags:[\"sb.camp\",\"test.camp\"]}");

        placeCampfire(test, player, fire);
        test.assertTrue(!restored(test), "camp needs a crafting table");
        level.setBlockAndUpdate(CAMP.offset(1, 2, 4), Blocks.CRAFTING_TABLE.defaultBlockState());

        var cushions = level.getEntitiesOfClass(Cushion.class, new AABB(fire).inflate(3));
        test.assertTrue(cushions.size() == 1, "template has one cushion, found " + cushions.size());
        var cushion = cushions.get(0);
        var seat = cushion.position();
        cushion.setPos(seat.add(20, 0, 0));
        placeCampfire(test, player, fire);
        test.assertTrue(!restored(test), "camp needs a red cushion");
        cushion.setPos(seat);

        for (int slot = 0; slot < 25; slot++) {
            command(test, "item replace block " + chestAt + " container." + slot + " with minecraft:stone");
        }
        placeCampfire(test, player, fire);
        test.assertTrue(!restored(test), "camp needs room for the reward");
        command(test, "data remove block " + chestAt + " Items");

        placeCampfire(test, player, fire);
        test.assertTrue(restored(test), "camp restored");
        checkReward(test, chest, "after restoring");
        placeCampfire(test, player, fire);
        checkReward(test, chest, "after replacing the campfire");
    }

    private static void placeCampfire(GameTestHelper test, ServerPlayer player, BlockPos fire) {
        test.getLevel().setBlockAndUpdate(fire, Blocks.AIR.defaultBlockState());
        player.teleportTo(fire.getX() + 0.5, fire.getY(), fire.getZ() + 2.5);
        player.lookAt(EntityAnchorArgument.Anchor.EYES, Vec3.atCenterOf(fire));
        player.setItemInHand(InteractionHand.MAIN_HAND, new ItemStack(Items.CAMPFIRE));
        var support = fire.below();
        var hit = new BlockHitResult(Vec3.atCenterOf(support).add(0, 0.5, 0), Direction.UP, support, false);
        player.gameMode.useItemOn(player, player.level(), player.getMainHandItem(), InteractionHand.MAIN_HAND, hit);
        test.assertTrue(test.getLevel().getBlockState(fire).is(Blocks.CAMPFIRE), "campfire placed");
        player.setItemInHand(InteractionHand.MAIN_HAND, ItemStack.EMPTY);
    }

    private static boolean restored(GameTestHelper test) {
        return !test.getLevel().getEntitiesOfClass(Marker.class, new AABB(CAMP.offset(2, 2, 3)).inflate(1),
            marker -> marker.entityTags().contains("sb.camp.on")).isEmpty();
    }

    private static void checkReward(GameTestHelper test, BlockPos chest, String when) {
        var box = (Container) test.getLevel().getBlockEntity(chest);
        test.assertTrue(box.countItem(Items.LAVA_BUCKET) == 1 && box.countItem(Items.ICE) == 1
            && box.countItem(Items.OAK_SAPLING) >= 1, when + ": one-off reward in the camp chest");
    }

    private static int markers(GameTestHelper test, Pen pen) {
        return test.getLevel().getEntitiesOfClass(Marker.class, new AABB(pen.origin),
            marker -> marker.entityTags().contains("sb.pa.pen")).size();
    }

    private static List<Animal> animals(GameTestHelper test, String animal) {
        return test.getLevel().getEntitiesOfClass(Animal.class, new AABB(-20, 140, -20, 120, 170, 120),
            entity -> BuiltInRegistries.ENTITY_TYPE.getKey(entity.getType()).getPath().equals(animal));
    }

    private static void checkAnimals(GameTestHelper test, List<Pen> pens, String when) {
        for (String animal : ANIMALS) {
            var found = animals(test, animal);
            test.assertTrue(found.size() == 2, when + ": expected 2 " + animal + ", found " + found.size());
            var home = pens.stream().filter(pen -> pen.animal.equals(animal)).findFirst().orElseThrow().interior();
            for (var entity : found) {
                test.assertTrue(home.contains(entity.position()), when + ": " + animal + " left its pen " + entity.position());
            }
        }
    }

    /** Water may only exist inside a trough stair. */
    private static void checkWater(GameTestHelper test, Pen pen, List<BlockPos> troughs) {
        var level = test.getLevel();
        for (var pos : BlockPos.betweenClosed(pen.origin.offset(-6, -3, -6), pen.origin.offset(6, 3, 6))) {
            if (!troughs.contains(pos)) {
                test.assertTrue(level.getFluidState(pos).isEmpty(), pen.name + ": water escaped to " + pos);
            }
        }
        test.assertTrue(level.getFluidState(pen.trough).isSource(), pen.name + ": trough holds water");
    }

    @SuppressWarnings("removal")
    private static void test(GameTestHelper test) {
        var level = test.getLevel();
        var all = pens();
        var real = all.stream().filter(Pen::real).toList();
        var first = real.get(0);
        var player = test.makeMockServerPlayerInLevel();
        player.setGameMode(GameType.SURVIVAL);

        for (var pen : all) {
            command(test, "function skyblock_test:" + pen.name);
            if (pen.name.equals("bare")) {
                continue;
            }
            var state = level.getBlockState(pen.trough);
            test.assertTrue(state.getBlock() instanceof SimpleWaterloggedBlock, pen.name + ": trough stair built");
            ((SimpleWaterloggedBlock) state.getBlock()).placeLiquid(level, pen.trough, state,
                Fluids.WATER.getSource(false));
        }

        // Markers can only be queried once their chunk has loaded its entities.
        test.startSequence().thenWaitUntil(() -> {
            for (var pos : Stream.concat(all.stream().map(Pen::origin), Stream.of(CAMP)).toList()) {
                test.assertTrue(level.areEntitiesLoaded(ChunkPos.pack(pos)), "entities not loaded at " + pos);
            }
        }).thenExecute(() -> {
            checkCamp(test, player);
            command(test, "scoreboard players set #camp sb.camp 0");
            placeGate(test, player, first);
            test.assertTrue(markers(test, first) == 0, "no pasture before the camp is restored");
            command(test, "scoreboard players set #camp sb.camp 1");

            for (var pen : all) {
                placeGate(test, player, pen);
                test.assertTrue(markers(test, pen) == (pen.real() ? 1 : 0),
                    pen.name + " gate " + pen.gate + ": markers " + markers(test, pen));
                if (pen.name.equals("incomplete")) {
                    test.assertTrue(score(test, "#best_miss") == 1, "missing fence is reported");
                }
                if (pen.name.equals("bare")) {
                    // 4 porch blocks, the trough support, stair, 2 trapdoors and water.
                    test.assertTrue(score(test, "#best_miss") == 9, "bare rectangle reports the rest: "
                        + score(test, "#best_miss"));
                }
                if (pen.name.equals("mixed")) {
                    test.assertTrue(score(test, "#closest") == 1 && score(test, "#closest_miss") == 1,
                        "extra porch block is reported against the cow feature");
                }
                if (pen == first) {
                    test.assertTrue(done(test, player, "pasture/plans"), "plans advancement");
                    test.assertTrue(done(test, player, "pasture/first"), "first pasture advancement");
                    test.assertTrue(done(test, player, "pasture/cow"), "cow advancement");
                    test.assertTrue(!done(test, player, "pasture/pig"), "pig not yet");
                    test.assertTrue(!done(test, player, "pasture/full"), "farmyard not full yet");
                }
            }
            for (String animal : ANIMALS) {
                test.assertTrue(done(test, player, "pasture/" + animal), animal + " advancement");
            }
            test.assertTrue(done(test, player, "pasture/full"), "full farmyard advancement");
            test.assertTrue(!done(test, player, "pasture/mule"), "mule needs breeding");
            test.assertTrue(player.getInventory().countItem(Items.PUMPKIN) == 1, "exactly one pumpkin");

            placeGate(test, player, first);
            test.assertTrue(markers(test, first) == 1, "replacing a gate keeps a single pasture");
        });

        test.runAfterDelay(250, () -> {
            var late = test.makeMockServerPlayerInLevel();
            command(test, "function skyblock:pasture/sync");
            test.assertTrue(done(test, late, "pasture/first") && done(test, late, "pasture/full"),
                "late joiner receives the shared advancements");
            checkAnimals(test, real, "after settling");
            var troughs = all.stream().map(Pen::trough).toList();
            real.forEach(pen -> checkWater(test, pen, troughs));
            level.setBlockAndUpdate(first.fence, Blocks.AIR.defaultBlockState());
        });

        test.runAfterDelay(360, () -> {
            test.assertTrue(markers(test, first) == 0, "broken pen is released");
            level.setBlockAndUpdate(first.fence, Blocks.OAK_FENCE.defaultBlockState());
            var before = animals(test, "cow").size();
            placeGate(test, player, first);
            test.assertTrue(markers(test, first) == 1, "repaired pen reactivates");
            test.assertTrue(animals(test, "cow").size() == before, "no second reward");
            command(test, "reload");
        });

        test.runAfterDelay(500, () -> {
            for (var pen : real) {
                test.assertTrue(markers(test, pen) == 1, pen.name + ": survives reload");
            }
            test.assertTrue(score(test, "#cow") == 2, "cow reward stays claimed");
            test.assertTrue(animals(test, "cow").size() == 2, "no extra cows after reload");

            var biome = level.getBiome(first.origin);
            test.assertTrue(biome.unwrapKey().orElseThrow().identifier().toString().equals("skyblock:pasture"),
                "pasture biome, not " + biome);
            int flowers = boneMeal(test, first.origin.offset(0, 5, -6));
            test.assertTrue(flowers > 0, "bone meal grows flowers in the pasture biome");
            command(test, "fillbiome 36 164 72 60 172 88 minecraft:plains");
            int outside = boneMeal(test, new BlockPos(48, 165, 80));
            test.assertTrue(level.getBiome(new BlockPos(48, 165, 80)).unwrapKey().orElseThrow().identifier()
                .toString().equals("minecraft:plains"), "control lawn is in plains");
            test.assertTrue(outside == 0, "no flowers from bone meal outside the pasture biome, found " + outside);
            System.out.println("SB_PASS " + real.size() + " pens, " + flowers + " flowers");
            test.succeed();
        });
    }

    /** Bone meals a fresh grass strip and counts the flowers that appear. */
    private static int boneMeal(GameTestHelper test, BlockPos lawn) {
        var level = test.getLevel();
        command(test, "fill " + (lawn.getX() - 5) + " " + lawn.getY() + " " + (lawn.getZ() - 2) + " "
            + (lawn.getX() + 5) + " " + lawn.getY() + " " + (lawn.getZ() + 2) + " minecraft:grass_block");
        var meal = new ItemStack(Items.BONE_MEAL, 64);
        for (int i = 0; i < 60; i++) {
            BoneMealItem.growCrop(meal.copy(), level, lawn.offset(i % 9 - 4, 0, 0));
        }
        int flowers = 0;
        for (var pos : BlockPos.betweenClosed(lawn.offset(-6, 1, -3), lawn.offset(6, 2, 3))) {
            if (level.getBlockState(pos).is(BlockTags.FLOWERS)) flowers++;
        }
        return flowers;
    }
}
