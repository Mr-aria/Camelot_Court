import io

p = "bot.py"
s = io.open(p, encoding="utf-8").read()
if "_is_transient_error" in s:
    print("already patched")
    raise SystemExit(0)

old_imp = "from telegram.error import BadRequest, TelegramError"
new_imp = "from telegram.error import BadRequest, NetworkError, RetryAfter, TelegramError, TimedOut"
assert old_imp in s
s = s.replace(old_imp, new_imp)

old = 'async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE) -> None:\n    logger.exception("Unhandled exception: %s", context.error)'
new = '''def _is_transient_error(err: BaseException) -> bool:
    """خطاهای گذرای شبکه / محدودیت نرخ تلگرام که نباید به مالک گزارش شوند."""
    if isinstance(err, (NetworkError, TimedOut, RetryAfter)):
        return True
    return type(err).__module__.startswith("httpx")


async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE) -> None:
    if _is_transient_error(context.error):
        logger.warning("Transient network error ignored: %s", context.error)
        return
    logger.exception("Unhandled exception: %s", context.error)'''
assert old in s
s = s.replace(old, new)
io.open(p, "w", encoding="utf-8").write(s)
print("patched")
