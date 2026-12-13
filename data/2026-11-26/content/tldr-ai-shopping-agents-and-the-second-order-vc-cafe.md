---
title: AI Shopping Agents and the Second Order | VC Cafe
url: https://www.vccafe.com/ai-shopping-agents-and-the-second-order
site_name: tldr
content_file: tldr-ai-shopping-agents-and-the-second-order-vc-cafe
fetched_at: '2026-11-26T06:00:40.151557'
original_url: https://www.vccafe.com/ai-shopping-agents-and-the-second-order
date: '2026-11-26'
published_date: '2026-11-25T15:14:34+00:00'
description: AI agents have moved from recommending products to buying them. Using new data from a16z, Stripe, Forter and Adobe, plus Walmart's deal with Meta's Muse, I…
tags:
- tldr
---

## Key takeaways

* One added detail ("daily use") flipped an AI agent's pick from Shark to Dyson in 88% of runs.
* Agents shortlist ruthlessly: Muse visited just three product pages on average, so coming fourth means being invisible.
* Agent spending is small but compounding, and more than half of first-time agent buyers have already bought again.
* Walmart lets Meta's Muse start the shopping trip but keeps the account, payment, product matching and returns.
* For agentic commerce startups, dependence on a single retailer is a board-level risk, and repeat purchases matter more than the first checkout.
 
Views:
 
49

When researchers asked AI shopping agents to choose between a Shark FlexStyle and a Dyson Airwrap, the cheaper Shark won 91% of the time. Then they added one detail: the buyer planned to use it every day. Dyson won 88% of those runs. The products and prices stayed the same, but the winner changed. The detail that swung the sale is the kind of thing a customer might once have mentioned to a knowledgeable shop assistant.

Thatexperiment, from Andreessen Horowitz and The Prompting Company, gets at what interests me about agentic commerce. We’ve spent years helping brands rank for a search term and then persuade the person who lands on the page. An agent can ask a follow-up question, decide which features matter and come back with a single recommendation. A brand can lose the sale before the shopper ever sees its name.

The recommendations are now turning into orders. This week,Walmart started letting people do their Black Friday shopping through Meta’s Muse. You tell Muse what you want and pay inside the conversation. When Muse passes your request to Walmart, though, Walmart picks the products that match it. So the agent you talk to and the business deciding what goes in your basket can be two different companies. That raises the question I’d put to any founder in this space: when the customer comes back for a second purchase, who gets the order?

### The orders are real

It helps to separate three kinds of evidence, because they measure very different things.

Three ways to measure agentic commerce. Adobe tracks clicks from AI chats to retail sites, Stripe and Forter count purchases completed by agents, and Salesforce forecasts sales “influenced” by AI. The figures are in different units, so read each column on its own. Sources: Adobe Digital Insights, Stripe (Ernie Tedeschi), Forter, Salesforce.

1. AI referrals: large and growing.These are shoppers who click a link in a chatbot and land on a retailer’s site. Adobe saysAI traffic to US retail sites grew 71% year on year in September, and that this traffic converted 90% better than non-AI traffic, the highest gap it has recorded. Adobe’s holiday forecast expectsAI traffic to rise 159% on Thanksgiving and 95% on Black Friday. A year ago, an AI visit was worth less than half of a typical visit. Now it is worth almost twice as much.

2. Purchases completed by agents: small but growing fast.Stripe economist Ernie Tedeschi sharedan early look at spending through Link Agent Wallet, which handles payments for agents including Muse, Instinct and Grok. By mid-November, daily spend was nearly 80 times its early-September level on a seven-day rolling average. That growth starts from a very small base. The number I’d spend more time on as an investor is the smaller one: more than half of buyers who made one agentic purchase made at least a second, usually in the same spending category. People are willing to delegate again. We don’t yet know which agent, retailer or brand earned their loyalty.

Forteroffers a view from the merchant side. Its latest 90-day snapshot, ending 24 November, puts agentic orders on its network at 9.5 times the first week’s level, up from the 7.8x figure it reported earlier. The more revealing number for retailers is that Forter attributed 70% of agentic orders in the period to agents that loaded pages, filled in forms and used the existing checkout.

3. “AI-influenced” sales: big numbers, loose definition.Salesforce predicts that$75.8 billion of this year’s $357 billion in global Cyber Week online sales will be influenced by AI and agents. “Influenced” covers a lot of ground, and this is a vendor forecast, so I treat it as direction rather than measurement.

None of these figures tells us agents’ share of ecommerce overall. Stripe measures wallet spend, Forter counts orders across its merchant network, and Adobe measures clicks. Taken together, though, they point the same way. Discovery has already moved into AI, and checkout is starting to follow.

Galit Shani-Michel at Forter compares this with the early days of mobile commerce. Shoppers didn’t wait for retailers to launch a mobile site. They pinched and zoomed their way through the desktop version until they bought something or gave up. Merchants face a similar choice now. Even if agent integrations are on next year’s roadmap, an agent may already be trying to pick a size or enter a delivery address on the site the merchant has today.

### What gets a product onto the shortlist?

Olivia Moore and Justine Moore at a16z worked with The Prompting Company totest four personal agents across 1,270 prompts and 11,307 completed runs. One finding surprised me more than the differences between the agents. When Muse used a browser to add to its catalogue search, it visited just three product pages on average. Think about what that means for a brand that comes fourth.

The four agents also shopped differently. Grok Bot did well at getting items into carts at big retailers. Muse often made the case on price. Instinct was more inclined to send shoppers straight to the brand and talk about stock or returns. Dots leaned on reviews but sometimes struggled to get through checkout. These are observations from tests run between 22 October and 8 November. A merchant who runs the same exercise after an agent update may get a different result.

[IMAGE: a16z four agents graphic]Four agents, four shopping habits. Graphic by a16z, based on The Prompting Company’s Agent Shopping Study, 22 October to 8 November 2026.

If I ran ecommerce for a haircare brand, I’d start with the questions customers already ask before spending £400. Is it light enough to hold for 20 minutes? What’s the lowest heat setting? Can I return it after trying it? Then I’d put those questions to the agents and see what they can work out about my product and my closest competitor. If “daily use” changes the winner, the person answering customer-support emails may know more about winning an AI recommendation than the person buying the keyword.

### What Walmart kept

Walmart’s deal with Meta is worth studying because it shows how a retailer can welcome this demand on its own terms. It is also the opposite of Amazon’s approach:Amazon blocks outside shopping agents while Walmart has rolled out the welcome mat.

Muse takes the shopping list, and Walmart finds the matching items. The customer signs into Walmart, sets a spending limit in a Walmart Agent Profile and pays with a card already saved to the account. Walmart’s return policy applies, and the company says the outside agent does not get the customer’s broader purchase history.

Meta gets to be the place where the shopping trip begins. Walmart keeps the account, the card on file, the product matching and the job of taking back the unwanted Christmas present. Both have a credible claim to a customer relationship. A startup pitching itself as the company that will “own the shopper” should be able to say which of those jobs it expects to keep.

There’s a line on Walmart’s AgentGatewaypage I’d put in front of any founder building a cross-retailer shopping agent. TheGatewayis an invitation-onlybeta, and access “may be suspended at any time”. If one retailer accounts for 40% of a startup’s orders, I’d put that number in the board pack next to customer concentration. A change in access could take away two-fifths of the business even if every shopper still loves the product.

### Where Israeli startups are placing their bets

Alan Lin’s market map puts 85 startups across discovery, purchasing, checkout, payments and trust. One detail is easy to miss in a week of Black Friday headlines. Of the $567 million in 2026 funding he tracked through 20 November, $281 million went to agents that buy for businesses. A procurement team that orders the same components every month has a different reason to delegate than someone shopping for a holiday gift.

Where the funding went. Agents that buy for companies attracted almost half the capital in this sample. Graphic by Alan Lin, based on company sites, Dealroom and funding announcements through 20 November 2026.

Among Israeli founders, I see several distinct bets on what a merchant will pay for.

Start with the recommendation.Brandlighthelps marketing teams understand how their brands appear across AI answers, andraised a $30M Series A led by Pelionearlier this year.Limy, backed by Flybridge and a16z speedrun, also tracks recommendations, then tries to connect them to what agents encounter on the merchant’s site and the revenue that follows. For a marketing director, the difference becomes concrete at budget time. If you persuade an agent to recommend your premium hairdryer for daily use, can you tell whether you sold another one?

Start where the referral lands.Aigency, a Remagine Venturesportfoliocompany where I sit on the board, builds a conversational version of a retailer’s store on the retailer’s own domain. A shopper arriving from an AI assistant can keep asking about price, fit or availability and then check out with the merchant. What I like about this bet is how easily a retailer can test it: take shoppers who arrive with a specific question, give them a useful answer and measure how many buy something they keep. More on this in Where is ChatGPT sending your traffic?

Start with what the visiting agent can actually do.Nekudahelps websites expose actions through WebMCP, a proposed browser standard. An agent can call afunctionthe merchant provides instead of guessing which button to press. This solves a different problem fromOpenAI’s commerce feeds, which let merchants supply catalogue information for product discovery in ChatGPT. A feed can help an agent find a blue jacket in medium. A working site action can help it select that variant and put the right one in the cart.

### The next demo I would ask to see

Take a customer whose agent picked their coffee machine. A month later, they need filters. Show me where they start the second time, and what the agent remembered with their permission. Then show me what happens when the preferred retailer is unavailable, the customer changes a spending limit, or the usual filters are out of stock. Who gets the question, and how much work have they been given?

That connects to theattention taxwe discussed recently. A transaction that works only after someone checks every step may still have a place, but the human effort belongs in the economics.

Cyber Monday will produce plenty of headlines about AI-driven sales. The number I’ll be watching won’t show up until January: how many of those shoppers come back, and where they start when they do. Every agentic commerce demo has a beautiful first checkout. Don’t show me the coffee machine. Show me the filters.

 

Total

0

Shares

Share

0

Tweet

0

Pin it

0

Share

0

* Author
* Recent Posts
 
 
 
Follow me
Eze Vidra
Co Founder and Managing Partner
 at 
Remagine Ventures
Eze Vidra is the founder of VC Cafe and the co-founder and managing partner of Remagine Ventures, a pre-seed fund investing in ambitious founders at the intersection of AI, technology, entertainment, gaming, and commerce with a spotlight on Israel.
He is a former General Partner at Google Ventures (GV) in Europe, former head of Google for Entrepreneurs in Europe, and founding head of Campus London, Google's first startup hub. Eze writes on Israeli tech, venture capital, artificial intelligence, and founder strategy.
He is also the founder of Techbikers, a nonprofit that brings together the startup ecosystem on cycling challenges in support of Room to Read.
 
 
Follow me
Latest posts by Eze Vidra 
(
see all
)
* AI Shopping Agents and the Second Order- November 25, 2026
* Israel’s $92 Billion Tech M&A Year- November 24, 2026
* The Israeli AI Agents Landscape- November 23, 2026
 
 

## Sources

* a16z x The Prompting Company: Agent Shopping Study
* Early look at Link Agent Wallet spending
* Forter AI Commerce live dashboard
* AI traffic generates higher revenue per visit for US retailers
* US Holiday Shopping Season to Hit Record $275.1 Billion Online
* While Amazon blocks AI agents, Walmart rolls out the welcome mat

About the Author

## Eze Vidra

Eze Vidra is the founder of VC Cafe and Managing Partner at Remagine Ventures. He has written about Israeli tech, venture capital, AI, and startup building since 2005.

* Founder of VC Cafe
* Managing Partner at Remagine Ventures
* Two decades covering Israeli tech and global venture trends

LinkedIn·X·Remagine Ventures

 
Continue Reading

## Continue reading in Israeli Tech

Ecosystem analysis, startup momentum, and the founders shaping Israeli innovation.

AI Agents

### The Israeli AI Agents Landscape

I mapped 96 venture-backed Israeli startups building AI agents and the technology they run on. Nearly a third are in cybersecurity, where founders are…

Read article 
→
AI

### Who Else Sees Your AI Prompts?

A founder uploads a board pack to an AI assistant and gets one answer. How many companies received the financials? A study of nearly…

Read article 
→
AI

### The Attention Tax: What AI Agents Really Cost

If an AI agent saves you an hour but interrupts you twenty times, how much work have you actually delegated? The attention tax shows…

Read article 
→
Hub

### Israeli Tech

Ecosystem analysis, startup momentum, and the founders shaping Israeli innovation.

Explore the hub 
→