Project: Real-Time Reddit Job Crawler
Overview

This Python project continuously crawls Reddit for real-time "[hiring]" posts across multiple job-related subreddits. It filters spam, avoids duplicate entries, and stores posts in a CSV file for easy tracking and analysis.

The crawler uses PRAW for Reddit API access and pandas for data handling, with rich for elegant console logs.

Features

Monitors 20+ job-related subreddits in real-time.

Filters spammy posts (e.g., "quick", "referral", "sign up").

Stores posts in a CSV file (live_hiring_posts.csv).

Handles Reddit API exceptions gracefully.

Real-time logging with timestamp and color-coded messages.

Continues running until manually stopped. 