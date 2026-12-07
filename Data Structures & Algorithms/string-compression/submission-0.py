class Solution:
    def compress(self, chars: List[str]) -> int:
        read = 0       # reads the original characters
        write = 0      # writes the compressed characters
        n = len(chars)

        while read < n:
            current = chars[read]   # character of the current group
            count = 0               # number of times it repeats

            # Count all consecutive occurrences of current
            while read < n and chars[read] == current:
                read += 1
                count += 1

            # Write the character once
            chars[write] = current
            write += 1

            # If the group has more than one character, write its count
            if count > 1:
                for digit in str(count):  # e.g. 12 -> '1', '2'
                    chars[write] = digit
                    write += 1

        return write  # new compressed length