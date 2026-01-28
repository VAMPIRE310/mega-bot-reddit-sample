 # MEGA BOT - Reddit Sentiment Analysis Sample

  This repository contains sample code demonstrating Reddit API integration for cryptocurrency sentiment analysis.

  ## Purpose
  This code is provided as part of a Reddit API access request for a personal trading analysis tool.

  ## What it does
  - Reads public posts from cryptocurrency subreddits
  - Analyzes sentiment of posts mentioning specific cryptocurrencies
  - Calculates bullish/bearish scores
  - Stores data locally for personal analysis

  ## Limitations
  - READ-ONLY access (no posting, commenting, or voting)
  - Only accesses publicly visible content
  - Runs locally on user's machine
  - Respects Reddit API rate limits

  ## Technical Stack
  - Python 3
  - PRAW (Python Reddit API Wrapper)
  - VADER Sentiment Analysis
  - SQLite database
