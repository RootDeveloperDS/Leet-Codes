class Solution:
    def compress(self, chars: list[str]) -> int:
        if len(chars) == 1:
            return 1

        ans = []
        read = 0  # index to traverse, count, etc....
        main_array_index_to_write = 0  # actual writing index

        while read < len(chars):
            # take current current_char
            current_char = chars[read]
            freq = 0

            # count the current_char freq
            while read < len(chars) and current_char == chars[read]:
                read += 1
                freq += 1

            # first write the current character to the place, then see next
            chars[main_array_index_to_write] = current_char
            main_array_index_to_write += 1  # inc the index for next ops

            # now decide wheather we have to inset its frequency (>1)!
            if freq > 1:
                # now here is tricky part, "read" now add the frequency with the constraint, that if the freq is 2digit i.e 13 => then it should extended as ["1","3"], i.e. append all the chars of that numerical array to main array.
                # print(list(str(freq)))
                for digit in str(freq):
                    chars[main_array_index_to_write] = digit
                    main_array_index_to_write += 1  # inc the index for next ops

        return main_array_index_to_write  # return the actual place till where the insertion is done , and that will be the length of the answer.


# T(N) = O(N)
# S(N) = O(1)
