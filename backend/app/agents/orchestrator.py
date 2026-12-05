import json
from datetime import date

from psycopg import Connection

from app.ai.factory import get_ai_provider
from app.agents.prompts import AGENT_SYSTEM_PROMPT
from app.agents.tools.tools import investigate_spending

def run_investigation(
        connection : Connection,
        user_id : str,
        previous_month : date,
        current_month : date,
        question : str
) -> str:
    evidence = investigate_spending(
        connection=connection,
        user_id=user_id,
        current_month=current_month,
    )
    evidence_json = json.dumps(
        evidence,
        indent=2,
        default=str
    )

    user_prompt = f"""
    The user asked: 
    {question}

    The investigation covers:
    Previous month: {previous_month}
    Current month: {current_month}

    Here is the financial evidence retrieved from the database:

    {evidence_json}

    Analyze this evidence and answer the user's question.
    Explain the most important spending changes.
    Support your conclusions with the supplied figures.

    """

    provider = get_ai_provider()
    answer = provider.generate(
        system_prompt=AGENT_SYSTEM_PROMPT,
        user_prompt=user_prompt
    )

    return answer
