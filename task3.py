import timeit
from pathlib import Path


class BoyerMoore:

    @staticmethod
    def search(text: str, pattern: str) -> int:
        m, n = len(pattern), len(text)
        if m > n:
            return -1

        skip = {pattern[i]: m - i - 1 for i in range(m - 1)}

        i = m - 1
        while i < n:
            j = m - 1
            k = i
            while j >= 0 and text[k] == pattern[j]:
                j -= 1
                k -= 1
            if j < 0:
                return k + 1
            i += skip.get(text[i], m)

        return -1


class KnuthMorrisPratt:

    @staticmethod
    def _compute_lps(pattern: str) -> list[int]:
        m = len(pattern)
        lps = [0] * m
        length = 0
        i = 1

        while i < m:
            if pattern[i] == pattern[length]:
                length += 1
                lps[i] = length
                i += 1
            elif length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1

        return lps

    @staticmethod
    def search(text: str, pattern: str) -> int:
        m, n = len(pattern), len(text)
        if m > n:
            return -1

        lps = KnuthMorrisPratt._compute_lps(pattern)
        i = j = 0

        while i < n:
            if pattern[j] == text[i]:
                i += 1
                j += 1
            if j == m:
                return i - j
            elif i < n and pattern[j] != text[i]:
                if j != 0:
                    j = lps[j - 1]
                else:
                    i += 1

        return -1


class RabinKarp:
    BASE = 256
    MOD = 101

    @staticmethod
    def search(text: str, pattern: str) -> int:
        m, n = len(pattern), len(text)
        if m > n:
            return -1

        h = pow(RabinKarp.BASE, m - 1) % RabinKarp.MOD
        p_hash = t_hash = 0

        for i in range(m):
            p_hash = (RabinKarp.BASE * p_hash + ord(pattern[i])) % RabinKarp.MOD
            t_hash = (RabinKarp.BASE * t_hash + ord(text[i])) % RabinKarp.MOD

        for i in range(n - m + 1):
            if p_hash == t_hash and text[i:i + m] == pattern:
                return i
            if i < n - m:
                t_hash = (RabinKarp.BASE * (t_hash - ord(text[i]) * h) + ord(text[i + m])) % RabinKarp.MOD
                if t_hash < 0:
                    t_hash += RabinKarp.MOD

        return -1


class SubstringSearchBenchmark:

    def __init__(self, iterations: int = 1000):
        self.iterations = iterations
        self.algorithms = {
            "Boyer-Moore": BoyerMoore.search,
            "KMP": KnuthMorrisPratt.search,
            "Rabin-Karp": RabinKarp.search,
        }

    def _load_file(self, filepath: str) -> str:
        path = Path(filepath)
        return path.read_text(encoding="utf-8", errors="ignore")

    def _measure(self, func, text: str, pattern: str) -> float:
        return timeit.timeit(lambda: func(text, pattern), number=self.iterations)

    def run(self, filepath: str | Path, existing: str, fictional: str) -> dict:
        text = self._load_file(str(filepath))
        results = {"existing": {}, "fictional": {}}

        for name, func in self.algorithms.items():
            results["existing"][name] = self._measure(func, text, existing)
            results["fictional"][name] = self._measure(func, text, fictional)

        return results

    @staticmethod
    def print_results(article_name: str, results: dict) -> None:
        print(f"\n{article_name}")
        print("-" * 60)
        print(f"{'Algorithm':<15} {'Existing (sec)':<15} {'Fictional (sec)':<15}")
        print("-" * 60)

        for algo in results["existing"]:
            ex_time = results["existing"][algo]
            fic_time = results["fictional"][algo]
            print(f"{algo:<15} {ex_time:<15f} {fic_time:<15f}")

    @staticmethod
    def find_fastest(results: dict, pattern_type: str) -> str:
        return min(results[pattern_type], key=results[pattern_type].get)


if __name__ == "__main__":
    base_path = Path(__file__).parent

    benchmark = SubstringSearchBenchmark(iterations=1000)

    existing_pattern = "теорії алгоритмів"
    fictional_pattern = "xyz_123qwerty"

    print("Substring Search Algorithms Comparison")
    print(f"Iterations: {benchmark.iterations}")
    print(f"Existing pattern: '{existing_pattern}'")
    print(f"Fictional pattern: '{fictional_pattern}'")

    results_one = benchmark.run(base_path / "article_one.txt", existing_pattern, fictional_pattern)
    benchmark.print_results("Article 1", results_one)

    results_two = benchmark.run(base_path / "article_two.txt", existing_pattern, fictional_pattern)
    benchmark.print_results("Article 2", results_two)

    print("")
    print("CONCLUSIONS")

    print(f"\nArticle 1:")
    print(f"  Fastest (existing): {benchmark.find_fastest(results_one, 'existing')}")
    print(f"  Fastest (fictional): {benchmark.find_fastest(results_one, 'fictional')}")

    print(f"\nArticle 2:")
    print(f"  Fastest (existing): {benchmark.find_fastest(results_two, 'existing')}")
    print(f"  Fastest (fictional): {benchmark.find_fastest(results_two, 'fictional')}")

    total = {}
    for algo in benchmark.algorithms:
        total[algo] = (
            results_one["existing"][algo] + results_one["fictional"][algo] +
            results_two["existing"][algo] + results_two["fictional"][algo]
        )

    overall_fastest = min(total, key=total.get)
    print(f"\nOverall fastest: {overall_fastest}")
