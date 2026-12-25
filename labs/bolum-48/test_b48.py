from fgsm import X_test, fgsm, lr, y_test


def test_fgsm_dogrulugu_dusurur():
    assert lr.score(X_test, y_test) > 0.9
    assert lr.score(fgsm(lr, X_test, y_test, 0.2), y_test) < 0.3
