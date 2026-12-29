import io

p = "bot.py"
s = io.open(p, encoding="utf-8").read()
changed = False

old_imp = "from telegram.error import BadRequest, NetworkError, RetryAfter, TelegramError, TimedOut"
new_imp = "from telegram.error import BadRequest, Conflict, NetworkError, RetryAfter, TelegramError, TimedOut"
if old_imp in s:
    s = s.replace(old_imp, new_imp)
    changed = True

old = "isinstance(err, (NetworkError, TimedOut, RetryAfter))"
new = "isinstance(err, (NetworkError, TimedOut, RetryAfter, Conflict))"
if old in s:
    s = s.replace(old, new)
    changed = True

if changed:
    io.open(p, "w", encoding="utf-8").write(s)
    print("patched")
else:
    print("nothing to change")
