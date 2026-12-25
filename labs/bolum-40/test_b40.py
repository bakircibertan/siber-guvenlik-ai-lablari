from gradyan_bayes import bayes_alarm, gradyan_inisi


def test_gradyan():
    assert abs(gradyan_inisi(ogrenme_orani=0.1)[-1] - 3) < 1e-3
    assert abs(gradyan_inisi(ogrenme_orani=1.05)[-1]) > 100     # çok büyük oran ıraksar


def test_bayes_taban_orani():
    assert 0.08 < bayes_alarm(0.001, 0.99, 0.01) < 0.10
