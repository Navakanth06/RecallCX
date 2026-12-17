
from functools import lru_cache
from hindsight_client import Hindsight
from backend import config


class HindsightService:
    def __init__(self):
        config.validate_hindsight()

        self.client = Hindsight(
            base_url=config.HINDSIGHT_BASE_URL,
            api_key=config.HINDSIGHT_API_KEY,
            timeout=45.0,
        )

        # Use the existing memory bank from Hindsight.
        self.bank_id = config.HINDSIGHT_BANK_PREFIX

    async def retain(
        self,
        customer_id: str,
        content: str,
        context: str = "RecallCX customer support interaction",
    ):
        await self.client.aretain(
            bank_id=self.bank_id,
            content=f"Customer ID: {customer_id}. {content}",
            context=context,
        )

    async def recall(self, customer_id: str, query: str) -> list[str]:
        result = await self.client.arecall(
            bank_id=self.bank_id,
            query=f"Customer ID: {customer_id}. {query}",
            max_tokens=2500,
            budget="mid",
        )

        return [
            item.text
            for item in (result.results or [])
            if getattr(item, "text", None)
        ]

    async def reflect(self, customer_id: str, query: str) -> str:
        result = await self.client.areflect(
            bank_id=self.bank_id,
            query=f"Customer ID: {customer_id}. {query}",
            budget="mid",
        )

        return getattr(result, "text", "") or ""

    async def close(self):
        await self.client.aclose()


@lru_cache(maxsize=1)
def get_hindsight_service():
    return HindsightService()
