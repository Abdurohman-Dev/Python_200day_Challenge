def get_valid_scores(*scores):
    pure_scores = [number for number in scores if number <= 100 and number >= 0]
    return pure_scores
print(get_valid_scores(85, -10, 92, 120, 45, 0, 100))