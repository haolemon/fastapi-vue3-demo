from sqlalchemy import Column, String
from app.db.base_class import Base, BaseEntityMixin


class User(Base, BaseEntityMixin):
    __tablename__ = "sys_user"

    account = Column(String(50), unique=True, nullable=False, comment="账号")
    password = Column(String(128), nullable=False, comment="密码")
    real_name = Column(String(50), comment="真实姓名")
    email = Column(String(100), comment="邮箱")
    phone = Column(String(20), comment="手机号")
    avatar = Column(String(255), comment="头像")
    