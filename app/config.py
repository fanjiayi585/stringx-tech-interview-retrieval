from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    llm_base_url: str = Field()
    llm_api_key: str = Field()
    llm_model: str = Field()
    embedding_base_url: str = Field()
    embedding_api_key: str = Field()
    embedding_model: str = Field()
    rerank_base_url: str = Field()
    rerank_api_key: str = Field()
    rerank_model: str = Field()
    retrieval_candidate_k: int = Field()
    retrieval_final_k: int = Field()


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
