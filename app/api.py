import json
import random
from fastapi import APIRouter
from app.schemas import ReviewRequest
from app.coupon import (
    generate_percentage_coupon,
    generate_b1g1_coupon,
    generate_free_shipping
)
from app.prompts import build_prompt
from app.llm import llm

router = APIRouter()

@router.post("/review")
def review_handler(request: ReviewRequest):
    if not request.review or not request.review.strip():
        return {
            "error": "Review text cannot be empty."
        }
    
    prompt = build_prompt(review=request.review)
    response = llm.invoke(prompt)

    try:
        result = json.loads(response.content)
    except:
        return {"error": "Invalid JSON from LLM"}

    sentiment = result.get("sentiment")
    issue_type = result.get("issue_type")
    final_response = result.get("response")

    coupon_data = None

    if request.is_offer and sentiment == "bad":

        if issue_type == "shipping":
            coupon = generate_free_shipping()
            coupon_data = {
                "type": "free_shipping",
                "code": coupon["code"],
                "valid_till": coupon["valid_till"]
            }

        elif issue_type == "product":
            coupon = generate_percentage_coupon()
            coupon_data = {
                "type": "percentage",
                "code": coupon["code"],
                "discount": coupon["discount"],
                "valid_till": coupon["valid_till"]
            }

        elif issue_type == "service":
            coupon = generate_b1g1_coupon()
            coupon_data = {
                "type": "b1g1",
                "code": coupon["code"],
                "valid_till": coupon["valid_till"]
            }

        else:
            coupon = generate_percentage_coupon()
            coupon_data = {
                "type": "percentage",
                "code": coupon["code"],
                "discount": coupon["discount"],
                "valid_till": coupon["valid_till"]
            }

        prompt = build_prompt(
            review=request.review,
            is_offer=True,
            coupon_data=coupon_data
        )

        response = llm.invoke(prompt)

        try:
            result = json.loads(response.content)
            final_response = result.get("response")
        except:
            pass

    return {
        "sentiment": sentiment,
        "response": final_response
    }
