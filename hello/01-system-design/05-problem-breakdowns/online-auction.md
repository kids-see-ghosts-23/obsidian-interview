---
title: "Design an Online Auction Platform Like eBay"
source: https://www.hellointerview.com/learn/system-design/problem-breakdowns/online-auction
course: system-design
scraped: 2026-09-12
---

# Design an Online Auction Platform Like eBay

Premium video

Sign in & purchase Premium to watch the full video.

### Understanding the Problem

**🛍️ What is an online auction?**
An online auction service lets users list items for sale while others compete to purchase them by
placing bids that top the current high bid until the auction ends, with the highest bidder winning the item.

As is the case with all of our common question breakdowns, we'll walk through this problem step by step, using the [Hello Interview System Design Framework](https://www.hellointerview.com/learn/system-design/in-a-hurry/delivery) as our guide. Note that I go into more detail here than would be required or possible in an interview, but I think the added detail is helpful for teaching concepts and deepening understanding.

#### Functional Requirements

**Core Requirements**

1. Users should be able to post an item for auction with a starting price and end date.
2. Users should be able to bid on an item. Where bids are accepted if they are higher than the current highest bid.
3. Users should be able to view an auction, including the current highest bid.

**Below the line (out of scope):**

- Users should be able to search for items.
- Users should be able to filter items by category.
- Users should be able to sort items by price.
- Users should be able to view the auction history of an item.

What are the non-functional requirements?

Try it yourself first

We recommend you to practice the question yourself first to get instant personalized feedback as you go.

#### Non-Functional Requirements

Before diving into the non-functional requirements, ask your interviewer about the expected scale of the system. Understanding the scale requirements early will help inform key architectural decisions throughout your design.
