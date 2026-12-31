class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        longest_sequence = 0
        sequence_length = 0
        
        for num in nums_set:
            if (num-1) not in nums_set: #if its the start of a sequence

                counter = 0
                while num + counter in nums_set:
                    sequence_length += 1
                    counter += 1

                if sequence_length > longest_sequence: # if sequence
                    longest_sequence = sequence_length
                
                sequence_length = 0

        return longest_sequence