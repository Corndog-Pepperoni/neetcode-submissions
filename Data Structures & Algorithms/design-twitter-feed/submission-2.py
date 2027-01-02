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
        # Tweet IDs should be ordered from most recent to least recent -> min heap
        
        res = []
        # No need to heapify if you're buildling a heap from an empty list
        maxHeap = []

        # If the userId follows more than 10 people
        if len(self.follows[userId]) > 10:
            # Initialize minHeap to eliminate the oldest tweets
            minHeap = []

            # Get the most recent tweet from the curr userId and every user the userId follows
            # The | operator creates the union of the two sets without modifying the original
            # set
            for followeeId in self.follows[userId] | {userId}:
                if followeeId in self.tweets:
                    # Keep track of the index for the most recent tweets
                    index = len(self.tweets[followeeId]) - 1
                    time, tweetId = self.tweets[followeeId][index]
                    # index - 1 gives access to the next recent tweet of the followeeId
                    heapq.heappush(minHeap, (time, tweetId, followeeId, index - 1))

                    # Keep the number of elements in the heap at 10 by popping the oldest
                    # tweet
                    if len(minHeap) > 10:
                        heapq.heappop(minHeap)

            # Add the elements of the min heap to the max heap to reverse which tweets are
            # prioritized; before the oldest tweets were prioritized, now we want the most
            # recent tweets (bigger timer = more recent) to be prioritized for building the
            # result
            while minHeap:
                time, tweet, followee, index = heapq.heappop(minHeap)
                # Aready stored index - 1 during the initial insertion
                heapq.heappush(maxHeap, (-time, tweet, followee, index))
        else:
            # Get the most recent tweet from the curr userId and every user the userId follows
            # The | operator creates the union of the two sets without modifying the original
            # set
            for followeeId in self.follows[userId] | {userId}:
                if followeeId in self.tweets:
                    # Keep track of the index for the most recent tweets
                    index = len(self.tweets[followeeId]) - 1
                    time, tweetId = self.tweets[followeeId][index]
                    # index - 1 gives access to the next recent tweet of the followeeId
                    heapq.heappush(maxHeap, (-time, tweetId, followeeId, index - 1))

        # While there are still elements in the max heap and there are less than 10 results,
        # keep adding the most recent tweets to the result
        while maxHeap and len(res) < 10:
            time, tweet, followee, index = heapq.heappop(maxHeap)
            res.append(tweet)
            # Add the next recent tweet from the followee that was just processed (for every
            # element popped, there should be an element added) if there are still tweets from
            # them to process
            if index >= 0:
                time, tweet = self.tweets[followee][index]
                heapq.heappush(maxHeap, (-time, tweet, followee, index - 1))
        
        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        # followerId follows followeeId
        self.follows[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        # followerId unfollows followeeId
        if followerId in self.follows and followeeId in self.follows[followerId]:
            self.follows[followerId].remove(followeeId)