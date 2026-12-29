---
name: cinematic-game-rendering
description: Improve the visual fidelity of an original 3D game, simulation, or interactive scene using geometry, physically based materials, reflections, lighting, atmosphere and color grading within a measured GPU budget.
---

# Cinematic game rendering

Start with the project's original scene and asset rights. Agree the target device, graphics engine, minimum frame rate and resolution; capture a baseline still and frame timings with the same camera and lighting. Never copy a protected game, vehicle design, level, soundtrack, or distinctive asset.

Work through these six passes independently; compare with the baseline after each pass:

1. Geometry: silhouette, bevels, coherent scale, meaningful details, correct normals and LODs; allocate polygons to visible detail. Use instancing and culling for repeated objects.
2. Materials: physically based base color, roughness, metalness, normal and occlusion maps using the engine's correct color space; distinguish material types and avoid uniform plastic surfaces. Use authorized texture sources.
3. Reflections: use environment maps first; add screen-space or planar reflections for surfaces where physically and visually justified. Limit render targets, update rate and reflection distance; planar mirrors are costly and not suitable everywhere.
4. Lighting: emissive surfaces and controlled HDR bloom, shadows and exposure; retain scene legibility and keep bright highlights from washing out UI.
5. Atmosphere: depth-aware haze/fog with plausible light scattering; use volumetric effects only where useful, with lower-quality fallback.
6. Grading and weather: intentional filmic tone mapping, restrained color grading and, where the brief calls for rain, particles, wet-material roughness, splashes and coherent reflections. Support reduced effects and avoid flashes.

Validate screenshot sequences in motion and daylight/night where relevant. Record frame-time p50/p95, GPU memory and browser/device support at target quality and a low-quality tier. Check occlusion, clipping, reflections, camera readability, game controls and loading cost. No claim of realism or speed without evidence. If performance regresses, revert or profile the expensive pass. Report before/after comparisons, settings, bottlenecks and next actions.
