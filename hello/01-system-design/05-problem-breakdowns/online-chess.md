---
title: "Design an Online Chess Platform"
source: https://www.hellointerview.com/learn/system-design/problem-breakdowns/online-chess
course: system-design
scraped: 2026-09-12
---

# Design an Online Chess Platform

### Understanding the Problem

**♟️ What is [Chess.com](https://www.chess.com/) / [Lichess](https://lichess.org/)?**
Online chess platforms let players find an opponent of similar skill, play a real-time game with a shared clock, and climb a global rating leaderboard. The server validates every move and owns both clocks, so neither player can cheat the rules or the time.

A quick primer if you don't play much. Two players alternate moves on a shared board, and each side has its own countdown clock set by the time control. Games run anywhere from classical at hours a side down to a minute a side in blitz and bullet, where players have only seconds per move and every bit of delay eats into their clock.

Players also carry a skill rating that drives who they get matched against and where they land on the leaderboard. We'll build a single game first, then use the deep dives for the parts that get hard at scale. That means matchmaking, running a large fleet of game servers, and keeping the clock fair across players with different network latency.

#### Functional Requirements

Start by nailing down the top few functional requirements. Everything else is below the line. Calling those out shows product sense, but you won't design them, so keep the core list tight and check with your interviewer before moving on.

**Core Requirements**

1. Players should be able to find an opponent through skill-based matchmaking and start a game.
2. Players should be able to play a game in real time.
3. Players should be able to view a global leaderboard and see their own rank, both updating shortly after games finish.

**Below the line (out of scope)**

1. Spectating live games and broadcasting popular boards.
2. In-game chat, friends, and social features.
3. Puzzles, training, and post-game analysis or replay.
4. Tournaments and arena play.
5. Anti-cheat and engine-detection (fair play), plus tournament integrity. We'll come back to why this one is interesting but out of scope at the end.

What are the non-functional requirements for this system?

Try it yourself first

We recommend you to practice the question yourself first to get instant personalized feedback as you go.

#### Non-Functional Requirements

Before the requirements, let's pin down the scale, since it drives most of the design. We'll design for 500K concurrent games at peak. Each game has two players on their own connections, so that's 500K games * 2 = 1M concurrent connections, plus the compute to validate every move and run two clocks per game. These numbers carry through the deep dives.

With that in mind, here are the non-functional requirements:
