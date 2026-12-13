---
title: 5.3 — Blender
url: https://www.blender.org/download/releases/5-3/
site_name: hnrss
content_file: hnrss-53-blender
fetched_at: '2026-11-11T06:02:11.849657'
original_url: https://www.blender.org/download/releases/5-3/
author: Blender Foundation
date: '2026-11-10'
description: Gaussian splats, DLSS denoising, light dispersion, EEVEE fisheye, Outliner sorting, ripple video editing, and so much more.
tags:
- hackernews
- hnrss
---

# Watch theRecapVideo

New features overview by Jonathan Lampel and Wayne Dixon from 
CGCookie
.

# Make a Splat

Welcome native3D Gaussian Splatssupport to Blender 5.3!

Import them as point clouds, experiment with Geometry Nodes, preview them in Workbench, and render them natively with EEVEE or Cycles.

## GaussianMagic

3D Gaussian Splats are commonly used to reconstruct 3D scenes from photos or videos. They consist of many small, soft, transparent blobs that combine to represent complex geometry and shading.

Blender can now import Gaussian Splats fromPLY,SPZ, andglTFfiles, store them as point clouds, process them with Geometry Nodes, and render them in EEVEE, Cycles, and Workbench (solid mode).

PLY file imported as gaussian splats, featuring DOGWALK by Blender Studio.

## Pointof View

Gaussian splats are represented as point clouds, using a new type to tell them apart and with special attributes:

* scale: A vector represneting the size of the splat.
* rotation: A quaternion to control the rotation of the splat.
* radiance:base: 4D Vector as base (DC) radiance of the splats, followed by opacity.
* radiance:sh_{index}: Coefficients of the spherical harmonics bands >= 1. The order is<L=1 M=-1>,<L=1 M=0>,<L=1 M=1>,<L=2 M=-2>… whereLis the band index andMis the basis function.

Read Manual

## RadiantFuture

By default, a 3D Gaussian Splat is rendered using an emissive shader. The radiance attribute provides access to the resolved radiance of the splat at the current shading point.

There is rudimentary support for making the splat relightable by replacing the Emission node with a hard surface BSDF such as Diffuse BSDF.

Performance is still being optimized. Rendering may produce inaccuracies due to differences between the sRGB space used by most Gaussian Splat authoring tools and Blender’s linear color space, particularly in areas with low opacity and high radiance.

Simple example of relit Gaussian Splat.

# More About Shading

* Added support for sevenGeometry Nodes
* Improvedcolor managementinteroperability
* Seeall rendering changes

##### CYCLES

## Divide andShine

The Principled BSDF now supportsDispersion!

Turn ordinary glass and diamonds into beautiful little rainbows by splitting white light into its colorful components.

Cycles Dispersion overview on YouTube by 
Chris Tyler

Butterflies specter shader
 by 
Cartesian Caramel

##### CYCLES

## A diamondin theRough

With Dispersion in theTransmissionpanel, the Principled BSDF can now reproduce the characteristic rainbow effect seen in glass and gemstones. This corresponds to OpenPBR v1.1.1.

Roughness anisotropyis also now supported by the Glass BSDF and the transmission component of the Principled BSDF. It behaves just like anisotropy for specular reflections.

Read Manual

##### CYCLES

## Gone withDenoise

Blender 5.3 integratesDLSS 4.5 Ray Reconstructionas a new denoiser, delivering cleaner images faster by upscaling and reusing samples from previous frames.

Think Cycles looks with EEVEE responsiveness.

NVIDIA DLSS brings near-final render quality to the viewport, making lighting and look development faster and more responsive while virtually eliminating flickering between frames during animation playback.

Find it in the Denoise panel under Render properties, Sampling.

DLSS denoising requires NVIDIA driver version 620 or newer.

Learn More

Ready toSpark

Blender 5.3 brings native support forNVIDIA RTX Sparkdevices running Windows 11, including memory optimizations.

Learn More

##### EEVEE

# Lights MeetMaterial Nodes

Material Lighting nodesallow authoring how the Material reacts to Lights.

This can, for example, be used for toon and stylized shading, but also for complex physical effects like iridescence.

All the nodes you need to adjust lighting to your liking.

## Lightingto Your Liking

Per-light data, evaluation, and shadow information are now available in the Shader Editor, giving you more control over how materials respond to individual scene lights.

Four new nodes and two that received a “Light” mode/space:

* Light Accumulation: Evaluates its inputs for each light in the scene and accumulates the results.
* Light Info: Exposes light data properties (Color, Power, and Position).
* Light Evaluation: Evaluates position-dependent light properties (Diffuse/Specular Term, Attenuation Mask, Direction, and Distance).
* Shadow Raycast: Outputs a shadow mask value for the light being shaded.
* Attribute(Light Mode): Queries custom properties from the Light Object or Light Data being evaluated.
* Vector Transform(Light Space): Transforms coordinates to and from the local space of the light being evaluated.

## AWiderPerspective

EEVEE can now render panoramic cameras, supporting all types of projections, from equirectangular and cubemap formats to various fisheye models and mirror ball.

EEVEE fisheye matching Cycles 1:1

The current implementation has a few limitations: depth of field, raytracing, and volumetric temporal reprojection in the viewport are not yet supported.

Learn More

# More inEEVEE & Viewport

* Sky Texture now showsSun Disc
* Vulkanis now default
* Raytraced Shadowsin Workbench
* Seeall EEVEE & Viewportchanges

##### COMPOSITOR

## SideEffects

You can now stackEffectson your scene just like you would modifiers or constraints.

Applying compositing effects has never been easier.

Scene Effects stack featuring 
Storm
 by Blender Studio

New 
Compositor & Effects
 tab in the Properties editor.

## One-click,Bloom!

Choose from built-in effects such asBloom,Chromatic Aberration,Film Grain, andVignette, as well as effects from online asset libraries or your own custom compositor node groups.

Internally, each effect is its own node group, with its output passed on to the next effect.

You can further customize effects at any time in the Compositor editor.

Read Manual

##### COMPOSITOR

## BundleUp

17 Geometry Nodesare now supported in the Compositor, bringing a range of new capabilities acrossbundles, math and logic, and utility operations.

This includes bundle support withGet Bundle Item,Store Bundle Item,Combine Bundle,Typed Bundle, andSeparate Bundle.

Math and logic nodes such asBoolean Math,Compare,Float to Integer,Integer Math,Matrix SVD,Combine Transform, andSeparate Transform. Plus utility nodes includingHash Value,Random Value,Is Viewport,Import Text, andBone Info.

See All Compositing Nodes

## PlayFast

Playback is nowup to 2x fasteron GPU, particularly when playing back EXR sequences.

The interactive compositor now supportsplayback caching. It can be enabled from the sidebar, Options panel.

Anisotropic Kuwaharais nowup to 10x fasteron Apple GPUs, 2x faster on NVIDIA GPUs, and 25-30% on CPU.

* Blender 5.2
* Blender 5.3

* CPU
* NVIDIA GPU
* Apple GPU

* Relative time to process Anisotropic Kuwahara filter. Lower is better.

# More inCompositor

* Blend nameas default file output name
* Text Infooverlay
* Gizmossupport for transform nodes

See all Compositing changes

# Study theartwork

Blender splash artwork source files are available for you to play with!

 Download Blend File (337 MB)

More Splash Blend Files

OVERGROWN, by Blender Studio

The new 
File
 → 
Project
 menu, to create, open and access projects.

##### CORE

## Blender, meetprojects.

Until now, Blender’s preferences (such as asset libraries) were shared across all projects, and it was up to users to keep related files and resources organized.

Blender now supports projects, giving you a way to group related files, share resources, and manage settings across an entire project, whether you’re working alone or as part of a team.

## EverythingEverywhereAll In a Project

Projects support custom variables that can be used throughout a project, such as a character’s name or a frequently used file path.

Per-project asset libraries and color management configurations are also supported. You can even set up a custom splash screen for your project, providing quick access to its files and other recent projects.

Add-ons and other extensions per-project will follow in future Blender versions.

Projects are entirely optional, most of the time you’ll probably work without one.

Learn More

Project-specific splash and color management configuration.

##### ASSETS

# Asset Libraries ♥ Extensions

Asset libraries can now be shared as extensions! Just like add-ons or themes.

Browse hundreds of public domain assets available on the Extensions platform via theGet Extensionstab and install them directly from within Blender.

Create and share your own asset library extension. Optionally, access can be controlled viaauthentication tokens.

Browse Asset Libraries

Read Manual

A selection of public domain assets by the popular library Poly Haven is now available from within Blender. No add-ons required.

See All Changes to Assets

##### GREASE PENCIL

## Drawn toSelect

Draw Mode now has its own selection tools:Tweak,Lasso,Box, andCircle. Select strokes and adjust them right where you draw.

Move, rotate, scale, duplicate, copy, paste, and delete strokes using the usual shortcuts, or access all these actions from the new Stroke menu.

Read Manual

## CarveDiem

Meet the newCarvertool in Draw Mode.

It cuts shapes using properBooleansubtraction, creating clean cuts in strokes and fills based on a lasso selection. Holes are created automatically when needed.

When a shape has both a stroke and a fill, carving a hole into it also creates a stroke around the hole. Fills that are split apart become separate shapes, making them easy to sculpt further.

Read Manual

The new Carver tool uses booleans to cut through strokes and fills.

Fill with color multiple regions at once using the new Fill tool in Blender 5.3.

## One Tool toFillThem All

The Fill tool can now fill multiple regions at once.

Simply draw a path across multiple regions to fill them all as a single shape, with no gaps or borders in between.

Read Manual

## RampIt Up

Gradient fills now use a ColorRamp input instead of being limited to just two colors.

Read Manual

Assign 
Flip View
 a shortcut or add it to Quick Favorites for easy access.

## FlipOut

Mirror the camera view horizontally with the newFlip Viewoperator to evaluate the composition from a different perspective and spot asymmetry or visual imbalances.

This only affects the viewport display. It does not change the camera object’s transform or the final render, which remains unchanged. Use the operator again to restore the original orientation.

Flip View has no shortcut assigned by default, but you can assign your own through the right-click menu or add it to Quick Favorites (Q) for easy access.

Read Manual

See all Grease Pencil changes

##### I/O

## USD Collection Importer

Collections can now be associated toimporters.

Similar to theCollection Exportersintroduced in Blender 4.2 LTS, Collection Importers make it easy to re-import data with a single click, without having to navigate menus or adjust settings repeatedly.

Configure them through theImporterspanel underCollectionProperties. Settings are stored in .blend files, making them easy to share and preserving them across Blender sessions.

Only the USD importer is supported in Blender 5.3.

Read Manual

Learn More

See allUSD,Alembic,glTF,OpenEXR, and other I/Ochanges.

##### VIDEO SEQUENCER

## Cutto the chase

The Video Sequencer gets a fullripple editingframework, a rewrittenbladetool, and a long list of editing, interface, and performance improvements, including initialOpenTimelineIOsupport.

## Ripple,Shuffle,Overwrite

WelcomeRippleediting to Blender 5.3!

This new overlap mode automatically moves strips forward or backward as edits are made, maintaining timeline continuity without the need to manually close gaps.

Ripple,Shuffle, andOverwritemodes are now consistently used across editing operations. Switch between them while moving strips usingR,S, andV.

## Making Waves

Complete the ripple workflow with these handy operators:

Ripple Add: HoldShiftwhile dragging and dropping strips to insert them using ripple behavior, automatically making room in the timeline.

Ripple Trim: Trim selected strips at the playhead and automatically close the resulting gaps. UseShift+QorShift+Wto trim from either side.

Ripple Delete: Delete selected strips and move subsequent content back to close the gaps. UseShift+X.

## CuttingEdge: Blade 2.0

Splits are now visualized as a line when usingBladeand as a region when usingBox Blade. Tooltips display frame values at the split location, while a real-time preview shows the frame beneath the cursor.

Press and holdCin the timeline to temporarily activate the Blade tool.Release it to switch back to the previously active tool.

Read Manual

But wait, there’s more:Hardware decoding,thumbnailsupport forSceneand other strips,OpenTimelineIOimport and export, and much more.

See all Video Sequencer changes

##### USER INTERFACE

## Search. Sort. Scribble.

Blender 5.3 gets more than a layer of polish. Long-awaited quality of life features and improvements that make this release take a leap in usability.

## SortedOut

Arrange your objects freely withcustom sortingin the Outliner. Finally.

Switch back to alphabetical order from the header popover.

Plus improvements to filtering, drag-and-drop behavior, and hierarchy management.

See all Outliner changes

Place objects anywhere you want in the Outliner.

Press 
Ctrl/Cmd + F
 to find anything in the sidebar.

## SideQuest

Sidebars in all editors now supportsearch, making it possible to find any property or operator, even inside tabs created by add-ons.

PressCtrl/Cmd + Fwhile hovering the sidebar and start typing right away, or through the context menu of the tabs and panels.

To clear the search, pressAlt/Option + F.

## MarkitDown

The Blender UI now supports rendering basicMarkdownformatting.

In node editors, write markdown directly in the newCommentnode, or in regular layouts for scripts/add-ons through thelabel_markdownwidget. Another handy widget for long strings islabel_multiline, it behaves just like labels but allows text to wrap.

Read Manual

New 
Comment
 node to annotate node trees, with Markdown support. Rendered node on the left, Edit mode on the right.

But wait:IME support, improvedtooltips,box-selectgesture, browsable node editorcontext paths, betterAttribute Vieweroverlay,Curvewidget selection, and more!

See all User Interface changes

# What’sNext?

Blender on tablets, texture layers, animation layers? Show your support for upcoming development projects and help shape the future of Blender.

See Blender’s Roadmap

# BUT WAIT,THERE’SMORE

Geometry Nodes

* Volume Gridsnodes
* Construct Curves
* NURBSinput nodes
* See allGeometry Nodeschanges.

Modeling

* Loop Tools
* New primitive:Quad Sphere
* Snap to Origin
* See allmodelingchanges.

Sculpt, Paint, Texture

* Multires now supportstexture display in Sculpt mode.
* Automaskingin Vertex & Weight Paint.
* ImprovedWeight Paintdefault.
* See allSculpt, Paint, Texturechanges.

Core

* ImprovedUndo.
* Linking & Appendingimprovements.
* See allCorechanges.

Animation

* Copy Paste World Space
* Convert Rotation Mode
* ImprovedPlayback.
* Posechanges.
* RigifyB-Bone segments.
* Batch renameTimeline Markers.
* See allAnimation & Riggingchanges.

Python API

* Access to all and selectedmarkers.
* OpenEXRandOpenTimelineIOmodules.
* Bettercolor space interoperability.
* See allPython APIchanges.

Plus hundreds of bug fixes, code cleanups and refactors.See thefull list of changes.

## CREDITS

Blender is a community project.Learn more on how you cancontribute to Blender.

List of developerswho contributed to Blender 5.3 and all-time contributors.

Splash artwork:OVERGROWN, by Blender Studio

Cycles diamonds render byChris Tyler. Butterflies specter shader byCartesian Caramel. Grease Pencil drawings by Vivien Lulkowski from Blender Studio, Cowboi and Storm byBlender Studio.

Huge thanks to everyone involved! 🧡

The Blender team. November 10, 2026