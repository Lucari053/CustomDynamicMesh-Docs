# Crowd

Many animated characters cost mostly in animation, bodies and shadows. The crowd system lowers these for the ones far from the camera.

## Turn it on

Set **Join Crowd** on each component. Then adjust **Project Settings > Plugins > Meshlet Crowd**.

## Bands

The system ranks its members by distance to the camera, and fills the bands in order. The default ones are:

| Band | Members | Distance | Updates per second | LOD scale | Bodies |
| --- | --- | --- | --- | --- | --- |
| 1 | 24 | Any | Every frame | 1 | Follow the bones |
| 2 | 40 | Any | 30 | 1 | Follow the bones |
| 3 | No limit | 60 m | 15 | 2 | Follow the bones |
| 4 | The rest | Any | 8 | 4 | None |

Each band can also turn shadows off.

::: warning
In a band with no bodies, traces and physics go through the character. Keep bodies in every band your weapons can reach.
:::

## Out of view

A member that has not been drawn for a quarter of a second, and stands further than **Full Rate Distance**, is no longer posed. It keeps its root motion. **Hidden Rate** sets how often it updates.

## In game

**Set Config** on the Meshlet Crowd subsystem replaces the settings of the current world. Use it for quality levels. **Get Crowd Band** gives the band a component is in.
