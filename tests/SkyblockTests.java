import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.function.Consumer;
import net.minecraft.commands.arguments.EntityAnchorArgument;
import net.minecraft.core.BlockPos;
import net.minecraft.core.registries.Registries;
import net.minecraft.gametest.framework.GameTestHelper;
import net.minecraft.gametest.framework.TestFunctionLoader;
import net.minecraft.resources.Identifier;
import net.minecraft.resources.ResourceKey;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.entity.Marker;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.Vec3;
import net.minecraft.world.scores.ScoreHolder;

/** Registers every structure's GameTest and holds their shared helpers. */
class SkyblockTests {
    public static void main(String[] args) throws Exception {
        Map<String, Consumer<GameTestHelper>> tests = Map.of(
            "pasture", Pasture::test, "mineshaft", Mineshaft::test, "village", Village::test,
            "beach", Beach::test, "ruins", Ruins::test);
        TestFunctionLoader.registerLoader(register -> tests.forEach((name, test) -> register.accept(
            ResourceKey.create(Registries.TEST_FUNCTION, Identifier.parse("skyblock:" + name)), test)));
        net.minecraft.gametest.Main.main(args);
    }

    /** A build generated from tools/site_datapack.py; cells are grouped by their name in the layout. */
    record Site(String name, int turns, Map<String, List<BlockPos>> cells) {
        List<BlockPos> all(String cell) {
            return cells.getOrDefault(cell, List.of());
        }

        BlockPos one(String cell) {
            return all(cell).get(0);
        }
    }

    static Map<String, Site> sites(String prefix) {
        var sites = new LinkedHashMap<String, Site>();
        try {
            for (String line : Files.readAllLines(Path.of("sites.txt"))) {
                String[] part = line.split(" ");
                if (!part[0].startsWith(prefix)) continue;
                sites.computeIfAbsent(part[0], name -> new Site(name, Integer.parseInt(part[1]), new LinkedHashMap<>()))
                    .cells.computeIfAbsent(part[2], cell -> new ArrayList<>()).add(new BlockPos(
                        Integer.parseInt(part[3]), Integer.parseInt(part[4]), Integer.parseInt(part[5])));
            }
        } catch (IOException e) {
            throw new RuntimeException(e);
        }
        return sites;
    }

    static List<Marker> markers(GameTestHelper test, BlockPos pos, String tag) {
        return test.getLevel().getEntitiesOfClass(Marker.class, new AABB(pos),
            marker -> marker.entityTags().contains(tag));
    }

    static void set(GameTestHelper test, BlockPos pos, Block block) {
        test.getLevel().setBlockAndUpdate(pos, block.defaultBlockState());
    }

    static void repeat(GameTestHelper test, int times, String command) {
        for (int i = 0; i < times; i++) command(test, command);
    }

    static void command(GameTestHelper test, String command) {
        var server = test.getLevel().getServer();
        server.getCommands().performPrefixedCommand(server.createCommandSourceStack().withSuppressedOutput(), command);
    }

    static int score(GameTestHelper test, String holder, String objective) {
        var scoreboard = test.getLevel().getServer().getScoreboard();
        return scoreboard.getOrCreatePlayerScore(ScoreHolder.forNameOnly(holder), scoreboard.getObjective(objective)).get();
    }

    static boolean done(GameTestHelper test, ServerPlayer player, String id) {
        var advancement = test.getLevel().getServer().getAdvancements().get(Identifier.parse("skyblock:guide/" + id));
        test.assertTrue(advancement != null, "advancement did not load: " + id);
        return player.getAdvancements().getOrStartProgress(advancement).isDone();
    }

    /** Looks from the feet position at a point and places the item on whatever block the crosshair hits. */
    static void placeLookingAt(ServerPlayer player, Vec3 feet, Vec3 target, Item item) {
        player.teleportTo(feet.x, feet.y, feet.z);
        player.lookAt(EntityAnchorArgument.Anchor.EYES, target);
        player.setItemInHand(InteractionHand.MAIN_HAND, new ItemStack(item));
        if (player.pick(4.5, 1, false) instanceof BlockHitResult hit) {
            player.gameMode.useItemOn(player, player.level(), player.getMainHandItem(), InteractionHand.MAIN_HAND, hit);
        }
        player.setItemInHand(InteractionHand.MAIN_HAND, ItemStack.EMPTY);
    }
}
