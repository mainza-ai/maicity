# Play first: from reading about the town to living in it

> Contemplation prompted by a fair review: *"The site is too boring —
> more text than visual interactive gaming experience."* Diagnosis,
> doctrine, and the transformation now underway in `app/`.

## 1. Diagnosis (why it felt boring)

The application grew panel by panel, and every panel arrived as
*prose with a widget attached*. Twenty-plus sections of explanatory
text, in reading order, with interactivity buried inside each one.
The first screen asks you to *pick a door and read about it*. Nothing
invites your hands. The constellation, particle sky, and sim were
the exceptions — buried mid-page, after the paragraphs.

The deeper cause: we built documentation-shaped software. Each new
capability was explained thoroughly (good for trust, fatal for aliveness)
instead of being *staged* — turned into something you do with your
thumb in the first ten seconds.

## 2. Doctrine: show, don't tell (civic edition)

1. **First interaction < 5 seconds.** The first viewport must offer a
   thing to *do*, not a thing to read. (Week Quest now leads the grid.)
2. **Visual/interactive area ≥ text area** on every screen worth
   visiting. Text becomes captions, labels, and consequences — short,
   warm, plain. If a paragraph exceeds ~45 words on a phone screen,
   it becomes a visual, a game, or a link to depth.
3. **Every feature is a verb:** find the citation, time the gavel,
   tip the seesaw, close the mission, light the candle, place the
   asset — mechanics residents *feel*, mapped 1:1 to real civic acts.
4. **The week is the game loop.** Prepare → Meet → Decide → Follow →
   Report is already a game structure (quest → boss moment → loot =
   a kept promise → epilogue). Week Quest makes it playable end-to-end;
   the Living Town sim is its persistent world; Town Story is its replay.
5. **Juice with meaning only** (FRONTIER.md rule): stamps land, paths
   fill, capacities grow, the town reacts. Nothing moves decoratively.
6. **Depth on tap, never on top:** the essays (docs/) stay one tap
   away for those who want them — the surface stays playable.

## 3. Transformation map (text → play)

| Was (reading) | Becomes (doing) |
|---|---|
| Packet Copilot paragraph | **Find-the-citation hunt** in Week Quest stage 1 (+ pops remain) |
| Live meeting description | **Gavel timing game** — stamp in the golden zone (stage 2) |
| Budget explanation | **Seesaw challenge** — hit the target band, then lock (stage 3) |
| Mission list prose | **Check-off rush** — clear the board (stage 4) |
| Portal text | **Deliver the report** finale + stamp burst (stage 5) |
| Long intro paragraphs (Quiet Room, LLM, Location, Build) | Trimmed to ≤3 sentences; detail lives in linked docs |
| Constellation / particle sky / sim / build grid / map | Already visual — promoted, unchanged in spirit |

## 4. Metrics for "alive"

Time-to-first-interaction · interactions per session before first
scroll-past · quest completion rate · return visits ("did the town
change since Tuesday?") · sandbox→real bridge (LIVING.md). If a new
feature ships, it ships with its mechanic or a written reason why not.

## 5. Roadmap

1. **Now:** Week Quest playable loop + text trims (this commit).
2. **Next:** constellation becomes the quest map's backdrop (stations
   light as you complete them); sim agents react to quest progress.
3. **Then:** seasonal quest arcs (Budget Season, Welcome Week) per
   LIVING.md; Town Story frames generated from *your* quest run.

## 6. App-shell navigation (2026-12-12): no endless scroll by default

User critique, second form: *"I have to scroll forever to the bottom.
Like logging into a PlayStation/Netflix/Xbox — people don't have time
to scroll and read endless text. Make it intuitive like an iPhone."*

Response — the application is now an **app shell**, not a document:

- **Home = launcher.** Brand hero, then a tile grid ("Your town, at a
  glance"): Play the week, Constellation, Doors & packet, Live vote,
  Budget, Build together, Town map, Help, Quiet Room, AI Engine,
  Town Story, Browse everything. One tap opens one surface,
  full-screen focus, `‹ Home` view bar to return.
- **Bottom tab bar on every screen size** (Home · Doors · Map ·
  Build · Help) — the iPhone/console pattern, thumb-reachable;
  the floating Help button yields to it everywhere.
- **Focused views by default; scroll is opt-in.** The long page still
  exists behind "Browse everything" for deep reading/search engines,
  but no resident ever *needs* it. Search results now route through
  the same view switcher.
- **Jobs test applied:** one job per screen, direct manipulation,
  invisible chrome — the interface disappears into the town.

## Sources

Repo audit 2026-12-12 (24 sections, text-first hierarchy);
docs/FRONTIER.md (visual rules), docs/LIVING.md (sim), docs/MOBILE.md
(thumb-first), docs/STORYTELLING.md (Town Story).
