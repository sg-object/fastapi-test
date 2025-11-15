from fastapi import Request, Depends, HTTPException
from database import get_db
from sqlalchemy.orm import Session
from models import User, UserRole, RoleConnection
from user.user_service import get_current_user

def check_user_role(req: Request, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    _method = req.method
    _path = req.url.path
    _path = req.scope.get("route").path

    print('======================================')
    print('======================================')
    print('User ID    : ' + user.id)
    print('Method     : ' + _method)
    print('Route Path : ' + _path)
    print('======================================')
    print('======================================')

    _user_role = db.query(UserRole).filter(UserRole.user_id == user.id).first()
    if _user_role is None:
        raise HTTPException(status_code=401, detail="")

    _query = db.query(RoleConnection).filter(RoleConnection.role_id == _user_role.role_id)
    _query = _query.filter(RoleConnection.url == _path)
    _query = _query.filter(RoleConnection.method == _method)
    _connection = _query.first()

    if _connection is None:
        raise HTTPException(status_code=403, detail="")