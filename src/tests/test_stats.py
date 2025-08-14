import stats


def test_time_average():
    x, y = [3.362, 34.23]
    num_trials = 15

    def mock_data(num1, num2):
        return num1 + num2

    assert stats.time_average(
        mock_data, x, y, num_trials=num_trials) == (x + y)
