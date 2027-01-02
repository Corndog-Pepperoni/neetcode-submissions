class Twitter:

    def __init__(self):
        # Map users to their tweets
        self.tweets = defaultdict(list)
        # Map users to whoever they're following
        self.follows = defaultdict(set)
        self.time = 0
        
    def postTweet(self, userId: int, tweetId: int) -> None:
        # Publish a new tweet with tweetId by userId; assume each tweetId is unique

        # Adding tweets automatically sort them by time, where bigger time means more recent
        self.tweets[userId].append([self.time, tweetId])
        if len(self.tweets[userId]) > 10:
            # Pop the oldest time (the first element)
            self.tweets[userId].pop(0)
        self.time += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        # Fetch at most the 10 most recent tweet IDs in the user's news feed
        # Each item must be posted by the user or users who the user is following
        # Tweet IDs should be ordered from most recent to least recent -> max heap
        
        res = []
        minHeap = []

        # Get the most recent tweet from the curr userId and every user the userId follows
        # The | operator creates the union of the two sets without modifying the original set
        for followeeId in self.follows[userId] | {userId}:
            if followeeId in self.tweets:
                # Keep track of the index for the most recent tweets
                index = len(self.tweets[followeeId]) - 1
                time, tweetId = self.tweets[followeeId][index]
                # index - 1 gives access to the next recent tweet of the followeeId
                # Make time negative to make a max heap; a bigger time means a more recent
                # tweet, so we need to get the largest times
                minHeap.append((-time, tweetId, followeeId, index - 1))

        heapq.heapify(minHeap)

        # While there are still elements in the minHeap and there are less than 10 results,
        # keep adding the most recent tweets to the result
        while minHeap and len(res) < 10:
            time, tweet, followee, index = heapq.heappop(minHeap)
            res.append(tweet)
            # Add the next recent tweet from the followee that was just processed (for every
            # element popped, there should be an element added) if there are still tweets from
            # them to process
            if index >= 0:
                time, tweet = self.tweets[followee][index]
                heapq.heappush(minHeap, (-time, tweet, followee, index - 1))
        
        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        # followerId follows followeeId
        self.follows[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        # followerId unfollows followeeId
        if followerId in self.follows and followeeId in self.follows[followerId]:
            self.follows[followerId].remove(followeeId)