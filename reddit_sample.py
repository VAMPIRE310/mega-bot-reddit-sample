 import praw
  from datetime import datetime

  class RedditSentimentAnalyzer:
      def __init__(self, client_id, client_secret, user_agent):
          self.reddit = praw.Reddit(
              client_id=client_id,
              client_secret=client_secret,
              user_agent=user_agent,
              check_for_async=False
          )

      def analyze_sentiment(self, subreddit_name, symbol, limit=25):
          """Analyze sentiment for a cryptocurrency symbol"""
          subreddit = self.reddit.subreddit(subreddit_name)
          posts = list(subreddit.search(symbol, limit=limit, sort='new'))

          sentiment_scores = []
          for post in posts:
              title = post.title.lower()
              bullish = ['bullish', 'moon', 'pump', 'breakout', ' ATH']
              bearish = ['bearish', 'dump', 'crash', 'dip', 'correction']

              if any(word in title for word in bullish):
                  sentiment_scores.append(1.0)
              elif any(word in title for word in bearish):
                  sentiment_scores.append(0.0)
              else:
                  sentiment_scores.append(0.5)

          if not sentiment_scores:
              return None

          return {
              'symbol': symbol,
              'subreddit': subreddit_name,
              'avg_sentiment': sum(sentiment_scores) / len(sentiment_scores),
              'mentions': len(sentiment_scores),
              'timestamp': datetime.now().isoformat()
          }

  if __name__ == "__main__":
      analyzer = RedditSentimentAnalyzer(
          client_id="YOUR_CLIENT_ID",
          client_secret="YOUR_CLIENT_SECRET",
          user_agent="MEGA_BOT_Sentiment/1.0"
      )
      result = analyzer.analyze_sentiment("cryptocurrency", "BTC")
      print(f"Bitcoin sentiment: {result['avg_sentiment']:.2f}")
