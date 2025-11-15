# FastAPI

## main.py
* FastAPI 설정 및 구동 파일
* 6 Line에서 전역으로 권한검사 추가
```python
app = FastAPI(dependencies=[Depends(role_service.check_user_role)])
```
## role/role_service.py
* Role 관련 기능
* role_service의 check_user_role 함수를 main.py에 전역으로 등록
* 현재 코드에서는 DB로 권한 확인을 하지만 구현 방법에 따라 캐시 및 다른 Storage를 활용

## role/role_router.py
* role 관련 API를 등록
* 테스트 용도로 사용

## user/user_service.py
* get_current_user 함수로 로그인한 User의 정보를 가져옴
* 테스트를 위해 단순하게 소스에서 생성해서 사용
* 인증, 인가 방식에 따라 (JWT, DB, Session 등...) 구현

## database.py
* DB 설정 및 기능 정의

## models.py
* SQLAlchemy를 활용해 ORM 방식으로 테이블을 관리하고 사용하기 위한 모델을 정의
