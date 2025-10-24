import praw
import pandas as pd
from datetime import datetime
import time
import os
from rich.console import Console

# --- CONFIG ---
client_id = "WIj_Avovo_qe7yivbWkjpw"
client_secret = "p9iInoRI9HpIv1mZiuxX9ba2pQmCuQ"
user_agent = "job-crawler-v1"
output_file = "live_hiring_posts.csv"

subreddits = [
    "forhire", "remotejs", "remotejobs", "webdevjobs", "programmingjobs", "techjobs", "forhireinindia",
    "freelance", "slavelabour", "beermoney", "webdev", "cscareerquestions", "learnprogramming", "remotework",
    "onlyfansadvice", "AskMarketing", "smallbusiness", "Entrepreneur", "CreatorsAdvice", "VirtualAssistant4Hire",
    "freelance_forhire", "ExecutiveAssistants", "VirtualAssistant", "DigitalNomadJobs"
]

seen_urls = set()
console = Console()

# --- Reddit Auth ---
reddit = praw.Reddit(
    client_id=client_id,
    client_secret=client_secret,
    user_agent=user_agent
)

# --- Load existing data ---
if os.path.exists(output_file):
    existing_df = pd.read_csv(output_file)
    seen_urls = set(existing_df["url"])
else:
    existing_df = pd.DataFrame()

# --- Log utility ---
def log(msg, style="bold cyan"):
    console.print(f"[{datetime.now().strftime('%H:%M:%S')}] {msg}", style=style)

# --- Main Loop ---
log("🚀 Real-time Reddit Job Crawler started")

try:
    while True:
        new_posts = []

        for sub in subreddits:
            try:
                subreddit = reddit.subreddit(sub)
                for post in subreddit.new(limit=20):
                    if "[hiring]" in post.title.lower() and post.url not in seen_urls:
                        if any(bad in post.title.lower() for bad in ["quick", "referral", "sign up"]):
                            continue  # filter spam

                        seen_urls.add(post.url)
                        post_data = {
                            "title": post.title,
                            "url": post.url,
                            "created": datetime.utcfromtimestamp(post.created_utc).strftime('%Y-%m-%d %H:%M:%S'),
                            "subreddit": sub,
                            "author": post.author.name if post.author else "N/A",
                            "score": post.score,
                            "comments": post.num_comments,
                            "text": post.selftext
                        }
                        new_posts.append(post_data)

            except Exception as e:
                log(f"⚠️ Skipping r/{sub} - Invalid or inaccessible subreddit: {e}", style="bold red")

        if new_posts:
            df_new = pd.DataFrame(new_posts)
            existing_df = pd.concat([existing_df, df_new], ignore_index=True)
            existing_df.to_csv(output_file, index=False)
            log(f"✅ {len(new_posts)} new posts saved!", style="green")
        else:
            log("📭 No new real-time posts found")

        time.sleep(60)  # wait 1 minute

except KeyboardInterrupt:
    log("🛑 Crawler stopped by user", style="red")
