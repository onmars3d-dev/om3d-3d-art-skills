---
name: om3d-textures
description: Use when baking, painting or matching the textures, materials and light of a modeled 3D asset, when a render doesn't match its concept art, when paint, metal or rubber looks flat, chalky, too dark or too glossy, when planning dust, dirt or edge wear, when a mirrored part shows a shadow that isn't its own, or when the same look has to work in Blender, Three.js and Unreal.
---

# OM3D Textures

These rules come from texturing a full vehicle for Blender, the web and Unreal, and from what the artist sent back on the way. Use the project's numbers when it has them.

## Find the place before you fix it

Every fault in a render belongs to one of three places. Name the place first, then change that one and nothing else.

| What you see | Belongs to |
|---|---|
| Seen straight on, one finish has the wrong color or gloss. Where wear, dust, grain and soft shadow lie | Maps |
| It is right straight on and wrong at flat angles. Coated or see-through surfaces | Shader. If the coat is there, the light it mirrors |
| What the surface mirrors, and all finishes off by about the same factor | Light |

Match the concept without a tone curve (Standard in Blender), because AgX, ACES and Filmic change pale and dark finishes by different factors. Compare straight-on spots of every finish in both pictures, sRGB converted to linear. A factor that all finishes share is the light or the exposure, and 1.4 next to 1.5 counts as shared: change the lamps and leave the maps alone. A finish that is still off by more than about 15 % afterwards is a fault of that finish. Once straight-on views match, stop pushing the maps. They can't fix a shader or a light.

## Matte, but not flat

| Finish | Base roughness |
|---|---|
| Bare metal | .28 to .42 |
| Paint, powder coat | .32 to .45 |
| Hard plastic and trim | .40 to .50 |
| Rubber: tire sidewall, seals, floor mats | .44 to .54 |
| Cloth, rope, tire tread, soot, dust | .55 to .60 |

**The limit is .55. Only the last row goes up to .60.** That is lower than textbook values for rubber, plastic and cloth. Above it edges lose their clear highlight, and all the blacks look the same. Clamp the baked map at these two limits so noise can't climb over them, then read the highest value of each finish from the finished map.

## Painted surfaces get a clear coat

Paint that is right straight on and too dark at flat angles needs a clear coat: a thin glossy layer on top, while the paint below stays matte.

- Weight .6, coat roughness .15, IOR 1.5.
- Only on paint: `coat = .6 * paint mask * (1 - wear) * (1 - dust)`.
- Blender: Coat in the Principled BSDF. Three.js: `clearcoat` in `MeshPhysicalMaterial`. Unreal: the Clear Coat shading model.
- The coat is smooth even where the paint has grain. Blender and Three.js do that while the coat's own normal stays empty. If the paint's normal map also holds bevels or lettering, the coat gets a second map without the grain (Coat Normal in Blender, `clearcoatNormalMap` in Three.js). In Unreal coat and paint share one normal, so grain in the paint makes the coat sparkle. Weaken the grain where the coat is. For grain that has to stay strong, switch on Clear Coat Enable Second Normal in the project settings, give the material the normal without the grain and put the one with the grain into the ClearCoatBottomNormal node. That costs extra.
- Check it with the coat off and on, same camera. Panels seen straight on hardly change, panels at a flat angle reach the concept. If nothing changes there, or too little, the light it mirrors is missing or too dim.
- Sheen (fuzz) is for cloth. A lower paint roughness makes the whole panel look like plastic.

## One formula, one file of numbers

- Bake the clean asset. Dust, wear and paint are masks in a map of their own, and the shader mixes them in: `rough = lerp(rough, .60, dust)`, metal goes to 0, color goes to the dust color. Worn paint goes to primer, worn dark parts to a lighter shade of their own color. Bare metal only where it chips.
- Dust has a color of its own. In the color of the paint nobody sees it.
- Write every number of the look (dust and wear colors, dust roughness, slider limits, coat, glass tint, how bright the asset's own lamps glow) into one file next to the maps, for example `look.json`. Every engine reads it. Typed in three times, the numbers drift apart within a day. Only the asset's own lamps need a factor on top for each engine and light setup, because exposure differs. Keep it in the same file.

## Shared texels

Copies and mirrored halves that share texels may only show what is true at every place. Bake each copy separately, then keep the lightest shadow, the least dust and the least wear per texel. Leave out every spot where a copy lies hidden under another part. The contact shadow around a part that stands on one copy only comes from the renderer.

## Every engine gets its own light

Carry over the maps, the numbers file and the concept picture, not the studio lamps. Each engine has its own units, exposure and soft light, so copied lamps match nowhere. Build the light the way that engine wants it and compare with the concept there.

- **Blender:** area lamps, set so the factors of all finishes come out the same.
- **Three.js:** an environment map (dark ground, bright soft light above) does most of the work, plus one lamp for the shadow.
- **Unreal outdoors:** exactly one Directional Light as the sun, with Sky Atmosphere, Sky Light and fog, real light values and a fixed exposure.
- **Unreal studio:** no Directional Light. A Sky Light with a cubemap for the even part, and a few large Rect Lights as soft boxes. With Epic's Unreal MCP server connected, load its lighting skill before placing anything.

## Before the maps are final

1. Look at every state that will be shown: closed, open, taken apart, see-through, from below, clean and dusty.
2. Have someone judge them who didn't make them (a fresh agent with the concept picture). A third one tries to refute each finding, and you fix what is left.
3. Freeze the maps and say so. From here on, changes go into the shader or the light. Only a fault you can show in the map itself opens that one set again.
