from pydantic import BaseModel,HttpUrl,ConfigDict
from datetime import datetime

class URLCreate(BaseModel):
    original_url:HttpUrl

class URLResponse(BaseModel):
    id:int
    original_url:str
    short_code:str
    created_at:datetime
    expires_at:datetime | None
    click_count:int

    model_config=ConfigDict(from_attributes=True)


