---
title: Cozy Bytes 🍺 | Rust::How Long Can I Borrow Your Cat? 🐈🦀 - DEV Community
url: https://dev.to/necoz/cozy-bytes-rusthow-long-can-i-borrow-your-cat-405i
site_name: devto
content_file: devto-cozy-bytes-rusthow-long-can-i-borrow-your-cat-dev
fetched_at: '2026-12-13T00:01:43.593271'
original_url: https://dev.to/necoz/cozy-bytes-rusthow-long-can-i-borrow-your-cat-405i
author: nyaomaru
date: '2026-12-09'
description: Hoi hoi! 😸 Let's learn another tiny bit of Rust! 🍻 Last time, we learned who owns the cat and how... Tagged with rust, learning, beginners, programming.
tags: '#rust, #learning, #beginners, #programming'
---

Cat metaphors make Rust lifetimes actually fun

Hoi hoi! 😸

Let's learn another tiny bit of Rust! 🍻

Last time, we learnedwho owns the cat and how to borrow itover atBrain Buffering! 🧠💚

Explains memory rules using friendly felines

 nyaomaru
 

 nyaomaru
 
 
 

nyaomaru

 Follow
 

 for 
Brain Buffering

Nov 20

## Cozy Bytes 🍺 | Rust::Who Owns the Cat? 🐈🦀

#
rust

#
learning

#
beginners

#
programming

111
 reactions

Picked as gem

Picked as gem by you

Comments

 38
 comments

 2 min read
 

Big thanks to the Brain Buffering crew and everyone who made our little Rust adventure so much fun!

Today, we're back with another Cozy Bytes, this time here at Necoz! 🐈✨

But wait...

How long can we borrow someone's cat? 🤔Forever?!

The crab has something to say about that. 🦀

And if lifetimes get confusing... its soul may briefly leave its body. 👻

Even on a Wednesday, grab a beer! 🍺

## 🏠 Scope::The Cat Has Left the House!

Let's start with a little house.

{

 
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

 
println!
(
"{cat}"
)
;
 
// ✅

}

println!
(
"{cat}"
)
;
 
// ❌ Compile error!

Enter fullscreen mode

Exit fullscreen mode

WHERE IS MY CAT?! 🙀

The curly braces{}define a scope here.

When we leave this scope,catis no longer accessible, and the ownedStringis dropped.

The cat has left the house. 🐈💨

## ⏳ Lifetime::Can I Still Pet the Cat?

What happens if we borrow a cat that leaves its house?

let
 
borrowed_cat
;

{

 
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

 
borrowed_cat
 
=
 
&
cat
;

}

println!
(
"{borrowed_cat}"
)
;
 
// ❌ Compile error!

Enter fullscreen mode

Exit fullscreen mode

Oh no!

We're trying to pet a cat that is no longer there! 🙀

The crab's soul just left its body. 🦀👻

A reference must not outlive the data it refers to.

Rust useslifetimesto make sure references remain valid whenever we use them.

No dangling references.

No imaginary cats.

Someone please bring the crab's soul back. 😹

## 🧶 NLL::Are You Done Petting the Cat?

Remember the borrowing rules from last time?

* Multiple shared references (&) are allowed.
* A mutable reference (&mut) requires exclusive access.

Now, let's try something interesting.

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
cat
;

println!
(
"{a}"
)
;

let
 
b
 
=
 
&
mut
 
cat
;

b
.
push_str
(
" is fluffy"
)
;

println!
(
"{b}"
)
;

Enter fullscreen mode

Exit fullscreen mode

Does this compile?

YES! 😸🎉

Output 👇

cat
cat is fluffy

Enter fullscreen mode

Exit fullscreen mode

But wait!

aandbare declared in the same scope!

Why isn't the crab angry? 🦀

MeetNon-Lexical Lifetimes (NLL).

Rust doesn't simply look at the curly braces to determine how long a borrow needs to remain active. It also analyzes how references are actually used.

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
cat
;

println!
(
"{a}"
)
;
 
// 👈 Last use of a

// The shared borrow can end here!

let
 
b
 
=
 
&
mut
 
cat
;

b
.
push_str
(
" is fluffy"
)
;

Enter fullscreen mode

Exit fullscreen mode

Human A has finished petting the cat.Human B can now brush the cat.

No need to leave the room first! 😸

## 🚨 NLL::Wait, I'm Not Done Yet!

Let's add just one more line.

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
cat
;

println!
(
"{a}"
)
;

let
 
b
 
=
 
&
mut
 
cat
;
 
// ❌ Compile error!

b
.
push_str
(
" is fluffy"
)
;

println!
(
"{a}"
)
;
 
// 👈 Now this is the last use of a

Enter fullscreen mode

Exit fullscreen mode

HEY! I'M STILL PETTING THE CAT! 😾

The shared borrow must remain valid until the final use ofa.

That's why Rust rejects the mutable borrow.

Compare the two situations:

✅ Valid

Shared borrow: |------|
Mutable borrow: |------|

❌ Invalid

Shared borrow: |---------------|
Mutable borrow: |------|

Enter fullscreen mode

Exit fullscreen mode

It's not about whether two reference variables exist in the same scope.

It's about whether their borrows conflict while they are active.

The crab is cleverer than we thought. 🦀✨

Small note: NLL is based on control-flow analysis. In these simple examples, thinking about the last use of a reference is enough. 😸

## 🏷️ LifetimeAnnotation::Whose Cat Is This?

Let's write a function that chooses between two cats.

fn
 
choose_cat
(
a
:
 
&
str
,
 
b
:
 
&
str
)
 
->
 
&
str
 
{

 
if
 
a
.
len
(
)
 
>=
 
b
.
len
(
)
 
{

 
a

 
}
 
else
 
{

 
b

 
}

}

Enter fullscreen mode

Exit fullscreen mode

OH NO. COMPILE ERROR AGAIN. 🙀

There goes the crab's soul again. 🦀👻

The crab has a question.

Does the returned reference borrow the first cat or the second cat?

It could be either!

But the function signature doesn't describe the lifetime relationship between the input references and the returned reference.

Let's help the crab!

fn
 
choose_cat
<
'a
>
(
a
:
 
&
'a
 
str
,
 
b
:
 
&
'a
 
str
)
 
->
 
&
'a
 
str
 
{

 
if
 
a
.
len
(
)
 
>=
 
b
.
len
(
)
 
{

 
a

 
}
 
else
 
{

 
b

 
}

}

Enter fullscreen mode

Exit fullscreen mode

What is this mysterious'a?! 😹

It's ageneric lifetime parameter.

* <'a>: Introduce a lifetime parameter.
* &'a str: A reference associated with that lifetime.
* -> &'a str: Return a reference associated with the same lifetime.

We're telling Rust that the returned reference can be used only within a lifetime for which both input references are valid.

The crab's soul is back in its body. 🦀✨

let
 
cat1
 
=
 
String
::
from
(
"Mimi"
)
;

let
 
cat2
 
=
 
String
::
from
(
"Winston"
)
;

let
 
chosen_cat
 
=
 
choose_cat
(
&
cat1
,
 
&
cat2
)
;

println!
(
"{chosen_cat}"
)
;

Enter fullscreen mode

Exit fullscreen mode

Output 👇

Winston

Enter fullscreen mode

Exit fullscreen mode

Congratulations, Winston! 🐈🎉

You have the longer name!

## 🪄 LifetimeAnnotation::Can We Make Cats Live Forever?

Unfortunately, lifetime annotations aren't magic.

let
 
cat1
 
=
 
String
::
from
(
"Mimi"
)
;

let
 
chosen_cat
;

{

 
let
 
cat2
 
=
 
String
::
from
(
"Winston"
)
;

 
chosen_cat
 
=
 
choose_cat
(
&
cat1
,
 
&
cat2
)
;

}

println!
(
"{chosen_cat}"
)
;
 
// ❌ Compile error!

Enter fullscreen mode

Exit fullscreen mode

Even thoughcat1is still around,cat2is gone.

The returned reference could refer to either cat, so we can't use it beyond the lifetime allowed by both inputs.

Lifetime annotations:

* Don't extend the lifetime of a value.
* Don't keep values alive.
* Describe relationships between references.

Sorry.

No immortal cats today. 😿

## 💤 LifetimeElision::The Crab Already Knows!

Do we always need to write lifetime annotations?

Nope!

Consider this function

fn
 
pet_cat
(
cat
:
 
&
str
)
 
->
 
&
str
 
{

 
cat

}

Enter fullscreen mode

Exit fullscreen mode

This works perfectly!

Rust can apply itslifetime elision rulesto infer the missing lifetime relationship.

In this case, it's equivalent to

fn
 
pet_cat
<
'a
>
(
cat
:
 
&
'a
 
str
)
 
->
 
&
'a
 
str
 
{

 
cat

}

Enter fullscreen mode

Exit fullscreen mode

There is only one input lifetime, so Rust can associate the returned reference with that lifetime.

No extra paperwork for petting a single cat. 😸

The crab deserves a little nap after losing its soul so many times. 🦀💤

## 🍪 Summary::One Little Byte at a Time

* Scope== Where the cat is accessible.
* Lifetime== How long a reference to the cat remains valid.
* NLL== You don't have to leave the room to finish borrowing the cat.
* LifetimeAnnotation== Tell Rust how the lifetimes of borrowed cats are related.
* LifetimeElision== The crab can figure out some lifetime relationships by itself.

Ownership tells uswho owns the cat.Borrowing tells uswho can access the cat.Lifetimes tell ushow long that access remains valid.

Rust looks scary sometimes, especially when mysterious little'as start appearing everywhere.

Even our little crab occasionally loses its soul. 🦀👻

But don't worry. We'll put it back!

Small steps. Simple explanations. Happy cats.

One little byte at a time. 😸💚

That's it for today's Cozy Bytes!

Happy Wednesday from the Necoz cats! 🍻🐈

### 📚 More Little Bytes

* Previous Cozy Bytes — Rust::Who Owns the Cat? 🐈🦀
* The Rust Book — Validating References with Lifetimes
* The Rust Blog — Non-lexical lifetimes (NLL) fully stable

Submit

Preview

Dismiss

 View full discussion (44 comments)