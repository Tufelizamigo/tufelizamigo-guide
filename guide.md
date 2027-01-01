# Tufelizamigo server guide


## Joining

Everyone uses the same address, on Java or Bedrock.

| Game | Address | Port |
| --- | --- | --- |
| Java, 1.8 and newer | play.tufelizamigo.com | Leave empty |
| Bedrock | play.tufelizamigo.com | 19132 |

Bedrock names start with a dot, for example `.Steve`. Use the dot in commands.

## Playing

Right-click the items in your hotbar at spawn, or type `/menu`, and you can reach almost everything without commands.

### Start a fight

| What you want | Type this | Good to know |
| --- | --- | --- |
| Fight anyone | `/queue` | Add a mode to skip the menu: `/queue boxing` |
| Fight for Elo | `/ranked` | Or `/queue boxing ranked` |
| Fight in pairs | `/queue boxing 2v2` | Two against two |
| Fight a friend | `/duel Steve` | `/duel Steve boxing 3` picks the mode and best of 3 |
| Accept a challenge | `/duel accept Steve` | Or click Accept in chat |
| Fight a bot | `/bot` | `/bot sumo hard 3` also works. Modes: boxing, sumo, sword, nodebuff |
| Fight the same player again | `/rematch` | Works right after a match |
| Stop waiting | `/leavequeue` | Or click the red dye |
| Leave a match or go to spawn | `/leave` | Leaving a match against a player counts as a loss |

Bot fights never change your Elo, wins or leaderboard place.

### Parties and friends

| What you want | Type this | Good to know |
| --- | --- | --- |
| Make a party | `/party create` | Then `/party invite Steve` |
| Join a party | `/party accept Steve` | The leader can let anyone in with `/party open` |
| Fight inside your party | `/party split boxing` | Two teams. Leader only |
| Everyone against everyone | `/party ffa boxing` | Leader only |
| Fight another party | `/duel Steve` | Both of you need to be in a party |
| Talk to your party | `/pc hello` | Or start a message with `@` |
| Manage the party | `/party kick`, `promote`, `leave`, `disband`, `list` |  |
| Add a friend | `/friend add Steve` | They type `/friend accept` and your name. `/friend` shows who is online |

### Your kits, stats and look

| What you want | Type this | Good to know |
| --- | --- | --- |
| Move items in a kit | `/kits` | Saved for your next fights |
| Build your own kit | `/kits custom` | Use it from the duel menu |
| See stats | `/stats` | Or `/stats Steve` |
| See your tiers | `/tier` | Or `/tier Steve` |
| See past matches | `/matches` | `/matchinv Steve` shows their items after a fight |
| See the best players | `/leaderboard` | Or `/leaderboard boxing` |
| Pick effects and chat colours | `/cosmetics` | Unlock with wins or a + rank |
| Change settings | `/settings` | Duel requests, messages, scoreboard, night sky and more |

### Everything else

| What you want | Type this |
| --- | --- |
| Watch a fight | `/spectate` or `/spectate Steve` |
| Send a private message | `/msg Steve hi`, then `/r` to reply |
| Check ping | `/ping` or `/ping Steve` |
| Report a player | `/report Steve flying` |
| See the command list in game | `/help` |

## Tiers

Everyone starts at 100 Elo and tier LT6 in every mode. Win ranked fights to climb. Each mode has its own tier, and your highest one shows before your name.

| Tier | Elo you need | Tryout |
| --- | --- | --- |
| LT6 | 100 | No |
| LT5 | 500 | No |
| HT5 | 1000 | Yes |
| HT4 | 1500 | No |
| HT3 | 2000 | Yes |
| HT2 | 2500 | No |
| HT1 | 3000 | Yes |

- Beating someone with the same Elo gives 20, and losing takes 10. You never go below 100.
- Until you pass the tryout, you stay at the tier below it, even with more Elo.
- If your Elo drops below a tier, you lose that tier. You never repeat a tryout you passed.

### Get your tryout

1. Reach 1000, 2000 or 3000 Elo in a mode.
2. Type `/tryout sumo`, with the short name of your mode. A Mod, Admin or Owner has to be online.
3. Accept their duel and fight a best of 5. They decide if you pass.

### Give a tryout

For Mod, Admin and Owner. You can’t test yourself.

1. Type `/tryout` to see who is waiting.
2. Type `/tryout start Steve sumo` to send the duel.
3. After the fight, type `/tryout pass Steve sumo` or `/tryout fail Steve sumo`. You can also click the buttons in chat.

An Admin or Owner can use pass without a fight. Someone who fails can ask again.

## Game modes

There are 25 modes. Unless it says otherwise, you win by killing your opponent. The short name is what you type after `/queue` or `/duel`.

| Mode | Short name | What it is | Java version |
| --- | --- | --- | --- |
| Boxing | `boxing` | First to 100 hits. Nobody takes damage | Any |
| Sumo | `sumo` | Knock them off the platform | Any |
| NoDebuff | `nodebuff` | Healing potions, pearls and combos | Any |
| Debuff | `debuff` | NoDebuff with poison and slowness | Any |
| Combo | `combo` | No hit delay. Keep them in the air | Any |
| Gapple | `gapple` | Enchanted apples and strong swords | Any |
| OP | `op` | Very strong armour and swords | Any |
| Classic | `classic` | Iron armour, rod and bow | Any |
| Soup | `soup` | Right-click soup to heal | Any |
| Archer | `archer` | Bows only | Any |
| BuildUHC | `builduhc` | Rod, bow, lava and blocks. No natural healing | Any |
| Spleef | `spleef` | Dig the snow out from under them | Any |
| Pearl Fight | `pearlfight` | Three lives, a knockback stick and pearls | Any |
| Stick Fight | `stickfight` | First to five knock-offs | Any |
| SkyWars | `skywars` | Loot your island, then attack theirs | Any |
| BedWars | `bedfight` | Break the bed, then finish them | Any |
| Fireball Fight | `fireball` | BedWars with fireballs and TNT | Any |
| Bridge | `bridge` | Cross the bridge and score five goals | Any |
| Sword PvP | `sword` | Modern sword fighting with attack cooldown | 1.9+ |
| Axe PvP | `axe` | Axe, shield and crossbow | 1.9+ |
| UHC | `uhc` | Shield, axe and buckets | 1.14+ |
| Pot PvP | `pot` | Netherite, totems and potions | 1.16+ |
| SMP | `smp` | Netherite, shield and pearls | 1.16+ |
| Crystal | `crystal` | End crystals, anchors and totems | 1.16+ |
| Mace | `mace` | Wind charges and falling smashes | 1.21+ |

## Ranks and perks

The + ranks only change looks and comfort. None of them makes anyone stronger in a fight. Each one includes everything from the rank before it.

| Perk | No rank | + | ++ | +++ |
| --- | --- | --- | --- | --- |
| Blue tag after your name |  | `Steve +` | `Steve ++` | `Steve +++` |
| Fly at spawn |  | Yes | Yes | Yes |
| No wait between chat messages |  | Yes | Yes | Yes |
| Cosmetics that need wins | By winning | Up to 30 wins unlocked | All unlocked | All unlocked |
| Chat colours | White | White | + Teal, pink, gold, lilac | + Sunset, ocean, rainbow |
| Particle trail while walking at spawn |  |  | Yes | Yes |
| Supernova, Starlight and Thunderstorm effects |  |  |  | Yes |
| Special join message |  |  |  | Yes |

Pick colours, trails and effects in `/cosmetics`. The spawn trail uses your projectile trail, so choose one there first.

### Other ranks

| Rank | Tag | What they can do |
| --- | --- | --- |
| Media | Pink, before the name | Fly at spawn and use every cosmetic. No staff powers |
| Helper | Blue | Staff mode, staff chat, inspect, warn, kick, mute and see past punishments |
| Mod | Green | Helper, plus freeze, see inventories, lock chat, unmute, temporary bans, tier tryouts and flying at spawn |
| Admin | Red | Mod, plus ban, unban, `/practice`, every cosmetic, gamemode and teleport |
| Owner | Teal | Everything |

### Give someone a rank

Only the owner can do this, in game or in the console without the `/`. The player has to have joined once.

| What you want | Type this |
| --- | --- |
| Give + | `/lp user Steve parent set plus1` |
| Give ++ | `/lp user Steve parent set plus2` |
| Give +++ | `/lp user Steve parent set plus3` |
| Give +++ for 30 days | `/lp user Steve parent addtemp plus3 30d` |
| Give staff or Media a + rank too | `/lp user Steve parent add plus2` |
| Take every rank away | `/lp user Steve parent set default` |

For other ranks, use `media`, `helper`, `mod`, `admin` or `owner` after `set`. `set` replaces the rank they have now, and `add` keeps it.

## Staff and owner commands

Players without the rank can’t use any of these.

| Command | What it does | Lowest rank |
| --- | --- | --- |
| `/staff` | Turn staff mode on or off: invisible, with tools | Helper |
| `/sc hello` | Staff chat. Starting a message with `#` also works | Helper |
| `/inspect Steve` | Version, ping, stats and actions in one menu | Helper |
| `/warn`, `/kick`, `/mute` `Steve reason` | Punish | Helper |
| `/tempmute Steve 30m reason` | Mute for a time: `30m`, `12h`, `7d` | Helper |
| `/history Steve` | Past punishments | Helper |
| `/freeze Steve` | Stop a player moving. Run again to undo | Mod |
| `/invsee Steve` | See their items | Mod |
| `/chatlock` | Close or open chat | Mod |
| `/unmute Steve` | Undo a mute | Mod |
| `/tempban Steve 7d reason` | Ban for a time | Mod |
| `/tryout start Steve sumo` | Give a tier tryout. Use pass or fail after the fight | Mod |
| `/ban Steve reason`, `/unban Steve` | Ban for good, or undo it | Admin |
| `/practice status` | Matches, queues and how well the server is running | Admin |
| `/practice maintenance` | Only staff can join. Run again to turn off | Admin |
| `/practice broadcast hello` | Message everyone | Admin |
| `/practice endmatch Steve` | End a match with no winner | Admin |
| `/practice setkit boxing` | Your inventory becomes that mode’s kit | Admin |
| `/practice setelo Steve boxing 1200` | Set a rating | Admin |
| `/practice resetstats Steve` | Clear someone’s stats, Elo and tiers | Admin |
| `/practice backup` | Back up now | Admin |
| `/practice reload` | Load changed settings | Admin |
| `/practice rebuildspawn` | Repair the spawn | Admin |
| `/vulcan help` | Anti-cheat commands | Admin |
