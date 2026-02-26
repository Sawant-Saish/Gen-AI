from pydantic import BaseModel
from typing import List, Dict, Optional

class User(BaseModel):
    id : int
    name : str
    items : List[str] #both mix( the List is from typing and the str is from pydantic), we can also do it
    some_dic : Dict[str,int]
    image_url : Optional[str] = None # none is as the default value , you can also use for the above class object also
    is_active : bool

input_data = {
        "id": 149,
        "name": " saish" ,
        "items":["phone", "mic","tab"], 
        "some_dic":{"man":2,"hands":4} , 
        "is_active":True
        } 

# Passing the dict/user_data to the pydentic to vaildate data
pydentic_call = User(**input_data) #here we spread or break or unpack the dict using **.

print(pydentic_call)