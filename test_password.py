def check_password(password):
    return len(password) == 6

def test_correct_password():
    assert check_password("alex12") == True

def test_correct_password():
    assert check_password("alex1") == False

def test_correct_password():
    assert check_password("alex123456") == False
