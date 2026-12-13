---
title: Cozy Bytes 🍺 | Rust::Who Owns the Cat? 🐈🦀 - DEV Community
url: https://dev.to/_yourbrainbuffer_/cozy-bytes-rustwho-owns-the-cat-13ch
site_name: devto
content_file: devto-cozy-bytes-rustwho-owns-the-cat-dev-community
fetched_at: '2026-11-24T06:00:27.744538'
original_url: https://dev.to/_yourbrainbuffer_/cozy-bytes-rustwho-owns-the-cat-13ch
author: nyaomaru
date: '2026-11-20'
description: Hoi hoi! 😸 Happy Friday! Let's learn a tiny bit of Rust! 😸🍻 No complicated architecture. No giant... Tagged with rust, learning, beginners, programming.
tags: '#rust, #learning, #beginners, #programming'
---

Explains memory rules using friendly felines

Hoi hoi! 😸

Happy Friday! Let's learn a tiny bit of Rust! 😸🍻

No complicated architecture. No giant diagrams. Just a cat, a crab, and a little bit of ownership.

Grab a beer! 🍺

## 🐈 Ownership::This Is My Cat!

Rust has three simple ownership rules:

* Every value has an owner.
* There can only be one owner at a time.
* When the owner goes out of scope, the value is dropped.

Let's adopt a cat!

let
 
a
 
=
 
String
::
from
(
"cat"
)
;

let
 
b
 
=
 
a
;

println!
(
"{b}"
)
;

Enter fullscreen mode

Exit fullscreen mode

## 📦 Move::Wait... Where's My Cat?!

What happens if we try to useaagain?

println!
(
"{a}"
)
;
 
// ❌ Compile error!

Enter fullscreen mode

Exit fullscreen mode

WHAT?! WHERE IS MY CAT?! 🙀

Ownership moved fromatob.

Sorry,a. That's not your cat anymore. 😿

Rust remembers. Rust never forgets. 🦀

Small note: This behavior applies to non-Copytypes like String. Simple types such asi32implement Copy, solet b = a;copies the value and a can still be used. 😸

## 🤝 Borrowing::Can I Pet Your Cat?

What if we just want to borrow a value without taking ownership?

We can use a reference (&).

let
 
a
 
=
 
String
::
from
(
"cat"
)
;

let
 
b
 
=
 
&
a
;

println!
(
"{b}"
)
;

println!
(
"{a}"
)
;

Enter fullscreen mode

Exit fullscreen mode

WOW! Both work! 😸

astill owns the value.bis just borrowing it.

You can pet my cat, but you can't take it home. 😼

## ✏️ MutableBorrowing::The Cats Are Multiplying!

A shared reference (&) doesn't let us modify the borrowedString.

But a mutable reference (&mut) does!

let
 
mut
 
a
 
=
 
String
::
from
(
"cat"
)
;

let
 
b
 
=
 
&
mut
 
a
;

b
.
push_str
(
" and another cat"
)
;

println!
(
"{a}"
)
;

Enter fullscreen mode

Exit fullscreen mode

Output 👇

cat and another cat

Enter fullscreen mode

Exit fullscreen mode

Oh no.

The cats are multiplying. 🐈🐈

## 🦀 BorrowChecker::One Human at a Time!

Multiple humans can pet the same cat.

let
 
cat
 
=
 
String
::
from
(
"cat"
)
;

let
 
a
 
=
 
&
cat
;

let
 
b
 
=
 
&
cat
;

println!
(
"{a} {b}"
)
;
 
// ✅

Enter fullscreen mode

Exit fullscreen mode

Everyone is happy. The cat gets extra attention. 😸

But what if two humans try to brush the same cat at once?

let
 
mut
 
cat
 
=
 
String
::
from
(
"cat"
)
;

let
 
a
 
=
 
&
mut
 
cat
;

let
 
b
 
=
 
&
mut
 
cat
;
 
// ❌ Compile error!

a
.
push_str
(
" is fluffy"
)
;

b
.
push_str
(
" is SUPER fluffy"
)
;

Enter fullscreen mode

Exit fullscreen mode

Rust::ABSOLUTELY NOT. 🦀💢

So here's the rule:

* &— Many humans can borrow the cat for reading.
* &mut— Only one human can borrow the cat for modification, with no other active borrows.

Want to brush the cat? Wait until everyone else is done borrowing it!

The crab is just trying to keep our cats safe. 🐈💚

## 🍪 Summary::One Little Byte at a Time

* Ownership-> This is my cat.
* Move-> It's your cat now.
* &-> You can pet my cat.
* &mut-> You can brush my cat, but one human at a time.
* BorrowChecker-> The angry crab protecting our cats. 🦀

That's it for today's Cozy Bytes!

Rust looks scary sometimes, but we don't have to learn everything at once.

One little byte at a time. 😸💚

Happy Friday! 🍻

Submit

Preview

Dismiss

 View full discussion (24 comments)