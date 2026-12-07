# class called tweet

class Twitter:

    def __init__(self):
        # following hashmap with user as key and follwing hash set as val
        # tweet hashmap with user as key and list of (count, tweetId)

        # heap element with 10 as limit. min-heap
        self.follow_map = {}
        self.tweet_map = {}

        self.counter = 0
        self.limit = 10
        

    def postTweet(self, userId: int, tweetId: int) -> None:
        # up counter by 1
        # check if userId not in tweet map
            # create key with empty list
        # append the count and tweet id
        self.counter += 1
        if userId not in self.tweet_map:
            self.tweet_map[userId] = []
        fmt = (self.counter,tweetId)
        self.tweet_map[userId].append(fmt)
        

    def getNewsFeed(self, userId: int) -> List[int]:
        # list to hold tweets
        # check if userId exists in follow map
            # iterate thru the following set
                # check if they exist in tweet set
                    # concat tweet to list
        # concat own tweets to list

        # convert to min heap
        # while the length exceeded limit
            # heappop
        
        # sort reverse order
        # get out the id only
        tweet_heap = []
        if userId in self.follow_map:
            for following in self.follow_map[userId]:
                if following in self.tweet_map:
                    tweet_heap += self.tweet_map[following]
        if userId in self.tweet_map:
            tweet_heap += self.tweet_map[userId]

        heapq.heapify(tweet_heap)
        while len(tweet_heap) > self.limit:
            heapq.heappop(tweet_heap)

        tweet_heap.sort(reverse = True)
        return [tweetId for count, tweetId in tweet_heap]
        
        

    def follow(self, followerId: int, followeeId: int) -> None:
        # check if follower Id not in follower map
            # create key as followerId with empty set
        # add followeeId
        if followerId not in self.follow_map:
            self.follow_map[followerId] = set()
        self.follow_map[followerId].add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.follow_map[followerId]:
            self.follow_map[followerId].remove(followeeId)
