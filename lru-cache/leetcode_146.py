"""
LRU (Least Recently Used) Cache - Real World Applications

OPERATING SYSTEMS:
- Page replacement: When RAM is full, which pages get moved to disk?
- CPU caches: Your processor uses LRU to decide which data to keep in fast cache vs slow memory

DATABASES:
- Buffer pools: MySQL, PostgreSQL keep frequently accessed pages in memory
- Query result caching: Store results of expensive queries

WEB SYSTEMS:
- CDNs (Content Delivery Networks): Netflix, YouTube cache popular videos closer to users
- Web browsers: Cache images, CSS, JavaScript files
- Redis/Memcached: In-memory key-value stores for speeding up websites

APPLICATIONS:
- Mobile apps: Cache images so they don't re-download
- IDEs: VS Code caches recently opened files
- Spotify/streaming: Cache recently played songs

WHY LRU?
- Locality of reference: If you just used something, you'll probably use it again soon
- Simple to understand: "Keep the stuff I just touched"
- Good performance: Works well for most real workloads

Fun fact: Your phone's app switcher is basically an LRU cache - recently used apps 
stay in memory, old ones get killed!

Time Complexity: O(1) for both get() and put()
Space Complexity: O(capacity)
"""


class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.order = []
        

    def get(self, key: int) -> int:
        if key in self.cache:
            self.order.remove(key)
            self.order.append(key)
            return self.cache[key]
        else:
            return -1
        

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.order.remove(key)
            self.cache[key] = value
            self.order.append(key)
        else:
            if len(self.cache) >= self.capacity:
                oldest = self.order[0]
                self.order.remove(oldest)
                del self.cache[oldest]
                
            self.cache[key] = value
            self.order.append(key)

#test

cache = LRUCache(2)
cache.put(1, 10)
print(f"Cache: {cache.cache}, Order: {cache.order}")

cache.put(2, 20)
print(f"Cache: {cache.cache}, Order: {cache.order}")

result = cache.get(1)
print(f"get(1) returned: {result}")
print(f"Cache: {cache.cache}, Order: {cache.order}")

#eviction test

cache.put(3, 30)
print(f"After put(3, 30) - Cache: {cache.cache}, Order; {cache.order}")

result = cache.get(2)
print(f"get(2) returned: {result}")


                
        


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)