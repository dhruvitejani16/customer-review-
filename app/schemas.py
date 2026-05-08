from pydantic import BaseModel

class ReviewRequest(BaseModel):
    review: str
    is_offer: bool = False