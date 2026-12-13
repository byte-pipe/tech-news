---
title: Garage Door Spam – Harrison Was Here
url: https://blog.harrison.page/garage-door-spam/
site_name: hackernews_api
content_file: hackernews_api-garage-door-spam-harrison-was-here
fetched_at: '2026-11-20T22:10:55.088076'
original_url: https://blog.harrison.page/garage-door-spam/
author: harrisonpage
date: '2026-11-17'
description: In the beginning, my garage door opener worked fine. When the door opened or closed, I would get a notification. If I'm away from home and the door opens, so...
tags:
- hackernews
- trending
---

# Garage Door Spam

16 Nov, 2026

In the beginning, my garage door opener worked fine. When the door opened or closed, I would get a notification. If I'm away from home and the door opens, something weird is going down. The "myQ" app generally worked although it was encrusted with ads:

I continued using it because I trusted that notifications were meaningful...

...until recently (October 2026):

This is un-fucking-acceptable. As in, absolutely fucking not.

The manufacturer (Chamberlain) cut off third-party access to its APIs (via myQ) in late 2023. In response, I purchased a pair ofratgdo32devices to opt out of the bullshit.

ratgdo is a WiFi control board for your garage door opener that works over your local network using ESP Home or HomeKit

The device is a ~$62 board from ratcloud llc running open-source firmware that wires to the opener's existing terminals and speaks LiftMaster's Security+ 2.0 protocol locally.

These were easy enough to hook up. I won't reproduce the instructions here.

The bundle included six black wires, an auxiliary harness I didn’t need.

My router hands each board a fixed address at 192.168.0.192 and 192.168.0.245. Apple's HomeKit just worked and I'm able to control them with voice commands: “Hey Siri, open Door 1”

The devices have their own web interface:

When I was growing up, my father wired a mercury switch onto our garage door that lit up a light in the hallway when we'd left the garage door open. This was a valuable signal that helped our family avoid accidentally leaving the door open overnight. Since the ratgdo32 has a JSON status endpoint, I was able to rebuild Dad's solution in software with Slack:

The script runs at night checking for an open door:

*/10 
21
-23,0-5 * * * garage-watch

The repo maintainer made my day when I submitted atiny pull request: "Simple and useful. Happy to merge this. Thank you."

Both boards are now reachable over my Tailscale network, so my monitoring software can load /healthcheck. This required a custom route:

/Applications/Tailscale.app/Contents/MacOS/Tailscale 
set
 
\

 --advertise-routes
=
192
.168.0.192/32,192.168.0.245/32

After approving the route, my monitoring software can verify the hardware is working.

Everything runs locally with no cloud, and notifications now say who opened the door which myQ never did.

To anyone at Chamberlain responsible for myQ, I offer my sincerest Fuck You.

Toast this post