---
title: remove.bg Is Shutting Down — Here's a Free, No-Upload Alternative - DEV Community
url: https://dev.to/akhourianmolkumar/removebg-is-shutting-down-heres-a-free-no-upload-alternative-4ebo
site_name: devto
content_file: devto-removebg-is-shutting-down-heres-a-free-no-upload-a
fetched_at: '2026-11-19T00:41:57.518402'
original_url: https://dev.to/akhourianmolkumar/removebg-is-shutting-down-heres-a-free-no-upload-alternative-4ebo
author: Akhouri Anmol Kumar
date: '2026-11-13'
description: On December 1, 2026 at 9:00 AM CET, remove.bg — the site that turned "one-click background removal"... Tagged with showdev, webdev, ai, webassembly.
tags: '#showdev, #webdev, #ai, #webassembly'
---

Built by a solo dev as a free replacement

OnDecember 1, 2026 at 9:00 AM CET, remove.bg — the site that turned "one-click background removal" into an entire category — pulls the plug on its standalone website. It's being folded into Canva, and the API crowd is being pointed toward Leonardo.ai. You can read the notice onremove.bg's own pricing page.

If your workflow just lost its favorite button:don't cry. Your hero is here.It's free, it runs in your browser, and it never uploads your photos.

It's calledAPIC Web, I built it solo, and this post is the official "shift here" announcement.

## What's actually happening to remove.bg?

Quick recap, because a lot of people are about to find out the hard way:

* The standalone site dies on Dec 1, 2026.Bookmarks, muscle memory, that one tab you always keep open — gone.
* Background removal moves into Canva, where it's a Pro-tier feature, not a free utility.
* Free was never really free.remove.bg's free tier only ever gave you preview-resolution downloads. Full-resolution cut-outs cost credits — roughly $9/month for 40 images.
* API usersare being migrated to Leonardo.ai's pricing.

So the real question trending right now is:"What's the best free remove.bg alternative that gives full-resolution transparent PNGs without a subscription?"

That's literally the question I built APIC to answer.

## Meet APIC Web — the free background remover that never uploads your photos

👉https://apic-studio.vercel.app/

APIC Web is a free online photo editor and AI background remover that runs100% on your device, inside your browser tab. The AI models are compiled to WebAssembly, downloaded once, cached, and executed locally. Your images are never sent to any server. Not for processing, not for "quality improvement", not for anything.

And the part that matters most for everyone migrating off remove.bg:

* ✅Full-resolution output— not a preview thumbnail
* ✅Transparent PNG / WebPwith edge refinement and color-fringe removal
* ✅No credits, no watermarks, no paid tiers— there is no pricing page because there is no price
* ✅No account required — for anything.Editing, AI tools, exporting, even batch ZIP downloads all work signed-out. There's an optional one-tap Google sign-in if youwantto join the community counter — if you don't, just ignore it. Sign-in is a community feature, not a gate.

## APIC vs remove.bg vs Canva: the honest comparison

APIC Web

remove.bg (until Dec 1)

Canva BG Remover

Price

$0, forever

Free previews; ~$9/mo for 40 full-res credits

Pro subscription

Full-res free downloads

✅ Unlimited

❌ Credits only

❌ Pro only

Photo uploads to a server

Never — on-device AI

Every image

Every image

Account needed

No (optional)

Yes

Yes

Bulk / batch removal

✅ Free Batch Studio → ZIP

Paid API

Pro feature

Works offline

✅ Free Windows app

❌

❌

## Why "no upload" isn't a gimmick — it's the architecture

Here's the dev-to-dev explanation of why APIC can be genuinely free while everyone else meters credits:

Cloud editors pay for GPU compute every time you click "remove background". That's why they ration you — credits, queues, paywalls. Their free tier is a funnel.

APIC flips the model:your device is the GPU.The segmentation and inpainting models run in your browser via WebAssembly. My per-image compute cost is exactly ₹0.00, so "free forever" isn't a marketing promise — it's a property of the architecture.

It also means APIC is the rare background remover you can safely use onID scans, client work under NDA, unreleased product photos, or anything you'd never paste into someone else's server.

### Three engines, picked for your hardware

Mode

First download

Built for

Light

~5 MB

Phones

Fast

~44 MB

Everyday use, any device

Maximum

~176 MB

Multi-pass accuracy, PC recommended

Models download once and are cached — repeat runs start fast. If a download fails, APIC retries automatically. Every AI result can be undone withCtrl+Z.

## Plot twist: it's not just a background remover

remove.bg did one thing. APIC is a full studio. Same tab, same zero-upload promise:

* 🧽 Remove Object— paint over anything and an on-device inpainting model fills it in, color-matched and re-grained to your photo.Ultramode usesLaMa(a large Fourier-convolution inpainting network, ~208 MB) for big/complex objects;Best/Fastuse the lighterMI-GAN(~28 MB) that works on phones. If a model can't load, it degrades gracefully: Ultra → MI-GAN → quick patch fill.
* 🔍 AI Upscale 2× / 4×—Real-ESRGAN(x4plus for max accuracy, a 5 MB fast model for phones).
* 🎨 Pro color suite— live histogram, RGB curves, an 8-band HSL mixer, 3-way color grading, white balance, tone and detail controls.
* 🎬 Export your grade as a.cubeLUT— a real 33×33×33 3D LUT you can drop intoDaVinci Resolve, Premiere, or Photoshop. Grade a still, carry the look into your video timeline. (Color-only operations are baked in; spatial effects like grain and vignette aren't, because they're not color transforms.) I haven't seen another browser tool do this.
* 🔁 Convert— PNG, JPEG, WebP, BMP, ICO, PDF, evenPSD with layers kept.
* 🗜️ Compress to a target file size— tell it "300 KB" and it searches quality levels for the best-looking image that fits. No guessing.
* 📐 Resize— exact pixels or percent, with step-down (multi-pass halving) resampling so shrinks stay crisp instead of muddy.
* 📦 Batch Studio— drop in many images, remove backgrounds / resize / compress / convert them all, download one ZIP. Free, on-device, no account.
* 📱 Social presets— exact-size profiles, banners, posts and stories for15 networks(Instagram, YouTube, X, TikTok, LinkedIn, Discord, Twitch, Spotify…), with safe-zone guides and automatic platform size limits. Export one size or a ZIP of all of them.
* ✨ One-click extras— auto-enhance, smart crop, fit subject, crop to subject.

## Prefer offline? There's a Windows app

Download APIC for PC— fully offline, same edit/convert/compress stack, no account needed to download or use it.

## FAQ (the stuff you're about to Google)

### What is the best free remove.bg alternative in 2026?

If you want full-resolution cut-outs with no credits and no uploads:APIC Web. It runs on-device AI in your browser and stays free because there's no server compute to pay for.

### Is APIC Web really free? What's the catch?

No paid tiers, no credits, no watermarks. The "catch" is that your own device does the work — which is also the privacy feature.

### Do I need to sign up to remove a background or export?

No.Everything works without an account, including exports and batch downloads. Google sign-in is optional — it exists for the community counter and update emails. Skip it freely.

### Are my photos uploaded anywhere?

Never. The only network traffic is the one-time model download from a CDN. Your images stay in your browser's memory, on your machine.

### Does it work on phones?

Yes — the Light engine is a ~5 MB model made for phones, and MI-GAN object removal works on mobile too.

### Can I remove backgrounds from many images at once?

Yes. Batch Studio processes a whole pile locally and hands you one ZIP. Free, no sign-in.

## Bookmark it before December 1

The remove.bg shutdown is going to strand a lot of people in three weeks. If this post found you before that happens — you're early, not late.

🔗apic-studio.vercel.app— open it, drop an image, hitRemove background. That's the whole onboarding.

I'm a solo developer, and APIC is a product ofAkhouri Systems. If it saves your workflow, do me one favor: share it with someone who's still mourning remove.bg. And if you want a feature, comment — I read everything.

Built with WebAssembly, stubbornness, and an HP 240 G9(my bro).— Akhouri Anmol Kumar, Akhouri Systems

Thanks to@effessdevbro for finding bugs in APIC, it helped me to make APIC perfect day by day

Submit

Preview

Dismiss

 View full discussion (137 comments)
 

Some comments may only be visible to logged-in visitors.Sign into view all comments.