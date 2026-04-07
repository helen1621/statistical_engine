import math
from collections import Counter

class StatEngine:
    def __init__(self, data):
        if not data:
            raise ValueError("Dataset cannot be empty")

        # Clean data: keep only numbers
        cleaned = []
        for x in data:
            if isinstance(x, (int, float)):
                cleaned.append(x)
            else:
                raise TypeError(f"Invalid data type: {x}")

        if len(cleaned) == 0:
            raise ValueError("No valid numeric data")

        self.data = cleaned
    def get_mean(self):
            return sum(self.data) / len(self.data)
    def get_median(self):
        sorted_data = sorted(self.data)
        n = len(sorted_data)
        mid = n // 2

        if n % 2 == 0:
            return (sorted_data[mid - 1] + sorted_data[mid]) / 2
        else:
            return sorted_data[mid]
        

    def get_mode(self):
        freq = Counter(self.data)
        max_count = max(freq.values())

        if max_count == 1:
            return "No mode (all values unique)"

        modes = [k for k, v in freq.items() if v == max_count]
        return modes


    def get_variance(self, is_sample=True):
        n = len(self.data)
        mean = self.get_mean()

        squared_diff = [(x - mean) ** 2 for x in self.data]

        if is_sample:
            if n < 2:
                raise ValueError("Sample variance requires at least 2 data points")
            return sum(squared_diff) / (n - 1)
        else:
            return sum(squared_diff) / n


    def get_standard_deviation(self, is_sample=True):
        return math.sqrt(self.get_variance(is_sample))

    def get_outliers(self, threshold=2):
        mean = self.get_mean()
        std = self.get_standard_deviation()

        outliers = []
        for x in self.data:
            z_score = abs((x - mean) / std)
            if z_score > threshold:
                outliers.append(x)

        return outliers