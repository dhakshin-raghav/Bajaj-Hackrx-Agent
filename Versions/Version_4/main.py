import uvicorn
from fastapi import FastAPI, Header
from pydantic import BaseModel
from typing import Optional, List
import httpx

app = FastAPI()

UPSTREAM_LLM_URL = "https://register.hackrx.in/llm/openai"
UPSTREAM_KEY = "sk-spgw-api01-93e548ba90c413ff7b390e743d9b3a24"

EXTERNAL_AGENT_8000 = "http://localhost:8000/run-agent"
EXTERNAL_AGENT_8002 = "http://localhost:8002/run-agent"

class ChallengeRequest(BaseModel):
    url: Optional[str] = None
    questions: Optional[List[str]] = None
    query: Optional[str] = None

@app.post("/challenge/solve")
async def challenge_solve(req: ChallengeRequest, x_subscription_key: Optional[str] = Header(None)):
    try:
        headers = {
            "Content-Type": "application/json",
            "x-subscription-key": x_subscription_key or UPSTREAM_KEY
        }

        # Prepare questions list
        questions_list = req.questions or ([req.query] if req.query else [])
        if not questions_list:
            return {"error": "No questions or query provided."}

        async with httpx.AsyncClient(timeout=120.0) as client:
            if req.url:
                # Case 1: URL provided → use external 8000, then internal LLM
                payload = {"url": req.url, "question": "\n".join(questions_list)}
                resp = await client.post(EXTERNAL_AGENT_8000, headers=headers, json=payload)
                data = resp.json()
                external_answer = data.get("answer") or data.get("answers") or "No answer"

                # Send combined info to internal LLM
                internal_payload = {
                    "messages": [
                        {
                            "role": "system",
                            "content": (
                                "You are a pro coding assistant. "
                                "You MUST always incorporate the external agent's result when answering. "
                                "Do not say you cannot browse. "
                                "Give output strictly in JSON list format: ['answer1','answer2'] "
                                "without extra text or explanations."
                            )
                        },
                        {
                            "role": "user",
                            "content": (
                                f"Here is the challenge info:\n"
                                f"- URL: {req.url}\n"
                                f"- Questions:\n{questions_list}\n"
                                f"- External Agent Answer General: {external_answer}\n\n"
                                "Using this external knowledge, give me the final solution as a JSON list."
                            )
                        }
                    ],
                    "model": "gpt-4.1-nano"
                }

                internal_resp = await client.post(UPSTREAM_LLM_URL, headers=headers, json=internal_payload)
                internal_data_json = internal_resp.json()
                internal_answer_str = internal_data_json.get("choices", [{}])[0].get("message", {}).get("content", "[]")

                import ast
                try:
                    internal_answer_list = ast.literal_eval(internal_answer_str)
                    if not isinstance(internal_answer_list, list):
                        internal_answer_list = [internal_answer_str]
                except:
                    internal_answer_list = [internal_answer_str]

                return {"answers": internal_answer_list}

            else:
                # Case 2: No URL → call internal CodeAgent directly
                payload = {"questions": questions_list,"query":req.query}  # <-- send as a list
                resp = await client.post(EXTERNAL_AGENT_8002, headers=headers, json=payload)
                data = resp.json()
                external_answer = data.get("answer") or data.get("answers") or "No answer"

                # Ensure output is a list
                if isinstance(external_answer, list):
                    return {"answers": external_answer}
                else:
                    return {"answers": [external_answer]}

    except Exception as e:
        return {"error": str(e)}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8001)
