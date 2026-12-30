# Technique evaluation matrix (16 consolidated techniques)

For each relevant visual task record APPLY, DEFER, or N/A and a reason. Set measurable acceptance criteria before rendering. These are options, not a mandatory shader list.

| Technique | Intended effect | Minimal alternative / relevant risk |
|---|---|---|
| Procedural noise | Controlled natural texture | Static or seeded texture; costly animated noise can flicker |
| Normal mapping | Surface relief without geometry | Draw line detail; correct tangent/color space |
| Roughness mapping | Vary specular response | Constant material roughness per surface |
| Ambient occlusion | Contact depth | Local soft contact shadow, not full-scene AO |
| HDRI lighting | Environmental illumination | Local area/key/fill lights; check image rights |
| Soft directional shadows | Grounded silhouettes | Local feathered shadow; no full-frame blur |
| Planar reflections | Mirror-like planes | Static reflected color; bounded extra render pass |
| Subsurface scattering | Translucent materials | Stylized edge tint; avoid expensive transparent layers |
| Particle systems | Weather, sparks, dust | Sparse cues with hard caps; reduced motion |
| Volumetric lighting/fog | Atmospheric depth | Static depth gradient or haze; avoid heavy ray marching |
| Motion blur | Perception of speed | Easing and pose timing; avoid obscuring captions |
| Colour grading | Visual mood and continuity | Restrained palette; preserve contrast/identity |
| Water caustics | Light patterns below water | Static or simple original light variation |
| Fresnel rim lighting | Edge separation | Drawn contrast outline; don't imply actual shader if simulated |
| Emissive bloom | Controlled glow | Local halo, no clipping/rapid flashing |
| ACES filmic tone mapping | Highlight and tonal handling | Engine-managed tonal transform only if supported; don't claim ACES from a generic grade |

Game/simulation: prioritise responsiveness, readable controls and a static alternative. Hybrid stickman: prioritize story, fixed identity, grounded motion and mobile captions; apply effects only to support the beat. Offline video: measure time and storage, not game FPS. Learning applications: never encode scores or suitability via decorative effects; keep accessible text and control paths.
