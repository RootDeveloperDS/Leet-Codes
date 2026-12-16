class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        mapp = {}
        for i in range(len(strs)):
            key = "".join(sorted(strs[i])) # sorts the string, and find its parent anagram string.
            listt = mapp.get(key, []) # returns the list having the same parent string.
            listt.append(strs[i]) # append this string , as a child of parent string.
            mapp[key] = listt # update the map with the new values.
        #print(mapp)

        return [elem for elem in mapp.values()]