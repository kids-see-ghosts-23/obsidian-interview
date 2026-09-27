---
title: "Design a Local Business Review Site Like Yelp"
source: https://www.hellointerview.com/learn/system-design/problem-breakdowns/yelp
course: system-design
scraped: 2026-09-12
---

# Design a Local Business Review Site Like Yelp

Premium video

Sign in & purchase Premium to watch the full video.

### Understanding the Problem

**🍽️ What is [Yelp](https://www.yelp.com/)?**
Yelp is an online platform that allows users to search for and review local businesses, restaurants, and services.

#### Functional Requirements

Some interviewers will start the interview by outlining the core functional requirements for you. Other times, you'll be tasked with coming up with them yourself. If you've used the product before, this should be relatively straight forward. However, if you haven't, it's a good idea to ask some questions of your interviewer to better understand the system.

Here is the set of functional requirements we'll focus on in this breakdown (this is also the set of requirements I lead candidates to when asking this question in an interview)

**Core Requirements**

1. Users should be able to search for businesses by name, location (lat/long), and category
2. Users should be able to view businesses (and their reviews)
3. Users should be able to leave reviews on businesses (mandatory 1-5 star rating and optional text)

**Below the line (out of scope):**

- Admins should be able to add, update, and remove businesses (we will focus just on the user)
- Users should be able to view businesses on a map
- Users should be recommended businesses relevant to them

What are the non-functional requirements?

Try it yourself first

We recommend you to practice the question yourself first to get instant personalized feedback as you go.

#### Non-Functional Requirements

**Core Requirements**

1. The system should have low latency for search operations (< 500ms)
2. The system should be highly available, eventual consistency is fine
3. The system should be scalable to handle 100M daily users and 10M businesses

**Below the line (out of scope):**

- The system should protect user data and adhere to GDPR
- The system should be fault tolerant
- The system should protect against spam and abuse

If you're someone who often struggles to come up with your non-functional requirements, take a look at this list of [common non-functional requirements](https://www.hellointerview.com/learn/system-design/in-a-hurry/delivery#2-non-functional-requirements) that should be considered. Just remember, most systems are all these things (fault tolerant, scalable, etc) but your goal is to identify the unique characteristics that make this system challenging or unique.

Here is what you might write on the whiteboard:
