class Twitter:

    def __init__(self):
        self.following = defaultdict(set)
        self.tweets = defaultdict(list)
        self.time = 0
        

    def postTweet(self, userId: int, tweetId: int) -> None:
        
        self.tweets[userId].append((self.time,tweetId))
        self.time += 1
        

    def getNewsFeed(self, userId: int) -> List[int]:
        h = []
        
        for f in self.following[userId]:
            for t in self.tweets[f]:
                heapq.heappush(h, t)
                if len(h) > 10:
                    heapq.heappop(h)
        for t in self.tweets[userId]:
            heapq.heappush(h, t)
            if len(h) > 10:
                heapq.heappop(h)
        res = []
        
        while h:
            res.append(heapq.heappop(h)[1])
        return res[::-1]
        

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId == followeeId:
            return
        self.following[followerId].add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId == followeeId:
            return
        self.following[followerId].discard(followeeId)