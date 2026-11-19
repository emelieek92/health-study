def calculate_statistics(data):
    """Calculate mean, median, minimum and maximum"""
    return data.agg (["mean", "median", "min", "max"])

class HealthAnalyzer: 
    """Analysing health data using the DataFrame"""

    def __init__(self, data):
        """Storing the health data"""
        self.data = data 

    def descriptive_statistics(self):
        """Calculating the decriptive statistics for the healt data"""
        return calculate_statistics(self.data)
