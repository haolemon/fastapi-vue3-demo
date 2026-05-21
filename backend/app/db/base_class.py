import uuid
from sqlalchemy import Column, String, DateTime, Boolean, Integer, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import declarative_base


Base = declarative_base()


class BaseEntityMixin:
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, comment="主键")
    sort_code = Column(Integer, default=0, comment="排序码")
    delete_mark = Column(Boolean, default=False, comment="删除标记, False未删, True删除")
    created_on = Column(DateTime(timezone=True), server_default=func.now(), comment="创建时间")
    created_user_id = Column(String(40), comment="创建人id")
    created_by = Column(String(40), comment="创建人")
    modified_on = Column(DateTime(timezone=True), onupdate=func.now(), comment="修改时间")
    modified_user_id = Column(String(40), comment="修改人id")
    modified_by = Column(String(40), comment="修改人")
    audit_on = Column(DateTime(timezone=True), comment="审核时间")
    audit_user_id = Column(String(40), comment="审核人id")
    audit_by = Column(String(40), comment="审核人")
