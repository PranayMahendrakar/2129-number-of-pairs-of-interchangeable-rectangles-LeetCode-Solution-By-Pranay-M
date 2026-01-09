class Solution:
    def interchangeableRectangles(self, rectangles: List[List[int]]) -> int:
        from math import gcd
        from collections import Counter
        
        ratios = Counter()
        for w, h in rectangles:
            g = gcd(w, h)
            ratios[(w // g, h // g)] += 1
        
        count = 0
        for freq in ratios.values():
            count += freq * (freq - 1) // 2
        
        return count