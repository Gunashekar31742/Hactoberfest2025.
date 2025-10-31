class Solution:
    def robotWithString(self, s):
        min_from_right = [None] * len(s)
        min_char = 'z'
        for i in range(len(s) - 1, -1, -1):
            min_char = min(min_char, s[i])
            min_from_right[i] = min_char

        t = []
        result = []

        for i, ch in enumerate(s):
            t.append(ch)
            while t and (i == len(s) - 1 or t[-1] <= min_from_right[i + 1]):
                result.append(t.pop())

        return ''.join(result)
