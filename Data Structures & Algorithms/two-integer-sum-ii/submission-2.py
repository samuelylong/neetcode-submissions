class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        num = 0
        forward_index = 0
        forward_number = 0

        backward_index = len(numbers) - 1
        backward_number = 0
        while True:
            forward_number = numbers[forward_index]
            backward_number = numbers[backward_index]

            num = backward_number + forward_number
            
            if num == target:
                return [forward_index + 1, backward_index + 1] # add one because of the index 

            if num > target: #if calculated number is larger than targeted number
                backward_index -= 1

            if num < target: # if calculated number is smaller than targeted number
                forward_index += 1