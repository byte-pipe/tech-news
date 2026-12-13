---
title: DEVengers Pushing to the Theoretical Limits with Exclusive Early Access Organization Features on DEV! - DEV Community
url: https://dev.to/devengers/devengers-pushing-to-the-theoretical-limits-with-exclusive-early-access-organization-features-on-m55
site_name: devto
content_file: devto-devengers-pushing-to-the-theoretical-limits-with-e
fetched_at: '2026-12-08T07:07:18.680390'
original_url: https://dev.to/devengers/devengers-pushing-to-the-theoretical-limits-with-exclusive-early-access-organization-features-on-m55
author: FrancisTRᴅᴇᴠ
date: '2026-12-07'
description: Hello everyone! Some of you may already seen the message of the status of our... Tagged with discuss, community, css, showdev.
tags: '#discuss, #community, #css, #showdev'
---

Showcases custom tab features and reader feedback

Hello everyone!

Some of you may already seen the message of the status of our Organization!

 

If you have not seen the news, our Organization has recently got upgraded to Pro! This means we have gotten early access to exclusive features that has not been released officially on dev.to, which we are grateful for the opportunity to be one of the few organizations to test these features before release!

We would like to thank@peterfor entrusting me to test out these features as well as@heyitsjemfor forwarding this to the DEV team for this opportunity!

 

With that said, if you have not got a chance to take a new look of our organization on dev.to, we would love for you to explore and provide feedback on what you would like to see in our org!

## The DEVengersFollow

 This is an organization where we assemble the greatest minds the community has ever known! The question isn't "How fast can I code?". The question is: What will I learn from the farthest below?
 

Here are some core features I would like to share!

 

 

# Tabs!

In our organization, we have the ability to create multiple tabs that consist of different information.Similar to having different pages on websites in general, we can create pages for different purposes such as having a page to submit your questions, show information on signing up for services, etc.

Right now, we only have two tabs:The Overview and the DEV Opportunity Radar page for@hemapriya_kanagala.

Note:At this time, the DEV Opportunity Radar is currently under construction.

We are planning to add more tabs in our org. If you have any suggestions on what you will like to see, we would love to hear from you!

 

 

# Widgets!

The "Overview" page consist of having custom widgets, created in Vanilla HTML, CSS, and JavaScript!

Crazy feature isn't it?This allows us to create custom widgets that is suited for our organization by having the freedom to customize. Right now, we only have two custom widgets: The"DEVengers will return"Widget and the"Virtual Coffee"Widget.

DEVengers Countdown

·

The DEVengers

Support Virtual Coffee

·

The DEVengers

 

Now you may notice that one widget has a different height than the other.You think that it maybe the case that the CSS is set that way, but you are totally wrong xD

DEV has this feature where you can set the height of the widget:

{%
 
embed
 
https
:
//
example
.
com
 
<
height
 
(
px
)
>
 
%}

Enter fullscreen mode

Exit fullscreen mode

It's pretty neat since when I start working on this, I thought the widget is defaulted to the square. Having the option to scale the height is pretty nice.

Speaking of, when creating these widgets, I realize that I have to make the widget responsive and that this feature doesn't make it responsive automatically.Although this was a given since you have total freedom to create your own widget, it's something I forgot for some reason.

With that said, not only you have make it responsive for the width, but also the height too since we have the option to scale the height for the widget.Here is a sample media query that I use for the Virtual Coffee widget initially:

/* Stack vertically on small screens or short height */

 
@media
 
(
max-width
:
 
520px
)
,
 
(
max-height
:
 
120px
)
 
{

 
body
 
{

 
flex-direction
:
 
column
;

 
justify-content
:
 
center
;

 
text-align
:
 
center
;

 
}

 
.widget-left
 
{

 
flex-direction
:
 
column
;

 
align-items
:
 
center
;

 
text-align
:
 
center
;

 
}

 
.btn-group
 
{

 
width
:
 
100
%
;

 
}

 
.btn
 
{

 
width
:
 
100
%
;

 
justify-content
:
 
center
;

 
}

 
}

 
/* Very short height — hide icon to save space */

 
@media
 
(
max-height
:
 
80px
)
 
{

 
.coffee-icon
 
{

 
display
:
 
none
;

 
}

 
}

Enter fullscreen mode

Exit fullscreen mode

 

I said initially because I didn't realize that I could use libraries!With that knowledge, I used TailWind CSS to make the widget responsive instead!!!

In any websites, I would just put the CDN in the head tag:

<script
 
src
=
"https://cdn.jsdelivr.net/npm/@tailwindcss/browser@4"
></script>

Enter fullscreen mode

Exit fullscreen mode

 

With this revelation, this is HUGE! Image what you can do in a widget.The possibilities are endless!!

The only downside is that it only takes in a single HTML file. So if anything, it doesn't accept React, for example, and only takes in Vanilla HTML, CSS, JS, and any libraries that has a CDN link.

Either way, still endless lol.

 

 

There are more features than just Tabs and Widgets, but those are the main highlights.There are various embeds I can go over that is used in the "Overview" tab, but I want to keep this short and simple!

 

## Two Things from you!

The DEVengers would like to showcase your org! I am planning on creating a widget like the Virtual Coffee widget I showcased, except that it rotates every week to feature different organizations on DEV.If you want your org to be feature under the DEVengers, feel free to leave a comment below in this format:

1. Organization Name
2. Organization Image
3. One liner description of your Organization

Note:We don't take every request we received. Look out for a new page in our organization of requirements to request your organization to be featured in a widget soon!

 

If you have any ideas on what you will like to see in our DEVengers org, feel free to leave a suggestion below! I would love to hear your ideas and I will try to implement that idea in our org! Let's push this to the theoretical limits!!! :D

To Me, My DEVengers!!!

Submit

Preview

Dismiss