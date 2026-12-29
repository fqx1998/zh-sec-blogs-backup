---
title: idekCTF 2024 minecraft - HACKED WP
author: shenghuo2
blog_name: shenghuo2's Blog
blog_url: https://blog.shenghuo2.top/
source_url: https://blog.shenghuo2.top/posts/b8433cf
published_at: '2024-08-19'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- misc
- minecraft
- English
summary: 做了一下mc题，感觉还不错，不过这个漏洞(feature)没什么利用价值<br>Did a bit of mc challenge, felt pretty good, but the weakness (feature) is
  not much to exploit.
license: 版权归原作者所有
content_hash: sha256:8ed9ab387eb04bc49b14288f5d289d0dc2a6abe1c0323d9bd1ea340593b409b3
---

> **原文标题**：idekCTF 2024 minecraft - HACKED WP
> **作者 / 博客**：shenghuo2（[shenghuo2's Blog](https://blog.shenghuo2.top/)）
> **原文链接**：<https://blog.shenghuo2.top/posts/b8433cf>
> **发布日期**：2024-08-19 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

警告

本文最后更新于 2024-10-28，文中内容可能已过时。

## **Minecraft - HACKED:**

> By JoshL
>
> You might remember the [cat coordinate exploit](https://www.youtube.com/watch?v=TAUrzkOYLUk) used to find LiveOverflow. Well, pumpkin steve has captured LiveOverflow, and it is your job to find LiveOverflow again. But this time he left something else behind…
>
> PLEASE TEST YOUR SOLVE LOCALLY BEFORE STARTING AN INSTANCE
> After starting the instancer, run socat tcp-listen:25565,fork,reuseaddr openssl:<REMOTE_HOST_HERE>:1337 and join the server on localhost:25565
>
> [Instancer](https://instancer.idek.team/challenge/minecraft-hacked)
>
> [minecraft-hacked.tar.gz](https://idekctf-challenges.storage.googleapis.com/uploads/3ee20c5a584bd3c497ad3818ed8e6e31503078a044c4b2b4463f4c65d05cb406/minecraft-hacked.tar.gz)

这是主要代码

Here is the main code

```
package com.challenge;

import carpet.CarpetExtension;
import carpet.CarpetServer;
import carpet.api.settings.SettingsManager;
import carpet.fakes.ServerPlayerEntityInterface;
import carpet.helpers.EntityPlayerActionPack;
import carpet.utils.Messenger;
import com.mojang.brigadier.CommandDispatcher;
import com.mojang.brigadier.builder.LiteralArgumentBuilder;
import com.mojang.brigadier.context.CommandContext;
import com.mojang.brigadier.exceptions.CommandSyntaxException;
import net.fabricmc.api.ModInitializer;

import net.minecraft.block.BlockState;
import net.minecraft.block.pattern.CachedBlockPosition;
import net.minecraft.command.CommandRegistryAccess;
import net.minecraft.command.argument.BlockPosArgumentType;
import net.minecraft.command.argument.Vec3ArgumentType;
import net.minecraft.entity.EntityType;
import net.minecraft.entity.projectile.ArrowEntity;
import net.minecraft.item.ItemStack;
import net.minecraft.item.Items;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.command.ServerCommandSource;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.*;
import net.minecraft.world.GameMode;
import net.minecraft.world.GameRules;
import net.minecraft.world.TeleportTarget;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

import java.util.List;

import static net.minecraft.server.command.CommandManager.argument;
import static net.minecraft.server.command.CommandManager.literal;

public class Challenge implements CarpetExtension, ModInitializer {
   // This logger is used to write text to the console and the log file.
   // It is considered best practice to use your mod id as the logger's name.
   // That way, it's clear which mod wrote info, warnings, and errors.
    public static final Logger LOGGER = LoggerFactory.getLogger("Challenge");
   private static SettingsManager mySettingManager;
   private int bowInUse = 0;
   private boolean hasBow = false;
   private ServerPlayerEntity chalCaller;
   static {
      mySettingManager = new SettingsManager("1.0", "Challenge", "Challenge Mod");
      CarpetServer.manageExtension(new Challenge());
   }

   @Override
   public void onInitialize() {
   }

   @Override
   public void onGameStarted() {

   }

   @Override
   public void onServerLoaded(MinecraftServer server) {
   }

   @Override
   public void onTick(MinecraftServer server) {
      if(bowInUse > 0){
         ServerPlayerEntity ctfplayer = server.getPlayerManager().getPlayer("LiveOverflow");
         assert ctfplayer != null;
         if(bowInUse == 1){
            List<ArrowEntity> entities = ctfplayer.getWorld().getEntitiesByType(EntityType.ARROW, new Box(ctfplayer.getBlockPos()).expand(10), e -> e.getOwner().equals(ctfplayer));
            for(ArrowEntity entity: entities){
               entity.teleport(chalCaller.getX(), chalCaller.getY(), chalCaller.getZ());
            }
         }else if(bowInUse == 2){
            ((ServerPlayerEntityInterface)ctfplayer).getActionPack().stopAll();
         }
         bowInUse -= 1;
      }
   }

   public static BlockPos convert(Vec3d vec3d) {
      Vec3i vec = new Vec3i((int)Math.floor(vec3d.x), (int)Math.floor(vec3d.y), (int)Math.floor(vec3d.z));
      return new BlockPos(vec);
   }

   private int executeClone(CommandContext<ServerCommandSource> ctx) throws CommandSyntaxException {
      ServerWorld world = ctx.getSource().getWorld();
      BlockPos src1 = BlockPosArgumentType.getBlockPos(ctx, "src1");
      BlockPos src2 = BlockPosArgumentType.getBlockPos(ctx, "src2");
      BlockPos dst = BlockPosArgumentType.getBlockPos(ctx, "dst");
      BlockBox blockBox = BlockBox.create(src1, src2);
      BlockBox blockBox2 = BlockBox.create(dst, dst.add(blockBox.getDimensions()));
      if (blockBox.intersects(blockBox2)) {
         Messenger.m(ctx.getSource(), "r Boxes intersect");
         return 0;
      }

      int sz = blockBox.getBlockCountX() * blockBox.getBlockCountY() * blockBox.getBlockCountZ();
      if (sz > 32768) {
         Messenger.m(ctx.getSource(), "r Clone volume is too large");
         return 0;
      }

      BlockPos offset = new BlockPos(
            blockBox2.getMinX() - blockBox.getMinX(),
            blockBox2.getMinY() - blockBox.getMinY(),
            blockBox2.getMinZ() - blockBox.getMinZ()
      );
      for (int i = blockBox.getMinZ(); i <= blockBox.getMaxZ(); i++) {
         for (int j = blockBox.getMinY(); j <= blockBox.getMaxY(); j++) {
            for (int k = blockBox.getMinX(); k <= blockBox.getMaxX(); k++) {
               BlockPos srcBlock = new BlockPos(k, j, i);
               BlockPos dstBlock = srcBlock.add(offset);
               CachedBlockPosition cachedBlockPosition = new CachedBlockPosition(world, srcBlock, false);
               BlockState blockState = cachedBlockPosition.getBlockState();
               if(blockState == null) {
                  Messenger.m(ctx.getSource(), "r Region is unloaded");
                  return 0;
               }
               world.setBlockState(dstBlock, blockState, 2);
            }
         }
      }
      return 1;
   }

   private int executeChal(CommandContext<ServerCommandSource> ctx) {
      if(bowInUse != 0){
         Messenger.m(ctx.getSource(), "r Challenge currently running");
         return 0;
      }
      ServerPlayerEntity player = ctx.getSource().getPlayer();
      chalCaller = player;
      assert player != null;
      Vec3d pos = player.getPos();
      ServerWorld world = ctx.getSource().getWorld();
      MinecraftServer server = ctx.getSource().getServer();
      ServerPlayerEntity ctfplayer = server.getPlayerManager().getPlayer("LiveOverflow");
      assert ctfplayer != null;
      if(!hasBow) {
         ctfplayer.giveItemStack(new ItemStack(Items.BOW));
         ctfplayer.giveItemStack(new ItemStack(Items.ARROW));
         hasBow = true;
      }
      ((ServerPlayerEntityInterface)ctfplayer).getActionPack().start(EntityPlayerActionPack.ActionType.USE, EntityPlayerActionPack.Action.continuous());
      bowInUse = 20;
      return 1;
   }

   @Override
   public void registerCommands(CommandDispatcher<ServerCommandSource> dispatcher, final CommandRegistryAccess commandBuildContext) {
      LiteralArgumentBuilder<ServerCommandSource> cmd;
      cmd = literal("tp2"). // Create a tp command
            requires(ServerCommandSource::isExecutedByPlayer).
            then(argument("position", Vec3ArgumentType.vec3()).
            executes( (ctx) -> {
               ServerPlayerEntity player = ctx.getSource().getPlayer();
                    assert player != null;
               Vec3d pos = Vec3ArgumentType.getVec3(ctx, "position");
               player.teleport(player.getWorld(), pos.x, pos.y, pos.z, player.getYaw(), player.getPitch());
               return 1;
            }));
      dispatcher.register(cmd);

      cmd = literal("gmc").
            requires(ServerCommandSource::isExecutedByPlayer).
            executes( (ctx) -> {
               ServerPlayerEntity player = ctx.getSource().getPlayer();
                    assert player != null;
                    player.changeGameMode(GameMode.CREATIVE);
               return 1;
            });
      dispatcher.register(cmd);

      cmd = literal("gms").
            requires(ServerCommandSource::isExecutedByPlayer).
            executes( (ctx) -> {
               ServerPlayerEntity player = ctx.getSource().getPlayer();
               assert player != null;
               player.changeGameMode(GameMode.SURVIVAL);
               return 1;
            });
      dispatcher.register(cmd);

      cmd = literal("clone2").
            requires(ServerCommandSource::isExecutedByPlayer).
            then(argument("src1", BlockPosArgumentType.blockPos()).
            then(argument("src2", BlockPosArgumentType.blockPos()).
            then(argument("dst", BlockPosArgumentType.blockPos()).
            executes(this::executeClone))));
      dispatcher.register(cmd);

      cmd = literal("chal").
            requires(ServerCommandSource::isExecutedByPlayer).
            executes(this::executeChal);
      dispatcher.register(cmd);
   }

   @Override
   public SettingsManager extensionSettingsManager() {
      // this will ensure that our settings are loaded properly when world loads
      return mySettingManager;
   }

   @Override
   public void onPlayerLoggedIn(ServerPlayerEntity player) {
      LOGGER.info("Hello Carpet Mod. Someone joined!");
   }

   @Override
   public void onPlayerLoggedOut(ServerPlayerEntity player) {
      //
   }
}
```

简单看一下

Take a look.

LiveOverflow会在服务器创建的时候，在`[-100000,100000],200,[-100000,100000]`随机刷新

flag就生成在他脚下的`OAK_SIGN`

LiveOverflow will randomly refresh the server at `[-100000,100000],200,[-100000,100000]` when it is created.

The flag is generated at the foot of `OAK_SIGN`.

```
Random random = new Random();
		int bounds = 100000;
		int x = random.nextInt(-bounds,bounds);
		int y = 200;
		int z = random.nextInt(-bounds,bounds);
		BlockPos goalPos = new BlockPos(x, y, z);
		EntityPlayerMPFake.createFake(
			"LiveOverflow",
			server,
			goalPos.getX(), goalPos.getY(), goalPos.getZ(),
			0, 90,
			server.getOverworld().getRegistryKey(),
			GameMode.CREATIVE,
			true
		);
```

题目的mod注册几个命令：`tp2`、`gmc`、`gms`、`clone2`、`chal`

其中chal命令会让LiveOverflow射出一根箭，并传送到**我**的身上

The mod of the topic registers several commands: `tp2`, `gmc`, `gms`, `clone2`, `chal`.

One of these commands, chal, causes LiveOverflow to shoot an arrow and teleport it to **me**

```
	public void onTick(MinecraftServer server) {
		if(bowInUse > 0){
			ServerPlayerEntity ctfplayer = server.getPlayerManager().getPlayer("LiveOverflow");
			assert ctfplayer != null;
			if(bowInUse == 1){
				List<ArrowEntity> entities = ctfplayer.getWorld().getEntitiesByType(EntityType.ARROW, new Box(ctfplayer.getBlockPos()).expand(10), e -> e.getOwner().equals(ctfplayer));
				for(ArrowEntity entity: entities){
					entity.teleport(chalCaller.getX(), chalCaller.getY(), chalCaller.getZ());
				}
			}else if(bowInUse == 2){
				((ServerPlayerEntityInterface)ctfplayer).getActionPack().stopAll();
			}
			bowInUse -= 1;
		}
	}
```

但是这个箭搞不懂怎么利用，它又不需要朝向Owner

浪费半天，抓的包用不上

But I can’t figure out how to use this arrow. It doesn’t need to be facing the Owner.

Waste of time. I can’t use the packet I grabbed.

```
{
  "entityId": 1022,
  "objectUUID": "b9cb9a83-2c0a-4333-a7e5-0713ee64645b",
  "type": 3,
  "x": 39.43528277374672,
  "y": 317.28868964835226,
  "z": 6.067703714599523,
  "pitch": -64,
  "yaw": -65,
  "headPitch": 0,
  "objectData": 142,
  "velocityX": -46,
  "velocityY": -21170,
  "velocityZ": 0
}

{
  "entityId": 1021,
  "objectUUID": "59fc7ac2-6b18-471a-ab0e-bca7b36ed2ae",
  "type": 3,
  "x": 39.43528277374672,
  "y": 317.28868964835226,
  "z": 6.067703714599523,
  "pitch": -64,
  "yaw": 95,
  "headPitch": 0,
  "objectData": 142,
  "velocityX": 132,
  "velocityY": -21010,
  "velocityZ": -130
}
```

这是我同一个位置，连续抓的两个箭的数据

yaw ,vx,vy,vz 完全没有规律

This is the data of two arrows I caught in the same position, consecutively

The variation of yaw ,vx,vy,vz is not regular at all.

箭有一个效果，击中实体后，实体会按照反方向弹射

经测试 ，这个效果在远隔上万格的距离，也生效

The arrow has an effect that when it hits an entity, the entity will bounce in the opposite direction.

This effect has been tested to work even at a distance of tens of thousands of frames.

[![img](./images/01.webp)](https://file.shenghuo2.top/typecho/202408181520514.png?size=large)

[![img](./images/02.webp)](https://file.shenghuo2.top/typecho/202408181520527.png?size=large)

```
{
  "entityId": 1075,
  "dX": 145,
  "dY": 0,
  "dZ": 53,
  "onGround": true
}
```

实体收到攻击后，大概是这个值的变化

After the entity receives an attack, roughly this value changes

反正不如直接在游戏里根据实体位置的变化 来计算位置

**`tp2`+二分法**去追踪。`clone2`应该是用于快速的复制一个已经存在的平台用于放实体查看伤害

不过我选了一个不会主动移动的实体：`鱿鱼`（发光鱿鱼晚上也能看清）

Anyway, it’s better to just calculate the position in the game based on the change in entity position

**`tp2` + dichotomy** to track. `clone2` is supposed to be used to quickly duplicate an already existing platform for placing entities to see damage

But I picked an entity that doesn’t actively move: `squid` (glowing squid can be seen at night)

[![img](./images/03.webp)](https://file.shenghuo2.top/typecho/202408181521488.png?size=large)

多次`tp2`就能到达目标了

Multiple `tp2`’s will get you there.

[![img](./images/04.webp)](https://file.shenghuo2.top/typecho/202408181521391.png?size=large)
