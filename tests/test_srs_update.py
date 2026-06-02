from scripts.srs_update import calculate_sm2

def test_sm2_perfect_score_resets_interval():
    result = calculate_sm2(0, 2.5, 5)
    assert result["interval_days"] == 1
    assert result["easiness_factor"] == 2.6

def test_sm2_good_score_increases_interval():
    r1 = calculate_sm2(0, 2.5, 4)
    assert r1["interval_days"] == 1
    assert r1["easiness_factor"] == 2.5

    r2 = calculate_sm2(1, 2.5, 4)
    assert r2["interval_days"] == 6
    assert r2["easiness_factor"] == 2.5

def test_sm2_low_score_resets_interval():
    result = calculate_sm2(5, 2.5, 2)
    assert result["interval_days"] == 1
    assert result["easiness_factor"] == 2.5

def test_sm2_minimum_easiness_factor():
    result = calculate_sm2(3, 1.3, 1)
    assert result["easiness_factor"] == 1.3

def test_sm2_score_below_3_resets():
    result = calculate_sm2(6, 2.5, 1)
    assert result["interval_days"] == 1
    assert result["repentances"] == 0

def test_sm2_third_repetition_uses_previous_interval():
    r1 = calculate_sm2(0, 2.5, 4)
    assert r1["interval_days"] == 1
    r2 = calculate_sm2(1, 2.5, 4, previous_interval=1)
    assert r2["interval_days"] == 6
    r3 = calculate_sm2(2, 2.5, 4, previous_interval=6)
    assert r3["interval_days"] == 15
    assert r3["easiness_factor"] == 2.5
