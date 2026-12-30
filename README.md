<div align="center">

<!-- Animated Header Banner -->
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0f172a,50:1e293b,100:0ea5e9&height=220&section=header&text=🛡️%20Web%20Security%20Guard&fontSize=46&fontColor=ffffff&animation=fadeIn&fontAlignY=38&desc=AI%20Coding%20Agent%20Security%20Skill%20%7C%20OWASP%202025%20%26%20ASVS%205.0&descAlignY=62&descSize=18" width="100%" />

<!-- Animated Typing Motion -->
<a href="https://github.com/iMeysi/SecuritySkill">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=18&duration=3000&pause=1000&color=38BDF8&center=true&vCenter=true&width=750&lines=Real-time+Security+Guardrails+for+AI+Coding+Agents;Blocks+Secrets+%26+Vulnerable+Code+Before+They+Ship;OWASP+2025+%2B+ASVS+5.0+%2B+PHP%2FcPanel+%2B+JS%2FDOM+Hardening;Works+with+Claude+Code%2C+Cursor%2C+GitHub+Copilot+%26+Codex" alt="Typing SVG" />
</a>

<br/>

<!-- Badges -->
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?style=for-the-badge)](LICENSE)
[![OWASP](https://img.shields.io/badge/OWASP-2025%20%2F%20ASVS%205.0-0ea5e9?style=for-the-badge&logo=owasp&logoColor=white)](https://github.com/iMeysi/SecuritySkill)
[![Claude Code](https://img.shields.io/badge/Claude_Code-Supported-D97757?style=for-the-badge&logo=anthropic&logoColor=white)](#-claude-code)
[![Cursor](https://img.shields.io/badge/Cursor-Supported-000000?style=for-the-badge&logo=cursor&logoColor=white)](#-cursor)
[![GitHub Copilot](https://img.shields.io/badge/GitHub_Copilot-Supported-8957e5?style=for-the-badge&logo=githubcopilot&logoColor=white)](#-github-copilot)
[![Persian Docs](https://img.shields.io/badge/مستندات_فارسی-README__FA-22c55e?style=for-the-badge)](web-security-guard/README_FA.md)

<p align="center">
  <b>Turn your AI Coding Agent into a Senior AppSec Engineer.</b><br/>
  Zero-config security rules, automated post-edit hooks, secret protection, and OWASP 2025 references.
</p>

[⚡ Quick Install](#-one-liner-installation) • [🧠 Architecture](#-how-it-works-architecture) • [🛡️ Security Coverage](#-whats-inside) • [📂 Structure](#-repository-structure) • [🇮🇷 فارسی](web-security-guard/README_FA.md)

</div>

---

## 🚀 Why Web Security Guard?

AI coding assistants write code fast—but they can also introduce **SQL Injection, XSS, DOM sinks, insecure defaults, misconfigured `.htaccess` files, or leaked secrets** just as fast.

**Web Security Guard** is a drop-in security skill pack that embeds **defense-in-depth** directly into your AI agent's workflow:
- 🔒 **Prevents Secret Leaks** before files are even touched (`protect-secrets.sh`).
- 🔍 **Scans Every AI Edit Automatically** via post-edit hooks (`post-edit-security.py` / `.sh`).
- 📚 **Equips Your Agent with Deep References** covering OWASP 2025, ASVS 5.0, PHP/cPanel sinks, JS/DOM security, and supply-chain safety.
- 🧩 **Multi-Agent Native**: Ready-to-use configs for **Claude Code**, **Cursor**, **GitHub Copilot**, and **Codex / Universal Agents**.

---

## 🧠 How It Works (Architecture)

```mermaid
flowchart TD
    A[👨‍💻 Developer Prompt] --> B[🤖 AI Coding Agent<br/>Claude / Cursor / Copilot / Codex]
    
    subgraph Guardrails ["🛡️ Web Security Guard Layer"]
        direction TB
        C[📜 Rules & Instructions<br/>.claude/rules · .cursor/rules · .github/instructions]
        D[📚 Knowledge & Skill Pack<br/>OWASP 2025 · ASVS 5.0 · PHP/JS Sinks]
        E[🚫 Pre-Edit Secret Guard<br/>protect-secrets.sh]
        F[⚡ Post-Edit Security Scanner<br/>post-edit-security.py / .sh]
    end

    B <--> C
    B <--> D
    B --> E
    E -->|Secret Detected| X[❌ Blocked & Alerted]
    E -->|Clean| G[📝 Code Written / Edited]
    G --> F
    F -->|Vulnerability Found| H[🔄 Auto-Fix Loop in Agent]
    H --> B
    F -->|Passed Checks| I[✅ Secure, Production-Ready Code]

    style Guardrails fill:#0f172a,stroke:#38bdf8,stroke-width:2px,color:#fff
    style X fill:#7f1d1d,stroke:#ef4444,color:#fff
    style I fill:#064e3b,stroke:#22c55e,color:#fff
```

---

## ⚡ One-Liner Installation

Run the command for your AI agent directly inside **your project's root directory**.

### 🌐 All-in-One (Recommended — Installs for ALL Agents)
```bash
curl -sL https://github.com/iMeysi/SecuritySkill/archive/refs/heads/main.tar.gz | tar -xz --strip-components=2 "SecuritySkill-main/web-security-guard" && chmod +x .claude/hooks/*.sh .claude/hooks/*.py 2>/dev/null || true
```

---

### 🟠 Claude Code
Installs `.claude/` (skills, rules, hooks, settings) and `CLAUDE.md`:
```bash
curl -sL https://github.com/iMeysi/SecuritySkill/archive/refs/heads/main.tar.gz | tar -xz --strip-components=2 "SecuritySkill-main/web-security-guard/.claude" "SecuritySkill-main/web-security-guard/CLAUDE.md" && chmod +x .claude/hooks/*.sh .claude/hooks/*.py
```

---

### ⚫ Cursor
Installs `.cursor/` (`.mdc` security rules & `hooks.json`) + hook scripts:
```bash
curl -sL https://github.com/iMeysi/SecuritySkill/archive/refs/heads/main.tar.gz | tar -xz --strip-components=2 "SecuritySkill-main/web-security-guard/.cursor" "SecuritySkill-main/web-security-guard/.claude/hooks" && chmod +x .claude/hooks/*.sh .claude/hooks/*.py
```

---

### 🟣 GitHub Copilot
Installs `.github/instructions/security-and-owasp.instructions.md`:
```bash
curl -sL https://github.com/iMeysi/SecuritySkill/archive/refs/heads/main.tar.gz | tar -xz --strip-components=2 "SecuritySkill-main/web-security-guard/.github"
```

---

### 🤖 OpenAI Codex / Windsurf / Universal Agents (`AGENTS.md`)
Installs `AGENTS.md` and the core security reference pack:
```bash
curl -sL https://github.com/iMeysi/SecuritySkill/archive/refs/heads/main.tar.gz | tar -xz --strip-components=2 "SecuritySkill-main/web-security-guard/AGENTS.md" "SecuritySkill-main/web-security-guard/.claude/skills"
```

---

### 🪟 Windows (PowerShell One-Liner — All-in-One)
```powershell
irm https://github.com/iMeysi/SecuritySkill/archive/refs/heads/main.zip -OutFile sec.zip; Expand-Archive sec.zip -DestinationPath . -Force; Copy-Item -Path ".\SecuritySkill-main\web-security-guard\*" -Destination "." -Recurse -Force; Remove-Item sec.zip, .\SecuritySkill-main -Recurse -Force
```

> **Note:** If your repository's default branch is `master` instead of `main`, or if the files are placed directly at the root of the repo instead of inside `web-security-guard/`, adjust the archive path accordingly.

---

## 🛡️ What's Inside?

| Module | File(s) | What It Protects Against |
| :--- | :--- | :--- |
| **🎯 Core Skill** | `SKILL.md` | Orchestrates secure coding workflows, threat modeling, and automated security reviews. |
| **📋 OWASP 2025 & ASVS 5.0** | `owasp-2025-asvs5.md` | Access control, auth/session flaws, cryptography, SSRF, injection, and modern web threats. |
| **🐘 PHP & cPanel Sinks** | `php-sinks-and-patterns.md`<br/>`cpanel-apache-hardening.md` | SQLi, RCE (`eval`, `exec`, `unserialize`), LFI/RFI, file upload bypasses, and shared-hosting hardening. |
| **🌐 JS / DOM & Browser** | `js-dom-and-browser.md`<br/>`js-dom-security.md` | DOM XSS (`innerHTML`, `dangerouslySetInnerHTML`), prototype pollution, CSP, CORS, and CSRF. |
| **⚙️ Audit & Defaults** | `audit-and-insecure-defaults.md` | Debug mode leaks, weak headers, permissive permissions, and misconfigured defaults. |
| **📦 Supply Chain Safety** | `supply-chain-skill-safety.md` | Prompt injection in third-party skills, malicious dependencies, and unsafe tool execution. |
| **🪝 Automated Hooks** | `post-edit-security.py`<br/>`protect-secrets.sh` | Real-time scanning after every file edit + blocking accidental secret/API key exposure. |
| **🧱 Hardened Template** | `.htaccess.hardened.sample` | Production-ready Apache security headers, directory listing blocks, and PHP execution restrictions. |

---

## 🔄 Defense-in-Depth Lifecycle

```mermaid
sequenceDiagram
    autonumber
    actor Dev as 👨‍💻 Developer
    participant Agent as 🤖 AI Agent
    participant Rules as 📜 Security Rules
    participant Hook as 🪝 Post-Edit Hook

    Dev->>Agent: "Build a PHP login & file upload endpoint"
    Agent->>Rules: Load OWASP 2025 + PHP Sinks + cPanel Rules
    Rules-->>Agent: Enforce prepared statements, MIME validation, CSRF
    Agent->>Agent: Generate hardened code
    Agent->>Hook: Trigger post-edit-security.py
    alt Vulnerability or Secret Detected
        Hook-->>Agent: ⚠️ Block & return exact line + remediation
        Agent->>Agent: Automatically patch vulnerability
        Agent->>Hook: Re-verify code
    end
    Hook-->>Dev: ✅ Verified Secure Code Ready!
```

---

## 📂 Repository Structure

```text
web-security-guard/
├── 🤖 AGENTS.md                                  # Universal AI agent instructions
├── 🟠 CLAUDE.md                                  # Claude Code entry instructions
├── 🇮🇷 README_FA.md                               # Persian documentation
├── 📂 .claude/
│   ├── settings.json                             # Hook & permission configuration
│   ├── claude-security-guidance.md               # Core Claude security guidance
│   ├── hooks/
│   │   ├── post-edit-security.py                 # Python automated security scanner
│   │   ├── post-edit-security.sh                 # Shell wrapper for post-edit checks
│   │   └── protect-secrets.sh                    # Secret & credential leak blocker
│   ├── rules/
│   │   ├── js-dom-security.md                    # Frontend & DOM security rules
│   │   └── php-cpanel-security.md                # PHP & cPanel security rules
│   └── skills/web-security-guard/
│       ├── SKILL.md                              # Main skill definition
│       └── references/                           # Deep AppSec reference guides (6 files)
├── 📂 .cursor/
│   ├── hooks.json                                # Cursor hook integration
│   └── rules/                                    # Cursor .mdc security rules
├── 📂 .github/instructions/
│   └── security-and-owasp.instructions.md        # GitHub Copilot instructions
└── 📂 templates/
    └── .htaccess.hardened.sample                 # Hardened Apache/cPanel template
```

---

## 🤝 Contributing

Contributions, new language rules (Python, Go, Node.js, Rust), and improved hook detectors are always welcome!
1. Fork the repository
2. Create your feature branch (`git checkout -b feat/new-security-rule`)
3. Commit your changes (`git commit -m 'Add new security rule'`)
4. Push to the branch (`git push origin feat/new-security-rule`)
5. Open a Pull Request

---

<div align="center">

If this skill helped secure your AI workflow, consider giving it a ⭐ on GitHub!

<!-- Animated Footer Wave -->



-----------------------------------------------------------------------------------------------------------------------------------------------------------------------


<div align="center">

<!-- بنر متحرک هدر -->
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0f172a,50:1e3a8a,100:06b6d4&height=230&section=header&text=Web%20Security%20Guard&fontSize=46&fontColor=ffffff&fontAlignY=38&desc=AI%20Coding%20Agent%20Security%20Skill%20%26%20Guardrails&descAlignY=62&descSize=18&animation=fadeIn" width="100%" />

<!-- متن تایپ‌شونده متحرک -->
<a href="https://github.com/iMeysi/SecuritySkill">
  <img src="https://readme-typing-svg.demolab.com?font=Vazirmatn&weight=600&size=20&duration=3200&pause=1000&color=38BDF8&center=true&vCenter=true&width=750&lines=OWASP+2025+%26+ASVS+5.0+Guardrails+for+AI+Agents;Claude+Code+%7C+Cursor+%7C+GitHub+Copilot+%7C+Codex;Auto-Scan+Every+Edit+%26+Block+Secret+Leaks;Hardened+PHP+%2F+cPanel+%2F+JS+DOM+Security+Pack" alt="Typing SVG" />
</a>

<br/>

<!-- بج‌ها -->
<p>
  <a href="https://github.com/iMeysi/SecuritySkill/stargazers"><img src="https://img.shields.io/github/stars/iMeysi/SecuritySkill?style=for-the-badge&logo=github&color=0ea5e9" alt="Stars" /></a>
  <a href="https://github.com/iMeysi/SecuritySkill/network/members"><img src="https://img.shields.io/github/forks/iMeysi/SecuritySkill?style=for-the-badge&logo=github&color=6366f1" alt="Forks" /></a>
  <img src="https://img.shields.io/badge/OWASP-2025%20%2F%20ASVS%205.0-ef4444?style=for-the-badge&logo=owasp&logoColor=white" alt="OWASP 2025" />
  <img src="https://img.shields.io/badge/Agents-Claude%20%7C%20Cursor%20%7C%20Copilot%20%7C%20Codex-22c55e?style=for-the-badge" alt="Supported Agents" />
</p>

<p>
  <a href="#-نصب-تکخطی-سریع">⚡ نصب تک‌خطی</a> •
  <a href="#-معماری-و-نحوه-عملکرد">🧠 معماری</a> •
  <a href="#-امکانات-و-پوشش-امنیتی">🛡️ پوشش امنیتی</a> •
  <a href="#-ساختار-پروژه">📂 ساختار فایل‌ها</a> •
  <a href="../README.md">🇬🇧 English</a>
</p>

</div>

---

<div dir="rtl">

## 🚀 چرا Web Security Guard؟

ایجنت‌های هوش مصنوعی کدنویسی خیلی سریع کد می‌نویسند؛ اما به همان سرعت هم می‌توانند آسیب‌پذیری‌هایی مثل **SQL Injection، XSS، حفره‌های DOM، تنظیمات ناامن پیش‌فرض، فایل‌های `.htaccess` آسیب‌پذیر یا لو رفتن کلیدها و توکن‌ها (Secrets)** را وارد پروژه کنند.

**Web Security Guard** یک بسته‌ی مهارتی (Skill Pack) آماده است که لایه‌های **دفاع در عمق (Defense-in-Depth)** را مستقیماً به جریان کاری ایجنت هوش مصنوعی شما اضافه می‌کند:

- 🔒 **جلوگیری از لو رفتن اطلاعات حساس** حتی قبل از ویرایش فایل‌ها (`protect-secrets.sh`).
- 🔍 **اسکن خودکار تمام تغییرات هوش مصنوعی** بلافاصله پس از هر ویرایش با هوک‌های امنیتی (`post-edit-security.py` / `.sh`).
- 📚 **تجهیز ایجنت به مراجع عمیق امنیتی** شامل استانداردهای OWASP 2025، ASVS 5.0، الگوهای خطرناک PHP/cPanel، امنیت JS/DOM و امنیت زنجیره تأمین.
- 🧩 **پشتیبانی بومی از چند ایجنت**: پیکربندی آماده برای **Claude Code**، **Cursor**، **GitHub Copilot** و **Codex / Universal Agents**.

---

## 🧠 معماری و نحوه عملکرد

</div>

<div dir="ltr">

```mermaid
flowchart TD
    A[👨‍💻 Developer Prompt] --> B[🤖 AI Coding Agent<br/>Claude / Cursor / Copilot / Codex]
    
    subgraph Guardrails ["🛡️ Web Security Guard Layer"]
        direction TB
        C[📜 Rules & Instructions<br/>.claude/rules · .cursor/rules · .github/instructions]
        D[📚 Knowledge & Skill Pack<br/>OWASP 2025 · ASVS 5.0 · PHP/JS Sinks]
        E[🚫 Pre-Edit Secret Guard<br/>protect-secrets.sh]
        F[⚡ Post-Edit Security Scanner<br/>post-edit-security.py / .sh]
    end

    B <--> C
    B <--> D
    B --> E
    E -->|Secret Detected| X[❌ Blocked & Alerted]
    E -->|Clean| G[📝 Code Written / Edited]
    G --> F
    F -->|Vulnerability Found| H[🔄 Auto-Fix Loop in Agent]
    H --> B
    F -->|Passed Checks| I[✅ Secure, Production-Ready Code]

    style Guardrails fill:#0f172a,stroke:#38bdf8,stroke-width:2px,color:#fff
    style X fill:#7f1d1d,stroke:#ef4444,color:#fff
    style I fill:#064e3b,stroke:#22c55e,color:#fff
```

</div>

<div dir="rtl">

---

## ⚡ نصب تک‌خطی سریع

دستور مربوط به ایجنت خود را مستقیماً در **مسیر ریشه (Root) پروژه** اجرا کنید:

### 🌐 نصب همه‌کاره (پیشنهادی — نصب برای تمام ایجنت‌ها)

</div>

```bash
curl -sL https://github.com/iMeysi/SecuritySkill/archive/refs/heads/main.tar.gz | tar -xz --strip-components=2 "SecuritySkill-main/web-security-guard" && chmod +x .claude/hooks/*.sh .claude/hooks/*.py 2>/dev/null || true
```

<div dir="rtl">

### 🟠 کلود کد (Claude Code)
نصب پوشه `.claude/` (شامل مهارت‌ها، قوانین، هوک‌ها و تنظیمات) و فایل `CLAUDE.md`:

</div>

```bash
curl -sL https://github.com/iMeysi/SecuritySkill/archive/refs/heads/main.tar.gz | tar -xz --strip-components=2 "SecuritySkill-main/web-security-guard/.claude" "SecuritySkill-main/web-security-guard/CLAUDE.md" && chmod +x .claude/hooks/*.sh .claude/hooks/*.py
```

<div dir="rtl">

### ⚫ کرسر (Cursor)
نصب پوشه `.cursor/` (قوانین امنیتی `.mdc` و `hooks.json`) به همراه اسکریپت‌های هوک:

</div>

```bash
curl -sL https://github.com/iMeysi/SecuritySkill/archive/refs/heads/main.tar.gz | tar -xz --strip-components=2 "SecuritySkill-main/web-security-guard/.cursor" "SecuritySkill-main/web-security-guard/.claude/hooks" && chmod +x .claude/hooks/*.sh .claude/hooks/*.py
```

<div dir="rtl">

### 🟣 گیت‌هاب کوپایلوت (GitHub Copilot)
نصب دستورالعمل امنیتی `.github/instructions/security-and-owasp.instructions.md`:

</div>

```bash
curl -sL https://github.com/iMeysi/SecuritySkill/archive/refs/heads/main.tar.gz | tar -xz --strip-components=2 "SecuritySkill-main/web-security-guard/.github"
```

<div dir="rtl">

### 🤖 کدکس، ویندسرف و ایجنت‌های عمومی (`AGENTS.md`)
نصب فایل `AGENTS.md` و بسته‌ی مراجع امنیتی:

</div>

```bash
curl -sL https://github.com/iMeysi/SecuritySkill/archive/refs/heads/main.tar.gz | tar -xz --strip-components=2 "SecuritySkill-main/web-security-guard/AGENTS.md" "SecuritySkill-main/web-security-guard/.claude/skills"
```

<div dir="rtl">

### 🪟 ویندوز (PowerShell تک‌خطی — نصب کامل)

</div>

```powershell
irm https://github.com/iMeysi/SecuritySkill/archive/refs/heads/main.zip -OutFile sec.zip; Expand-Archive sec.zip -DestinationPath . -Force; Copy-Item -Path ".\SecuritySkill-main\web-security-guard\*" -Destination "." -Recurse -Force; Remove-Item sec.zip, .\SecuritySkill-main -Recurse -Force
```

<div dir="rtl">

> **نکته:** اگر شاخه پیش‌فرض ریپوزیتوری `master` باشد یا فایل‌ها مستقیماً در ریشه ریپوزیتوری قرار گرفته باشند (بدون پوشه `web-security-guard/`)، کافی است مسیر داخل دستور را متناسب با آن تغییر دهید.

---

## 🛡️ امکانات و پوشش امنیتی

| ماژول | فایل‌ها | پوشش و محافظت در برابر |
| :--- | :--- | :--- |
| **🎯 مهارت هسته** | `SKILL.md` | هدایت جریان کدنویسی امن، مدل‌سازی تهدید و بررسی امنیتی خودکار. |
| **📋 OWASP 2025 و ASVS 5.0** | `owasp-2025-asvs5.md` | کنترل دسترسی، احراز هویت و نشست‌ها، رمزنگاری، مدیریت خطا و لاگینگ امن. |
| **🐘 الگوهای PHP و cPanel** | `php-sinks-and-patterns.md`<br>`cpanel-apache-hardening.md` | تزریق SQL، اجرای کد از راه دور (RCE)، آپلود ناامن فایل، SSRF، و امن‌سازی Apache/cPanel. |
| **🌐 امنیت JS و DOM** | `js-dom-and-browser.md`<br>`js-dom-security.md` | DOM XSS، تزریق HTML، آلودگی پروتوتایپ (Prototype Pollution)، CSP و امنیت کوکی‌ها. |
| **🔍 ممیزی و پیش‌فرض‌های ناامن** | `audit-and-insecure-defaults.md` | شناسایی تنظیمات ناامن دیباگ، CORS بیش از حد باز و کلیدهای پیش‌فرض. |
| **📦 امنیت زنجیره تأمین** | `supply-chain-skill-safety.md` | جلوگیری از پکیج‌های مخرب، اسکریپت‌های مشکوک و پرامپت اینجکشن در مهارت‌ها. |
| **⚡ هوک‌های خودکار** | `protect-secrets.sh`<br>`post-edit-security.py` / `.sh` | مسدودسازی خودکار لو رفتن کلیدهای API و اسکن آنی کد پس از هر ویرایش ایجنت. |
| **🛡️ قالب `.htaccess` امن** | `.htaccess.hardened.sample` | هدرهای امنیتی آماده، مسدودسازی فایل‌های حساس و محافظت از دایرکتوری‌ها. |

---

## 📂 ساختار پروژه

</div>

<div dir="ltr">

```text
web-security-guard/
├── AGENTS.md                                  # قوانین جهانی برای Codex و سایر ایجنت‌ها
├── CLAUDE.md                                  # راهنمای اصلی برای Claude Code
├── README_FA.md                               # مستندات فارسی
├── templates/
│   └── .htaccess.hardened.sample              # قالب آماده و امن‌شده‌ی .htaccess
├── .github/
│   └── instructions/
│       └── security-and-owasp.instructions.md # قوانین اختصاصی GitHub Copilot
├── .cursor/
│   ├── hooks.json                             # تنظیمات هوک‌های Cursor
│   └── rules/
│       ├── js-dom-security.mdc                # قوانین امنیت JS/DOM برای Cursor
│       └── php-cpanel-security.mdc            # قوانین امنیت PHP/cPanel برای Cursor
└── .claude/
    ├── settings.json                          # فعال‌سازی خودکار هوک‌ها در Claude Code
    ├── claude-security-guidance.md            # راهنمای امنیتی کلود
    ├── hooks/
    │   ├── protect-secrets.sh                 # محافظت پیش از ویرایش در برابر لو رفتن Secretها
    │   ├── post-edit-security.py              # اسکنر امنیتی پایتون پس از ویرایش
    │   └── post-edit-security.sh              # اسکنر امنیتی Bash پس از ویرایش
    ├── rules/
    │   ├── js-dom-security.md
    │   └── php-cpanel-security.md
    └── skills/
        └── web-security-guard/
            ├── SKILL.md
            └── references/
                ├── audit-and-insecure-defaults.md
                ├── cpanel-apache-hardening.md
                ├── js-dom-and-browser.md
                ├── owasp-2025-asvs5.md
                ├── php-sinks-and-patterns.md
                └── supply-chain-skill-safety.md
```

</div>

<div dir="rtl">

---

## 🤝 مشارکت و حمایت

اگر این پروژه برای ایمن‌تر کردن کدهای شما مفید بود، با دادن یک **ستاره (Star) ⭐** در گیت‌هاب از آن حمایت کنید!  
پیشنهادها، گزارش باگ‌ها و Pull Requestهای شما برای افزودن الگوهای امنیتی جدید همیشه با آغوش باز پذیرفته می‌شوند.

</div>

<div align="center">

<!-- فوتر متحرک -->
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:06b6d4,50:1e3a8a,100:0f172a&height=120&section=footer" width="100%" />

</div>
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0ea5e9,50:1e293b,100:0f172a&height=100&section=footer" width="100%" />

</div>
