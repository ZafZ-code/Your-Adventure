# Map the .env file into a python object for easy access
from typing import List 

# pydantic is library for advanced data and type handling  and map data into python objects 
from pydantic import field_validator
from pydantic_settings import BaseSettings 


class Settings(BaseSettings):

    # Elements found in .env file 

    API_PREFIX: str = "/api"
    DEBUG: bool = False

    DATABASE_URL:str

    ALLOWED_ORIGINS: str = ""

    OPENAI_API_KEY: str 


    @field_validator("ALLOWED_ORIGINS")
    # Convertt the allowed origins string into a list of strings 
    def parse_allowed_origins(cls, v:str)->List[str]:
        return v.split(",") if v else []

    # Setting the configuration so python can read our environment variables 
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = True

settings = Settings()