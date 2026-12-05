# SoulsBoss

A single-boss, Dark Souls-style action game built in **Unreal Engine 5.8** with **C++ and Blueprints**.
The player fights in a dark gothic arena, with combat built around stamina, dodge timing, and windows read from the animations.

> لعبة زعيم واحد بأسلوب Dark Souls على Unreal Engine 5.8، المنطق بـ C++ والربط والضبط بـ Blueprints. الواجهة عربية بالخط الأميري.

## Status

Work in progress, built in milestones (see [`PLAN.md`](PLAN.md), section 8):

| Milestone | Scope | Status |
|---|---|---|
| M0 | Project setup, build pipeline, gameplay video capture | Done |
| M1 | Animation inventory, character selection (Greystone vs. Sevarog) | Done |
| M2 | "Beauty slice": dark arena corner, lighting, locomotion, light combo | Done (49 FPS avg / 45 FPS p95 at 1600×900 on an RTX 3050 Ti Laptop) |
| M3 | Player combat: stamina, dash with i-frames, input buffer, cancel windows, lock-on, healing, hit reactions, death, training dummy | In review |
| M4 | Boss AI: chase, telegraphed attacks, two phases | Planned |
| M5 | Game feel, Arabic UI, audio, start/death/victory screens | Planned |
| M6 | Tuning | Planned |

## Architecture

- **C++ owns the logic** (`SoulsBoss/Source/SoulsBoss/`). Blueprints only assign assets and tune values.
  - `ASBCharacterBase`: shared health, state, and damage handling.
  - `ASBPlayerCharacter`: Enhanced Input, camera, lock-on, a combat state machine (free / attack / dash / heal / hit / dead), and an input buffer.
  - `USBHealthComponent` and `USBStaminaComponent`: health and stamina (regen delay and spend rules).
  - `USBWeaponTraceComponent`: sweeps the weapon during the hit window, hitting each target once per swing.
  - `ASBTrainingDummy`: target for combat testing.
  - `SBCombatTuning`: `USTRUCT` rows for DataTables.
- **Numbers live in data**, not code. [`SoulsBoss/Data/player_combat.csv`](SoulsBoss/Data/player_combat.csv) is imported into DataTables.
- **Original animations only.** Each character uses the animations made for it, with no retiming or splicing. Timing windows are read from the animation and written to the table ([`docs/m3-action-map.md`](SoulsBoss/docs/m3-action-map.md)).
- **Automated tests** use Unreal's Automation framework (`SoulsBoss.Combat.*` in `Source/SoulsBoss/Tests/`).
- **Editor automation**: Python scripts in `SoulsBoss/tools/` for level building, lighting passes, animation inventory, and recording review videos from Play-In-Editor.

## Controls

| Action | Input |
|---|---|
| Move | WASD |
| Light attack (3-hit combo) | Left mouse |
| Dash (i-frames) | Space |
| Heal | R |
| Lock-on | Tab / Middle mouse |

## Building

Requirements: Unreal Engine 5.8, Visual Studio with the C++ game development workload, and Git LFS.

```powershell
git lfs install
git clone https://github.com/iSaleh04/SoulsBoss.git
& 'C:\Program Files\Epic Games\UE_5.8\Engine\Build\BatchFiles\Build.bat' SoulsBossEditor Win64 Development -Project="<path>\SoulsBoss\SoulsBoss.uproject" -WaitMutex
```

**Third-party content is not included.** Their licenses don't allow redistribution. Add these free packs from Fab / Epic Launcher with **Add to Project**:
Paragon: Greystone, Paragon: Sevarog (also evaluated: Kwang, Grux), Medieval Dungeon, and the Temporal Anomaly statue sample.
See [`SoulsBoss/docs/assets-sources.md`](SoulsBoss/docs/assets-sources.md).

## Related

[HaresAlBahw](https://github.com/iSaleh04/HaresAlBahw) is the earlier prototype (Blueprint-only). Its lessons shaped this project's rules (see `PLAN.md`, section 0).
