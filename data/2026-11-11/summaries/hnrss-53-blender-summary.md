---
title: 5.3 — Blender
url: https://www.blender.org/download/releases/5-3/
date: 2026-11-10
site: hnrss
model: llama3.2:1b
summarized_at: 2026-11-11T06:15:51.788052
---

# 5.3 — Blender

# New Features in Blender 5.3

## Overview

Blender 5.3 brings new features and improvements to the native 3D Gaussian Splat support. These features enhance the user experience and provide new ways to work with Gaussian Splats.

## Gaussian Splats

Gaussian Splats are commonly used to reconstruct 3D scenes from photos or videos. In Blender 5.3, new import and processing options are available for importing and working with Gaussian Splats.

## Importing and Processing Gaussian Splats

* Import Gaussian Splats from various file formats (PLY, SPZ, glTF)
* Process Splats with Geometry Nodes
* Render Splats in EEVEE, Cycles, and Workbench (solid mode)

## Point of View

* Representing Gaussian Splats as point clouds
* Using a new type to differentiate between Splats and special attributes
* Scale, rotation, radiance, and opacity attributes
* Radiance attribute provides access to the resolved radiance of the Splat

## RadiantFuture

* Default rendering of Splats uses an emissive shader
* Relighting Splats by replacing the Emission node with a hard surface BSDF (Diffuse BSDF)
* Performance optimization
* Rendering may produce inaccuracies due to differences between sRGB and linear color spaces

## CYCLES

## Divide and Shine

* Added support for the Principled BSDF with Dispersion
* Improved color management and interoperability
* See all rendering changes

## A diamond in the Rough

* Principled BSDF now supports Dispersion
* Reproduces the characteristic rainbow effect seen in glass and gemstones
* Roughness anisotropy is now supported by the Glass BSDF and transmission component

## Gone with Denoise

* Blender 5.3 integrates DLSS 4.5 Ray Reconstruction
* Delivers cleaner images faster by upscaling and reusing samples from previous frames
* Ray Reconstruction is used for ray tracing and other advanced rendering tasks

## Key Features

* Improved import and processing of Gaussian Splats
* Enhanced rendering capabilities
* New features and tools for working with Gaussian Splats
* Better support for advanced rendering tasks