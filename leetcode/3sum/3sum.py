from pathlib import Path
import json
import ast
from collections.abc import Callable

def load_test(folder: Path)->list[tuple]:
    texts = [file.read_text(encoding="utf-8") for file in folder.glob("*.txt")]
    tests = []
    for file_contents in texts:
        answer_key = []
        for content in file_contents.split('\n'):
            if(len(content) < 1):
                continue
            answer_key.append(ast.literal_eval(content))
        tests.append(answer_key)
    return tests

def tests(solution: Callable):
    folder = Path(__file__).resolve().parent / "tests"
    answer_keys = load_test(folder)
    for i in range(len(answer_keys)):
        answer_key = answer_keys[i]
        actual = solution(answer_key[0])
        expected = answer_key[1]
        assert actual == expected, f'\nActual {actual}\nExpected {expected}'
    
def three_sum(nums: list[int]):
    nums.sort()
    triplets = []
    last_seen = None
    i = 0
    while i < len(nums):
        # Skip duplicates
        if(i > 0 and nums[i] == nums[i-1]):
            i = i + 1
            continue
        lo = i + 1
        hi = len(nums) - 1
        while lo < hi:
            sum = nums[i] + nums[lo] + nums[hi]
            if(sum == 0):
                triplets.append([nums[i], nums[lo], nums[hi]])
                hi = hi - 1 
                continue
            if(sum > 0):
                hi = hi - 1
            lo = lo + 1
        i = i + 1

    return triplets

tests(three_sum)
