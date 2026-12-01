# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

- High school students who want to learn about HSCSA and how to join, including students looking to register their school’s CS club.
- Educators who want to understand what HSCSA is, whom it serves, and what its activities involve.

## Product Purpose

The site is the public archive and information hub for the High School Computer Science Clubs Association (HSCSA). Visitors can learn about the association and its mission, find the published joining instructions, and revisit past programming contests.

## Positioning

HSCSA is a student-led association connecting high school computer science clubs across the United States, with an emphasis on competitive programming. Its published contest format has students form teams through their school clubs.

## Operating Context

- The homepage describes the mission, projects, and joining process. Its joining instructions direct visitors to Discord for communication and to an executive member or the association email for club registration.
- Members lists HSCSA alumni and their titles.
- Contest explains the team format and directs visitors to Discord for news about the next event. Archive links to past problems, solutions, and standings hosted on Codeforces.

## Capabilities and Constraints

- The site serves static HTML on GitHub Pages. The original account and problem proposal features required a server and database and are unavailable on the static site.
- Discord is monitored and is the primary channel for joining and asking about HSCSA. The current invite is https://discord.gg/r2N8utHfbt.
- HSCSA plans to run more programming contests.
- Open question: whether the published association email is still monitored.

## Brand Commitments

Use the established public name, High School Computer Science Clubs Association, and abbreviation, HSCSA. The existing wordmark and logo variants are in `assets/logos/`.

## Evidence on Hand

- `index.html` contains the association’s mission, member listings, and published contact instructions.
- `monthly/index.html` describes the contest format, including teams of up to four.
- `results/index.html` links to the first Monthly contest’s problems, solutions, and standings.

## Product Principles

- Make the association’s purpose and activities easy for students and educators to understand.
- Make the published process for joining easy to find.
- Keep past contest material easy to revisit and identify it as historical.
