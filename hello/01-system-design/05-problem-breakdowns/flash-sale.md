---
title: "Design a Flash Sale System"
source: https://www.hellointerview.com/learn/system-design/problem-breakdowns/flash-sale
course: system-design
scraped: 2026-09-12
---

# Design a Flash Sale System

### Understanding the Problem

**👟 What is a flash sale system?**
Unlike many system design interviews, where we design an entire product, this problem zooms in on one particularly challenging part of an e-commerce system: selling a very limited amount of inventory under extreme demand.

To make the problem concrete, imagine Nike is releasing 10,000 pairs of a limited-edition shoe at noon. Tens of millions of users may attempt to purchase them within seconds.

Our job is to design the system that allows those users to fairly compete for the available inventory and complete their purchases without ever overselling.

#### Functional Requirements

**Core Requirements**

1. Users can view the flash sale item.
2. Users can secure/reserve an available unit for a limited time while the sale is active.
3. Users who secure a unit can complete payment to purchase it.

The second requirement is the one candidates most often miss. It's tempting to go straight from viewing the product to buying it, but payment runs through a third party and takes seconds, and you can't hold inventory in an open database transaction that whole time. The reservation is what lets you take a unit off the table immediately and settle the money afterward. If you skip it, most interviewers will point you back toward it, though arriving there yourself is better than being led.

**Below the line (out of scope):**

1. Users can browse or search a broader product catalog.
2. Users can manage shipping, returns, refunds, or order history.
3. Administrators can create, configure, or manage flash sales.

What are the non-functional requirements for this system?

Try it yourself first

We recommend you to practice the question yourself first to get instant personalized feedback as you go.

#### Non-Functional Requirements

Unlike functional requirements, non-functional requirements describe the system qualities that matter to users. These are usually phrased as "the system should be able to..." statements.
