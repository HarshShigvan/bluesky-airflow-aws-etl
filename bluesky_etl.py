import requests
import pandas as pd

def run_bluesky_etl():
    # Bluesky public API endpoint (No API key needed)
    url = "https://public.api.bsky.app/xrpc/app.bsky.feed.getAuthorFeed"
    params = {
        "actor": "bsky.app",  # Tujhya aavadicha konatahi public Bluesky handle taku shaktos
        "limit": 50
    }

    print("Fetching data from Bluesky API...")
    response = requests.get(url, params=params)
    response.raise_for_status()
    data = response.json()

    posts_list = []
    for item in data.get("feed", []):
        post = item.get("post", {})
        author = post.get("author", {})
        record = post.get("record", {})

        refined_post = {
            "user": author.get("handle"),
            "display_name": author.get("displayName"),
            "text": record.get("text"),
            "like_count": post.get("likeCount", 0),
            "repost_count": post.get("repostCount", 0),
            "reply_count": post.get("replyCount", 0),
            "created_at": record.get("createdAt")
        }
        posts_list.append(refined_post)

    # Convert to DataFrame and save as CSV
    df = pd.DataFrame(posts_list)
    output_file = "refined_bluesky_posts.csv"
    df.to_csv(output_file, index=False, encoding="utf-8")
    print(f"Done! {len(df)} posts saved to {output_file}")

if __name__ == "__main__":
    run_bluesky_etl()