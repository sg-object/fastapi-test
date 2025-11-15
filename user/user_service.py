from models import User

def get_current_user():
    return User(id='test', name='홍길동')