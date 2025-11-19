from pydantic_settings import BaseSettings


class Settings(BaseSettings):
      
    cohere_api_key: str
   
     
    
    class Config:
        # env_file = "../../chains_test/.env"
        env_file = "D:/VRNeXGen/resume/.env"
        extra = "ignore"
        
settings = Settings()
print("Api keys loaded successfully")