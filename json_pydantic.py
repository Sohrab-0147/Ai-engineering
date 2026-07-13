import os 
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key=os.getenv("GROQ_API_KEY")
if not my_api_key:
  raise ValueError("APU key nhi hai bhai")
client=Groq(api_key=my_api_key)


model="llama-3.3-70b-versatile"
role="user"

#structure it 


from pydantic import BaseModel
class Ticket(BaseModel):
      name:str
      email:str
      issue:str
schema=Ticket.model_json_schema()

response_format={
    "type":"json_object"
}
system_prompt=f"""   Extract the personal information from the ticlet strictly based on this schema  and give me a json format {schema}"""

message_system={
    "role":"system",
    "content":system_prompt
    
}

text="Hello My Name is sohrab.I have an iphone which is not working .my address is delhi . my email is abc@gmail.com.my contact number is 12355"
prompt=f"""this is a customer ticket. please extract personal infromation from this.{text}
"""



message={
  "role":role,
  "content":prompt

}
messages=[message_system,message]

response=client.chat.completions.create(model=model,messages=messages,response_format=response_format)


answer=response.choices[0].message.content
print(answer)



#user -> me 
#Assistant -> llm 
#system-> this tells llm wht is the relationship between u and system...
#you defining role for the llm.

#company claude subscription:-> 

#prediction depends to temperature...

import json 
raw_json=answer
data_file=json.loads(raw_json)
ticket=Ticket(**data_file)
print(ticket.name)
print(ticket.email)
print(ticket.issue)
