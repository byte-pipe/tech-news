---
title: Bank Forms Sent Hashed Email Addresses, SSNs We Never Submitted
url: https://www.melurna.com/research/psa-online-forms-can-collect-your-data-even-if-you-never-hit-submit/
site_name: hackernews_api
content_file: hackernews_api-bank-forms-sent-hashed-email-addresses-ssns-we-nev
fetched_at: '2026-12-06T00:08:03.224819'
original_url: https://www.melurna.com/research/psa-online-forms-can-collect-your-data-even-if-you-never-hit-submit/
author: DeepLogin
date: '2026-12-04'
published_date: '2026-12-03T13:17:52-08:00'
description: MELURNA found forms at U.S. banks and credit unions sending hashed data, including Social Security numbers, to X or Reddit before submission.
tags:
- hackernews
- trending
---

The forms we frequently fill out in our day-to-day lives, across nearly every industry, arecollecting our dataas we fill out the form. Sometimes, it can even be our most sensitive data, like our Social Security number. Over the past two months, we discovered 8 U.S. banks or credit unions capturing and sharing this data with platforms like X/Twitter or Reddit before submission of a bank account application.

Key FINDINGS

* On a known bank’s online application, our browser sentX (analytics.twitter.com)hashes of first name, last name, email address and Social Security number that we typed in. We never submitted the application.
* At seven other U.S. banks and credit unions, the recipient was aReddit hostname (alb.reddit.com). Across those applications, the hashed data included email addresses, phone numbers, Social Security numbers, driver’s license numbers, passport numbers and/or military ID numbers. In one instance, even more sensitive data was collected (read further down).
* A hash does not hide who you are from a platform that already has your email address. The same input always produces the same hash, so the platform can match it.

## Can a hashed email address still identify you?

In short, yes. Say you use[email protected]for your Reddit or X/Twitter account. One afternoon, you sit down to open a bank account and enter in that same email address. The bank’s website sends a string of 64 letters and numbers to X. Looking at it, you’d never know it was an email address. Could X figure out that the person filling out the application was you?

Yes.X already has[email protected]from your account. If it runs that address through the same hashing process, it gets the same string. It can compare the two and connect the visit to your account without having to turn the hash back into an email address.

Imagine you are X and have a phonebook of email addresses. All you have to do is hash them. Once you hash the database of email addresses, compare and match it with the hash you received from an unsubmitted bank account application. You now know exactly who the applicant is.

Try the following: use any online SHA-256 hash generation tool and generate the SHA-256 hash of[email protected]. You will get this value:

6db61e6dcbcf2390e4a46af426f26a133a3bee45021422fc7ae86e9136f14110

It will be that same value, every time. Now, if you’re any of these platforms and you receive the above value, you’ll know that hash is[email protected].

That ability to compare is one reason advertising platforms use hashes. X tells advertisers they canupload customer listswith email addresses already hashed. X then compares the identifiers on those lists with accounts on its platform. It also says hashed email addresses shared by advertising partners can help itpersonalize ads.

X’s conversion tracking documentation describes theX Pixelas code an advertiser places on its website to send conversion data to X. X says it matches that data to an X user with identifiers such as cookie IDs, click IDs or email.

Staff in the Federal Trade Commission’s Office of Technology have made a similar point. In a July 2024posttitled “No, hashing still doesn’t make your data anonymous,” they wrote:

… hashes aren’t “anonymous” and can still be used to identify users …

Staff in the FTC Office of Technology, July 2024

## What left the browser before we clicked Submit

When we tested an online bank application of a known bank, we entered a first name, last name, email address, and Social Security number.We never submitted the application.This was true for all 8 banks or credit unions

When we reviewed the traffic from our unsubmitted application, we found a request our browser had sent to analytics.twitter.com. See Figure 1 below.

Figure 1. Hashed values of First Name, Last Name, Email Address, and SSN were observed being transmitted toanalytics.twitter.comduring the process of filling bank application of a bank. The bank application was not submitted.

We found a similar pattern atseven other U.S. banks and credit unions, where the recipient was a Reddit hostname (alb.reddit.com). Across those applications, we discovered hashes of email addresses, phone numbers, Social Security numbers, driver’s license numbers, passport numbers, and military ID numbers.

In some bank account applications, the bank asked for the account number and routing number of the existing account we planned to use for our opening deposit. Our browser sent hashes of both numbers to an advertiser before we submitted the application.

We could verify what left our browser because we knew what we had typed into those fields. Whether X or Reddit linked those particular visits to an account is unknown. But the next time you start to fill out a form, remember they may be collecting your data before you even submit the application.

Run a website? Find out what your forms send to third parties before visitors hit submit.Request more information.

## FAQs

### Can a website collect what I type before I click Submit?

Yes. In our tests, hashes of what we typed left the browser while the applications were still unfinished.

### What is a hashed email address?

A hashed email address is an email address that has been run through a hash function such as SHA-256. With SHA-256, the result is a string of 64 letters and numbers. The same email address always produces the same string.

### Can a hashed Social Security number be reversed?

FTC staff say it can. TheirJuly 2024 postnotes that hashes of common identifiers, including Social Security numbers, can be reversed. A2012 FTC postexplains why: there are only about one billion possible Social Security numbers, so a computer can hash every one and look for a match.

Related MELURNA research:Broadcast, Not Stolen: How Passwords and Customer Records Reach Third Parties by Default

Reference

## Cite this page

Sam Jadali, Subham Chatterjee. “PSA: Online Forms Can Collect Your Data Even If You Never Hit Submit.” Melurna, December 3, 2026. https://www.melurna.com/research/psa-online-forms-can-collect-your-data-even-if-you-never-hit-submit/

Copy citation

Copy permalink

Research Article

Published 
August 10, 2026

25 min read

## Broadcast, Not Stolen: How Passwords and Customer Records Reach Third Parties by Default

Passwords and personal data don’t have to be stolen to end up somewhere they shouldn’t. When an application writes them into a URL or a page title, ordinary analytics, monitoring, and fraud tools collect them by default. A Klaviyo sign-up form with no method attribute sent our test password to 31 third-party hostnames – the same omission we measured on 7,874 websites with credential- or PII-bearing forms across the top 100,000 websites

Credential Exposure

Data Privacy

Pixel Tracking

Third-Party Risk

Wrongful Collection

Read the research 
→