class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # Create a char frequency array and transform it into a max heap to process more
        # frequent elements first
        count = [0] * 26
        for task in tasks:
            # Decrement the counter so that heapifying count makes it a max heap
            count[ord(task) - ord('A')] -= 1
        # Remove nonexistent tasks; if we include them, we would be popping nonexistent tasks 
        # (counts of 0) from the heap and processing them as if they were real
        count = [freq for freq in count if freq]
        heapq.heapify(count)

        # Store tasks on cooldown as tuple (remaining frequency, cooldown expiration)
        # Since every task has the same cooldown duration, tasks become available in the same
        # order they enter the queue
        q = deque()

        time = 0

        # As long as one of these aren't empty, it means there are more tasks to process
        while count or q:
            # time increments unconditionally because every iteration represents one interval
            # whether we process a task or remain idle because all remaining tasks are on
            # cooldown
            time += 1

            # If there are tasks available to be processed (meaning they do not need any
            # cooldown yet)
            if count:
                # Get the count and increment it by 1 to represent 1 task processed
                # Remember, the frequencies are negative, so to "decrement" it, we add 1
                cnt = 1 + heapq.heappop(count)

                # If there's still more of the same task, we can process it after n cycles
                if cnt:
                    q.append((cnt, time + n))
            
            # If the first task is now available to be processed (if any), pop it from the
            # queue and add that task to the max heap
            # Tasks return to the heap at the end of time + n, allowing it to
            # be processed again
            if q and q[0][1] == time:
                heapq.heappush(count, q.popleft()[0])
        
        return time