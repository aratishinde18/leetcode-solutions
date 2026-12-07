class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        buckets = 0
        # Track the index of the last placed bucket (initialized to -2 so index 0 isn't falsely matched)
        last_bucket = -2
        
        for i, ch in enumerate(hamsters):
            if ch == 'H':
                # 1. Already fed by a bucket immediately to its left
                if last_bucket == i - 1:
                    continue
                
                # 2. Greedily place a bucket to the right so it might feed i + 2 as well
                if i + 1 < n and hamsters[i + 1] == '.':
                    buckets += 1
                    last_bucket = i + 1
                # 3. Otherwise, place a bucket to the left if available
                elif i - 1 >= 0 and hamsters[i - 1] == '.':
                    buckets += 1
                    last_bucket = i - 1
                # 4. Trapped on both sides -> impossible
                else:
                    return -1
                    
        return buckets
        