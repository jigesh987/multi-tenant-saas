from pydantic import BaseModel, EmailStr


class AddMemberRequest(BaseModel):
    email: EmailStr
    role: str

class MemberResponse(BaseModel):
    user_id: int
    organization_id: int
    role: str

    class Config:
        from_attributes = True
