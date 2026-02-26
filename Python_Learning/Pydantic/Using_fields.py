from pydantic import BaseModel , Field

class Emplloyee(BaseModel):
    id : int
    name : str = Field(
        ..., #it indecates that it is complusory 
        min_length= 2,
        max_length= 15,
        description="names of employee",
    )
    age : int = Field(
        ...,
        ge=0,# ge(geater than or equal) and le (less than or equal) Feids check karta hai (inbulid hai) 
        le=150,
        description="age of employee"
    )


details = {
    "id": 1,
    "name": "saish",
    "age": 19
}
After_validating = Emplloyee(**details)
print(After_validating)