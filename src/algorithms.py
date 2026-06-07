class StringMatcher:
    @staticmethod
    def naive_search(text: str, pattern: str) -> bool:
        """Brute-force string matching implementation. O(n * m) time complexity."""
        n, m = len(text), len(pattern)
        if m == 0 or n < m:
            return False
        
        for i in range(n - m + 1):
            j = 0
            while j < m and text[i + j] == pattern[j]:
                j += 1
            if j == m:
                return True
        return False

    @staticmethod
    def compute_lps(pattern: str) -> list:
        """Computes Longest Proper Prefix which is also Suffix array for KMP."""
        m = len(pattern)
        lps = [0] * m
        length = 0 
        i = 1

        while i < m:
            if pattern[i] == pattern[length]:
                length += 1
                lps[i] = length
                i += 1
            else:
                if length != 0:
                    length = lps[length - 1]
                else:
                    lps[i] = 0
                    i += 1
        return lps

    @classmethod
    def kmp_search(cls, text: str, pattern: str) -> bool:
        """Knuth-Morris-Pratt string matching. O(n + m) time complexity."""
        n, m = len(text), len(pattern)
        if m == 0:
            return True
        if n < m:
            return False

        lps = cls.compute_lps(pattern)
        i = 0  # index for text
        j = 0  # index for pattern

        while i < n:
            if pattern[j] == text[i]:
                i += 1
                j += 1

            if j == m:
                return True  # Pattern found
            elif i < n and pattern[j] != text[i]:
                if j != 0:
                    j = lps[j - 1]
                else:
                    i += 1
        return False

    @staticmethod
    def rabin_karp_search(text: str, pattern: str, prime: int = 101) -> bool:
        """Rabin-Karp using a Rolling Hash window. Average: O(n + m), Worst: O(n * m)."""
        n, m = len(text), len(pattern)
        if m == 0:
            return True
        if n < m:
            return False

        d = 256  # Alphabet Size
        p_hash = 0  # Hash value for pattern
        t_hash = 0  # Hash value for text window
        h = 1

        # The value of h would be "pow(d, m-1) % prime"
        for i in range(m - 1):
            h = (h * d) % prime

        # Calculate initial hash values of pattern and first window
        for i in range(m):
            p_hash = (d * p_hash + ord(pattern[i])) % prime
            t_hash = (d * t_hash + ord(text[i])) % prime

        # Slide the pattern over text one by one
        for i in range(n - m + 1):
            if p_hash == t_hash:
                # Check characters one by one on matching hash value
                match = True
                for j in range(m):
                    if text[i + j] != pattern[j]:
                        match = False
                        break
                if match:
                    return True

            # Calculate hash value for next window of text
            if i < n - m:
                t_hash = (d * (t_hash - ord(text[i]) * h) + ord(text[i + m])) % prime
                if t_hash < 0:
                    t_hash = t_hash + prime
        return False