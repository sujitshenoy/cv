"""Web app for the Comparison Framework Agent.

Run locally:  uvicorn app:app --reload
Env:
  ANTHROPIC_API_KEY  required for live generation (without it the app runs in demo mode)
  ACCESS_CODE        optional; if set, users must enter it to generate
"""
import json
import os
import secrets
from pathlib import Path
from typing import List

import anthropic
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from agent import Framework, build, check, to_md

D = Path(__file__).parent
EXAMPLE = json.loads((D / "examples" / "crm-example.json").read_text())

app = FastAPI(title="Comparison Framework Agent")


class Req(BaseModel):
    items: List[str] = Field(min_length=2, max_length=8)
    context: str = Field(default="", max_length=2000)
    code: str = ""


def live() -> bool:
    return bool(os.getenv("ANTHROPIC_API_KEY")) and os.getenv("DEMO") != "1"


@app.get("/")
def index():
    return FileResponse(D / "static" / "index.html")


@app.get("/api/config")
def config():
    return {"demo": not live(), "needs_code": bool(os.getenv("ACCESS_CODE"))}


@app.post("/api/framework")
def framework(r: Req):
    items = [i.strip()[:200] for i in r.items if i.strip()]
    if len(items) < 2:
        raise HTTPException(400, "Enter at least two items.")
    code = os.getenv("ACCESS_CODE")
    if code and not secrets.compare_digest(r.code, code):
        raise HTTPException(401, "Invalid access code.")
    if not live():
        f = Framework.model_validate(EXAMPLE)
        return {"demo": True, "framework": f.model_dump(), "markdown": to_md(f), "warnings": []}
    try:
        f = build(items, r.context.strip())
    except RuntimeError as e:
        raise HTTPException(422, str(e))
    except anthropic.RateLimitError:
        raise HTTPException(429, "Busy right now; try again in a minute.")
    except anthropic.APIStatusError as e:
        raise HTTPException(502, f"Model API error ({e.status_code}).")
    except anthropic.APIConnectionError:
        raise HTTPException(502, "Could not reach the model API.")
    return {"demo": False, "framework": f.model_dump(), "markdown": to_md(f), "warnings": check(f)}
