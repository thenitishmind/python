"""
Day 24: Group Anagrams
Program: Group strings that are anagrams together
"""

def group_anagrams(strs):
    from collections import defaultdict
    
    anagram_map = defaultdict(list)
    
    for s in strs:
        sorted_s = ''.join(sorted(s))
        anagram_map[sorted_s].append(s)
    
    return list(anagram_map.values())

if __name__ == "__main__":
    strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
    print(f"Input: {strs}")
    print(f"Grouped anagrams: {group_anagrams(strs)}")

