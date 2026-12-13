---
title: 'GitHub - intel/intel-one-mono: Intel One Mono font repository · GitHub'
url: https://github.com/intel/intel-one-mono
site_name: hnrss
content_file: hnrss-github-intelintel-one-mono-intel-one-mono-font-rep
fetched_at: '2026-11-27T10:36:36.655775'
original_url: https://github.com/intel/intel-one-mono
date: '2026-11-26'
description: Intel One Mono font repository. Contribute to intel/intel-one-mono development by creating an account on GitHub.
tags:
- hackernews
- hnrss
---

main
Branches
Tags
Go to file
Code
Open more actions menu

## Latest commit

 

## History

91 Commits
91 Commits

## Folders and files

Name
Name
Last commit message
Last commit date
fonts
fonts
 
 
img
img
 
 
sources
sources
 
 
.gitignore
.gitignore
 
 
AUTHORS.txt
AUTHORS.txt
 
 
CONTRIBUTORS.txt
CONTRIBUTORS.txt
 
 
OFL.txt
OFL.txt
 
 
README.md
README.md
 
 
security.md
security.md
 
 
View all files

## Repository files navigation

# Intel One Mono Typeface

Introducing Intel One Mono, an expressive monospaced font family that’s built with clarity, legibility, and the needs of developers in mind.

It’s easier to read, and available for free, with an open-source font license.

Identifying the typographically underserved low-vision developer audience,Frere-Jones Typedesigned the Intel One Mono typeface in partnership with the Intel Brand Team and VMLY&R, for maximum legibility to address developers' fatigue and eyestrain and reduce coding errors. A panel of low-vision and legally blind developers provided feedback at each stage of design.

Intel One Mono also covers a wide range of over 200 languages using the Latin script. The Intel One Mono fonts are provided in four weights — Light, Regular, Medium, and Bold — with matching italics, and we are happy to share both an official release of fonts ready to use as well as editable sources.

## Using the Fonts

To install the fonts, please use the provided builds underReleases. Please refer to your software’s documentation for how to activate and use these fonts.

### Activating the Fonts in Code Editors

* VSCode - In Settings, search Font Family, then specifyIntel One Mono
* Sublime Text - Go to Sublime Text -> Preferences -> Settings and setfont_facetoIntel One Mono
* IntelliJ Platform - Go to File -> Settings -> Editor -> Font and set Font toIntel One Mono

### Font Formats

* We recommend the .otf or .ttf format for desktop use.
* The .ttf files are also well suited for mobile apps.
* The .woff and .woff2 fonts are optimized for web use.

### Screen Rendering and Size Ranges

We recommend using these fonts at 7 points and larger in print, 9 pixels and larger on screen. The .ttf, .woff and .woff2 fonts provided in the official release have been manually optimized for screen display, improving clarity and legibility, especially on Windows platforms.

### Available OpenType Features

Outside of the default characters, there are a few extra features that are accessible in some applications, as well as via CSS:

* Programming Ligatures:To use programming ligatures, activate thess01feature (Stylistic Set #1). Additional refinements are available viass02andss03: Stylistic Set #2 switches the <= and >= combinations to arrow forms (math contractions being the default otherwise), and Stylistic Set #3 additionally activates a “www” ligature.
* Alternate three:New in release 1.5. Alternate form for three added. The round top three, numerator, denomenator, superior and inferior can be activated with stylistic Set #4.
* Raised Colon:The colon is automatically raised in operators, to align with math symbols. For non-programming contexts, the raised colon can be applied contextually between numbers or activated generally. The contextual option is available viass11(Stylistic Set #11); for the global switch usess12(Stylistic Set #12) orsalt(Stylistic Alternates).
* Language Support:ccmpandloclfeatures ensure correct display across a wide range of languages. These are usually active by default. We recommend setting the language tag/setting in your software to the desired language for best results.
* Superior/superscript and inferior/subscript figuresare included via their Unicode codepoints, or you can produce them from the default figures via thesups(Superscript) andsubs/sinf(Subscript) features.
* Fraction numeralsare similarly available via thenumr(Numerator) anddnom(Denominator) features. A set of premade fractions is also available in the fonts.

### Activating Programming Ligatures in Code Editors

Programming ligatures are not active by default. To use them, activate the stylistic sets of your preference in your code editor. For example:

* VSCode - In Settings, add"editor.fontLigatures": "'ss01'"
* Sublime Text - In Settings, add"font_options": ["ss01"]

## Viewing and Editing Sources

### UFO Source Files: Instances

You will find editable sources in thesourcesdirectory. Theinstancessubfolder contains separate source files for each style of the typeface. Sources are provided in .ufo files, which contain complete artwork, links to OpenType features provided in separate .fea files, as well as meta information like naming and vertical alignments for each style of the typeface.

These are not installable fonts, but rather the source files that produce them: UFO (Unified Font Object) is an open, human-readable font source file format; you can find thefile spec here.
These sources were created usingRoboFont. Many other font editors will also be able to open .ufo files; we recommend using RoboFont version 4.4.

### Outline Formats

For instances, you will findpostscriptandtruetypesubfolders; these contain separate source files for the .otf format and the .ttf/.woff/.woff2 files respectively. Since the format for the outline drawings differs between these sets of formats, for best results we recommend using the postscript sources to create .otf fonts, and the TrueType sources to create .ttf, .woff, or .woff2 fonts.

### Generating Fonts

After making your desired edits, you can generate installable fonts directly from the font editor using its “Generate Font” functionality. If you use RoboFont, any install options should default to the ideal settings, but here they are for reference:

* For .otf builds, we recommend activating “Decompose” as well as “Autohint” options.
* For .ttf, .woff and .woff2 builds, we recommend activating the “Autohint” option only (see note on hinting below).
* In any case, we recommend using the “Release Mode” setting for best results.

### UFO Source Files: Masters

If you would like to apply edits across multiple weights, a more advanced yet potentially efficient way is to edit the masters. These are special sources that describe the extreme points in the design space — the lightest and heaviest weights for both roman and italic designs.

After editing masters, you will need to rerun interpolation to generate individual weights and styles within that design space. This requires the .designspace files enclosed with the masters. The designspace format is an open, XML-based format that describes interpolation spaces (format specificationfor reference). For a RoboFont-based workflow we recommendSkateboardfor interpolation; you can also use the freeDesignSpaceEditorextension to view and edit these files.

Note that masters are only available in postscript format, so they will be best for creating .otf fonts. If you need to make TrueType based builds from the masters, we recommendQuadraticConverterfor best quality conversion of the curves before generating .ttf, .woff, or .woff2 files; mind that the results will not match the provided instances precisely.

NB: The prepared instances contain some additional data that cannot be maintained through interpolation. For best results, compare new interpolations to the existing instance sources and update them accordingly, specifically the information accessible through the Font Info panels.

### Hinting Source

For TrueType-based formats (.ttf, .woff, .woff2 files), the official releases are manually optimized for screen rendering. These “hinting” sources are stored separately from the .ufo files, which do not contain any TrueType hinting information. When rebuilding TrueType-based formats, we recommend using the “autohint” option to achieve reasonable, though not identical screen rendering.

If you would like to access and edit manual hinting instructions, you will find these in the separate set of source files underhinting/truetype hinting source. These special TTF files will be viewable and editable usingMicrosoft VTT.

## Suggesting Edits

If you have requests for edits or additions to the official releases, please open issues and we will try to accomodate them.