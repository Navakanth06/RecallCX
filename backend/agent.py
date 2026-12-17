
from backend.hindsight_service import get_hindsight_service
from backend.gemini_service import GeminiService


class RecallCXAgent:
    def __init__(self):
        self.memory = get_hindsight_service()
        self.llm = GeminiService()

    async def handle_message(self, customer_id: str, message: str) -> dict:
        memories = await self.memory.recall(
            customer_id,
            query=(
                f"{message} Find previous complaints, order issues "
                "and confirmed resolutions for this customer."
            ),
        )

        reply = self.llm.reply(customer_id, message, memories)

        await self.memory.retain(
            customer_id,
            content=f"Customer message: {message}",
            context="Customer support message; outcome not established.",
        )

        await self.memory.retain(
            customer_id,
            content=f"RecallCX assistant response: {reply}",
            context="Assistant response; not proof of issue resolution.",
        )

        return {
            "customer_id": customer_id,
            "reply": reply,
            "memories_used": memories,
            "memory_status": "stored",
        }

    async def record_resolution(
        self, customer_id: str, issue_summary: str, resolution: str
    ):
        await self.memory.retain(
            customer_id,
            content=(
                f"Confirmed support resolution. Issue: {issue_summary}. "
                f"Resolution: {resolution}."
            ),
            context="Resolution explicitly confirmed by support.",
        )
