from pydantic import BaseModel


class MembershipResponse(BaseModel):
    user_id:int
    organization_id:int
    role:str
    
    class Config:
        from_attributes=True