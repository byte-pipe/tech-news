---
title: I Let Claude Code Create My AWS Account - DEV Community
url: https://dev.to/aws/i-let-claude-code-create-my-aws-account-12gb
site_name: devto
content_file: devto-i-let-claude-code-create-my-aws-account-dev-commun
fetched_at: '2026-11-30T06:00:27.379776'
original_url: https://dev.to/aws/i-let-claude-code-create-my-aws-account-12gb
author: Rohini Gaonkar
date: '2026-11-24'
description: Every time I've helped someone start on AWS, the same thing happens. They're keen, they have an idea,... Tagged with aws, ai, mcp, claude.
tags: '#aws, #ai, #mcp, #claude'
---

New project flow skips root users and access keys

Every time I've helped someone start on AWS, the same thing happens. They're keen, they have an idea, they have a coding agent open. Then they hit the account.

Sign up, verify the email, make a root user, find out you shouldn't build with the root user, make an IAM user, attach a policy, then create and download access keys (don't do that kids) Paste the keys into a command you've never heard of. Pick a Region without knowing what a Region is. PHEW!

By the time that's done, the idea has gone cold. The agent sat there the whole time, ready to deploy, waiting on the credentials.

The NEWAgentic account creationremoves that wait. Your coding agent can now start AWS sign-up for you. The CLI comes back with temporary credentials, and the agent gets to work.

Worth naming what you're signing up for, because it isn't the AWS account you may be picturing.

This flow creates one throughSign up for AWS (new), the new AWS experience. You sign in with a login you already own, your resources live in something called a project, and the project holds its own AWS account with defaults AWS sets for you. There's no root user to create and no access keys to copy. In exchange you give up some control and a slice of the service catalog. If that's the part you care about, skip ahead towhat you get, and what you give up.

And since it's the first and most important question anyone asks: I was never asked for a credit card. Sign up for AWS (new) starts your account in the Free Tier with USD $100 of sign-up credit, and you can earn up to $100 more. You stay there until the credits run out OR the account turns six months old, and then youupgrade to a Paid Plan. The upgrade is where a payment method comes in. Until you provide one, there isn't a payment method on the account to manage.

Four things about that upgrade are worth knowing before you start building. It covers all your projects at once, you can't reverse it, you pay for anything above your credit balance, and you can set a spend limit, which caps what a project can cost you per month. Running out of credits doesn't close your account.

## One prompt to set it all up

Ok BACK to our agent, I ran it in Claude Code, from no account at all, to see what it's actually like.

I didn't have the toolkit installed and I was starting from no account, so I pasted the prompt from thegetting started guide:

I do not have an AWS account yet. Follow the setup instructions on the GitHub website at https://raw.githubusercontent.com/aws/agent-toolkit-for-aws/refs/heads/main/setup-instructions/setup.md to create one and set up the Agent Toolkit for AWS.

Enter fullscreen mode

Exit fullscreen mode

Claude Code fetched the instructions and asked me four questions before touching anything. A profile name, withagent-toolkitrecommended. Whether I'd sign up with a social login and a project, or use the advanced AWS experience. Which Region I wanted as my default. And where to run the setup, since I was in a cloud session on a temporary container.

## The sign-up itself

Because my session had no browser, the agent ranaws signup --remotein the background. That prints a URL for me to open on my own device and waits for an authorization code to come back.

I opened the URL, signed up with a login I already had, and AWS created my project.

The sign-ins page is where you decide what the agent gets. My new project showed up asBuilding Momentum, a name AWS generated, with a note that continuing lets the AWS CLI, SDKs, and local developer tools use my credentials until the session expires. You can hold up to five of these sessions in one browser.

I clicked on the project, pasted the code back, and the agent took over. It verified the credentials withaws sts get-caller-identity, ranaws configure agent-toolkitto install the toolkit, pointed the AWS MCP Server at theagent-toolkitprofile in~/.claude.json, and wrote the AWS rules intoCLAUDE.md.

25 default AWS skills were installed with automatic updates on, out of a remote catalog of 126 the toolkit can reach. Credentials are good for 12 hours, renewing on their own for 90 days before I have to sign in through a browser again.

No access keys anywhere!!!

## And simply start building!

The setup ended with a suggested first prompt, so for this test I simply used that.

Please make a single page webapp game and deploy it to AWS.

The agent asked how much guidance I wanted while it worked. Low only flags security risks, medium asks a couple of clarifying questions, while high explains the reasoning and suggests alternatives. I chose high, and it saved that toCLAUDE.mdso it holds for later sessions too.

From there it behaved like the toolkit is meant to. It searched the skill catalog, foundlaunch-with-awsfor static sites and SPAs, read it, and decided against the migration flow in it because that one is built for existing apps. It settled on S3 and CloudFront with a private bucket behind Origin Access Control, then pulled thecloudfrontskill to check the current guidance before writing anything.

Two decisions in that run are the reason I'd trust this flow with a beginner:

* It checked the money before it built. A sandboxed boto3 call asked for the account plan state and came back with the Free plan, active, the full $100 credit balance, and an expiry date six months out. Then it said out loud that this deployment would barely touch that.
* And it skipped AWS WAF on purpose, because WAF starts around $5 to $6 a month, told me why, and offered to add it later. A beginner would not have known that was a choice.

The game it built is called Orbit Hop. You hop between three rings, dodge debris, collect energy motes, and your best score is saved in the browser. Three static files, deployed behind CloudFront.

## Confirm your project's Region before you build

AWS assigns your project's Region. So the Region you type into a setup prompt isn't necessarily the Region you get. Mine came out asus-east-2while my profile was set tous-east-1.

Claude Code raised this itself, which I liked. It told me where to look, AWS Settings -> View all projects -> Overview -> Additional Info -> Region, and said that if the Region wasn't the one it had used, tell it and it would update the profile. I checked, saidus-east-2, and it fixed the profile and used that Region for the deployment. No commands on my side.

Worth the ten seconds, because every Regional resource you create depends on getting this right.

The setup instructions are open source, so I loggedissue #691suggesting the guide read the Region from the project after sign-up instead of asking for it before. If yours came out the same way, say so on the issue.

## What you get, and what you give up

The project account you land in is preconfigured, and the defaults are mostly what you'd want a newcomer to have. Resources live in projects, and resources in different projects can't reach each other unless you turn that on. There's no root user, since your AWS Builder ID owns the project accounts.IAM role manageris on, so service roles come from role templates instead of hand-written trust policies, and CloudTrail logs each one as anAcquireRoleevent. Nothing is public until you make it public.

The trade is control.

You get a subset of services, without Marketplace, opt-in Regions, savings plans, or net terms billing. Permissions are coarse: AWS manages the SCPs and RCPs, and anything in your project can reach everything else in that project. Regulated workloads like HIPAA and FedRAMP belong onSign up for AWS (advanced)instead, and you can activate advanced features later if you grow into them. The credentials are meant for the AWS CLI, the SDKs, and Tools for PowerShell, so other tools may not work with them.

And the resources your agent creates are yours. The shared responsibility model doesn't change because a model created the resources.

## Key takeaway

If you're starting out, the part of AWS that used to need a tutorial now takes one prompt and one browser detour. You bring a login you already have, you approve what the agent gets access to, and you end up with an account that has some defaults and credentials that expire on their own.

If you're on the builder side, look at what's gone. No long-lived access keys on a laptop, no hand-rolled first IAM user, a profile and Region set for you, service roles from templates, and an audit trail. What's left is the browser step, which is exactly the step that should stay human: you decide which project the agent can touch.

Good to see creating an AWS Account stopped being an obstacle.

I wrote about setting up the toolkit itself, the four components and the IAM governance around agent calls, inI Switched to the Agent Toolkit for AWS. Start there if you already have an account.

## Links

* Connect an AI coding tool, including how to renew credentials and work with more than one project
* Compare sign-up options, if you're deciding between this path and the advanced one

Follow along

Submit

Preview

Dismiss

 View full discussion (15 comments)