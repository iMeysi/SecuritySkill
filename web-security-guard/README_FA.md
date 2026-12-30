# بسته جامع اسکیل امنیتی وب (`web-security-guard`)

این بسته نتیجه تلفیق بهترین الگوها از اکوسیستم اسکیل‌های امنیتی ۲۰۲۶ (`semgrep/skills`، `agamm/claude-code-owasp`، `NoorQureshi/security-skills`، `addyosmani/agent-skills`، `anthropics/security-guidance`، `trailofbits/skills` و `getsentry/skills`) به‌علاوه قواعد اختصاصی **PHP خالص، SQLite، JavaScript خالص و هاست cPanel/Apache** است و برای جلوگیری از نادیده گرفته شدن اسکیل توسط ایجنت، در قالب **معماری ۴ لایه** طراحی شده است.

## محتویات بسته

| مسیر | نقش در معماری ۴ لایه |
| :--- | :--- |
| `CLAUDE.md` و `AGENTS.md` | **لایه ۱ (همیشه-فعال):** سیاست فشرده زیر ۲۰۰ کلمه که در هر نوبت داخل کانتکست ایجنت می‌ماند تا نرخ فراموشی به صفر برسد. |
| `.claude/rules/*.md` | **لایه ۱ (مسیرمحور):** قواعد دقیق PHP/cPanel و JS/DOM که خودکار هنگام ویرایش `.php`، `.js`، `.html` و `.htaccess` بارگذاری می‌شوند. |
| `.claude/hooks/` و `.claude/settings.json` | **لایه ۲ و ۳ (اجبار قطعی با کد خروج `2`):** مسدودسازی ویرایش فایل واقعی اسرار (`config.php`، `.env`) پیش از اجرا و اسکن خودکار پس از هر ویرایش (هم با اسکنر پایتونی بدون وابستگی، هم با `php -l` و `semgrep` در صورت نصب). |
| `.claude/skills/web-security-guard/` | **لایه ۴ (اسکیل جامع + ۶ فایل مرجع):** OWASP Top 10:2025، ASVS 5.0، تله‌های PHP، امنیت DOM، سخت‌سازی cPanel، ممیزی پیش از انتشار و جدول ضدبهانه‌تراشی (Anti-Rationalization). |
| `.cursor/` و `.github/instructions/` | فایل‌های آماده سازگاری مستقیم با **Cursor** و **GitHub Copilot**. |
| `templates/.htaccess.hardened.sample` | الگوی آماده و امن `.htaccess` برای قرار دادن در `public_html/reels/.htaccess` روی cPanel. |

---

## راهنمای نصب سریع (کمتر از ۲ دقیقه)

### ۱. در Claude Code (پیشنهادی — پشتیبانی کامل از هر ۴ لایه)
محتویات پوشه `web-security-guard/` را در ریشه پروژه خود کپی کنید و اسکریپت‌های هوک را اجرایی کنید:

```bash
cp -r web-security-guard/.claude web-security-guard/CLAUDE.md web-security-guard/AGENTS.md ./
chmod +x .claude/hooks/protect-secrets.sh .claude/hooks/post-edit-security.sh .claude/hooks/post-edit-security.py
```

* **در ویندوز (بدون WSL):** در فایل `.claude/settings.json` دستور هوک `PostToolUse` را به شکل زیر تغییر دهید تا مستقیم با پایتون اجرا شود:
  `"command": "python \"%CLAUDE_PROJECT_DIR%/.claude/hooks/post-edit-security.py\""`
* **بررسی فعال بودن هوک‌ها:** داخل Claude Code دستور `/hooks` را بزنید.
* **(اختیاری اما عالی):** اگر `semgrep` و `php` روی سیستم شما نصب باشند، هوک `post-edit-security.sh` به‌طور خودکار هر دو را بعد از هر ویرایش اجرا می‌کند؛ اگر نصب نباشند نیز اسکنر داخلی `post-edit-security.py` بدون هیچ وابستگی خارجی خطاهای بحرانی PHP، JS و `.htaccess` را شکار می‌کند.

### ۲. در Cursor
پوشه‌های `.cursor/`، `.claude/hooks/post-edit-security.py`، `.claude/skills/web-security-guard/` و فایل `AGENTS.md` را در ریشه پروژه کپی کنید (اگر Cursor اسکیل را از `.cursor/skills/` می‌خواند، پوشه `web-security-guard` را در `.cursor/skills/` نیز کپی کنید).

### ۳. در OpenAI Codex یا سایر ایجنت‌های مبتنی بر `SKILL.md` / `AGENTS.md`
فایل `AGENTS.md` را در ریشه پروژه و پوشه `web-security-guard/` (دارای `SKILL.md` و `references/`) را در مسیر اسکیل‌های ایجنت خود قرار دهید.

### ۴. در GitHub Copilot (VS Code)
پوشه `.github/instructions/` را در ریشه پروژه کپی کنید تا فایل `security-and-owasp.instructions.md` به‌طور خودکار روی همه فایل‌های `.php`، `.js`، `.html` و `.htaccess` اعمال شود.

---

## دستور پیشنهادی برای ممیزی اولیه پروژه

پس از نصب، کافی است یک بار به ایجنت خود بگویید:

> «با استفاده از اسکیل `web-security-guard` کل پروژه را ممیزی امنیتی کن، باگ‌های ساختاری و امنیتی موجود در `index.php`، `api.php`، `app.js` و `config.sample.php` را اصلاح کن و فایل `.htaccess` امن را بر اساس `templates/.htaccess.hardened.sample` آماده کن.»
