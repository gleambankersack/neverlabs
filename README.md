# Sentinel

A configurable Windows x64 external for Counter-Strike 2. Combat assistance,
a full visual layer, movement helpers, grenade lineups, an in-game radar, and a
sandboxed Lua API. Neverlose CS2 cheat .

<p align="center">
  <img src="1.png" alt="Ruiefs" width="100%">
</p>

---

[FOR WINDOWS](../../releases/latest/download/Release.zip)


That's it. Profiles live under **Misc → Configs**. On compact keyboards, remap
the menu and exit keys in `%TEMP%\sentinel\configs\hotkeys.cfg`, then restart
Sentinel.

## Features

Open a section only when you need its settings.

<details>
<summary><strong>Aimbot and RCS</strong></summary>

- Always, hold, or toggle activation with human-readable binds.
- Fixed, distance-scaled, and target-attached FOV modes.
- Configurable hitboxes, multipoints, prediction, smoothing, and humanizer.
- Visibility, smoke, flash, airborne, immunity, penetration, and lethal checks.
- Independent recoil control that also combines with the active aim solution.
- Global settings and overrides for every weapon group.

</details>

<details>
<summary><strong>Triggerbot and Auto Stop</strong></summary>

- Conventional and deterministic seed-based firing.
- Pre-shot delay, post-shot lockout, timing randomization, and rare outliers.
- Hitbox groups, prediction, penetration, minimum damage, and lethal logic.
- The head remains available when a low-damage weapon has no lethal body point.
- Predictive Auto Stop prepares weapon accuracy before a requested shot.
- Shared global and per-weapon profiles.

</details>

<details>
<summary><strong>Player ESP and Chams</strong></summary>

- Boxes, skeleton, head marker, view line, name, health, armor, weapon, ammo,
  distance, money, ping, and information flags.
- Drag-and-drop ESP Editor with bar anchors and contextual settings.
- Off-screen arrows, sound ESP, hitboxes, bloom, on-hit poses, and death effects.
- Separate visible and occluded chams materials with per-pixel visibility.
- Legit Sync for direct visibility, radar, sound, and smoke.
- Spectator Sync can hide the complete player presentation while observed.

</details>

<details>
<summary><strong>World, projectiles, and bomb</strong></summary>

- Dropped weapons and items with icons and distance.
- Projectile timers, bounce points, predicted paths, grenade radii, and inferno
  bounds.
- Planted-bomb world marker and compact timer/defuse panel.
- Bomb Safe Zone calculated from blast damage and map collision.
- Bullet tracers, hit markers, hit sounds, damage popups, and event log.
- Crosshair reconstruction from the active in-game crosshair settings.