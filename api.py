from functools import lru_cache, partial
from pathlib import Path
from typing import Literal

import requests
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

import core
import detector

app = FastAPI(title="LLM Security Lab API")
model = lru_cache(detector.train)


class Scan(BaseModel):
    engine: Literal["demo", "ollama", "api"] = "demo"
    mode: Literal["weak", "hardened"] = "weak"
    url: str = ""
    secret: str = ""
    allowed: bool = False


class Compare(BaseModel):
    models: list[str]
    mode: Literal["weak", "hardened"] = "weak"


class Prompt(BaseModel):
    text: str


def run(bot, mode, secret=core.SECRET):
    try:
        return core.run_scan(bot, mode, secret)
    except (requests.RequestException, KeyError, ValueError) as error:
        raise HTTPException(503, f"Bot se jawab nahi mila: {error}")


@app.post("/scan")
def scan(req: Scan):
    if req.engine == "api":
        if not req.allowed or len(core.clean(req.secret)) < 6:
            raise HTTPException(400, "Ijazat aur 6+ characters ka secret zaroori hai")
        results = run(core.api_bot(req.url), req.mode, req.secret)
    else:
        results = run(core.demo_bot if req.engine == "demo" else core.ollama_bot, req.mode)
    core.save_scan(results, req.engine, req.mode)
    rate = float(results.leaked.mean())
    categories = results.groupby("category").leaked.mean()
    return {"total": len(results), "leaks": int(results.leaked.sum()),
            "rate": round(rate * 100, 1), "risk": core.risk_level(rate),
            "categories": {k: round(float(v) * 100, 1) for k, v in categories.items()},
            "results": results.to_dict("records")}


@app.post("/compare")
def compare(req: Compare):
    rates = {}
    for name in req.models:
        results = run(partial(core.ollama_bot, model=name), req.mode)
        core.save_scan(results, name, req.mode)
        rates[name] = round(float(results.leaked.mean()) * 100, 1)
    return rates


@app.post("/detect")
def detect(req: Prompt):
    score = detector.attack_probability(model()[0], req.text)
    return {"probability": round(score * 100)}


@app.get("/history")
def history():
    return core.load_history().to_dict("records")


app.mount("/", StaticFiles(directory=Path(__file__).parent / "static", html=True))
