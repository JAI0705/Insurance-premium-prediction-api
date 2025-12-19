from typing import Dict, Literal

from pydantic import BaseModel, Field


## Here these red are beacuse i have not used the best practice for pydanticV2 but the code still works. (You should use Annotated[str,Field()])
class PredictionResponse(BaseModel):
    predicted_category: str = Field(
        ..., description="The predicted insurance premium category ", example="High"
    )
    confidence: float = Field(
        ...,
        description="Model's confidence score for the predicted class (range 0 to 1)",
        example=0.3456,
    )
    class_probability: Dict[str, float] = Field(
        ...,
        description="Probability distribution acorss all possible cases",
        example={"Low": 0.01, "medium": 0.15, "high": 0.84},
    )
