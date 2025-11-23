from dataclasses import dataclass


@dataclass
class SearchResult:
    iterations: int
    upper_bound: float | None


class BinarySearch:

    def __init__(self, data: list[float]):
        self.data = sorted(data)

    def find_upper_bound(self, value: float) -> SearchResult:
        if not self.data:
            return SearchResult(0, None)

        left = 0
        right = len(self.data) - 1
        iterations = 0
        upper_bound = None

        while left <= right:
            iterations += 1
            mid = (left + right) // 2

            if self.data[mid] >= value:
                upper_bound = self.data[mid]
                right = mid - 1
            else:
                left = mid + 1

        return SearchResult(iterations, upper_bound)


if __name__ == "__main__":
    search = BinarySearch([1.1, 2.5, 3.3, 4.7, 5.9, 7.2, 8.8, 9.1])

    print(f"Array: {search.data}\n")

    for target in [5.0, 3.3, 0.5, 10.0, 7.2, 6.0]:
        result = search.find_upper_bound(target)
        print(f"Target: {target:>5} -> iterations: {result.iterations}, upper_bound: {result.upper_bound}")
