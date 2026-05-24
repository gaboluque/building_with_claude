from core.handlers import educational, funny, serious

HANDLERS = {
    "educational": educational.generate,
    "funny": funny.generate,
    "serious": serious.generate,
}
