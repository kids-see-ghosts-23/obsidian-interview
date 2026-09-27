---
title: "Design a Fitness Tracking App Like Strava"
source: https://www.hellointerview.com/learn/system-design/problem-breakdowns/strava
course: system-design
scraped: 2026-09-12
---

# Design a Fitness Tracking App Like Strava

### Understanding the Problem

**🏃‍♂️🚴‍♀️ What is [Strava](https://www.strava.com/)?**
Strava is a fitness tracking application that allows users to record and share their physical activities, primarily focusing on running and cycling, with their network. It provides detailed analytics on performance, routes, and allows social interactions among users.

While Strava supports a wide variety of activities, we'll focus on running and cycling for this question.

#### Functional Requirements

**Core Requirements**

1. Users should be able to start, pause, stop, and save their runs and rides.
2. While running or cycling, users should be able to view activity data, including route, distance, and time.
3. Users should be able to view details about their own completed activities as well as the activities of their friends.

**Below the Line (Out of Scope)**

- Adding or deleting friends (friend management).
- Authentication and authorization.
- Commenting or liking runs.

What are the non-functional requirements?

Try it yourself first

We recommend you to practice the question yourself first to get instant personalized feedback as you go.

#### Non-Functional Requirements

**Core Requirements**

1. The system should be highly available (availability >> consistency).
2. The app should function in remote areas without network connectivity.
3. The app should provide the athlete with accurate and up-to-date local statistics during the run/ride.
4. The system should scale to support 10 million concurrent activities.
