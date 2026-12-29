# 🔌 Tích hợp

Thư mục này chứa các tích hợp của The Agency và định dạng đã chuyển đổi cho những công cụ lập trình dùng agent được hỗ trợ.

## Công cụ được hỗ trợ

- **[Claude Code](#claude-code)** — agent `.md`, dùng thẳng từ kho
- **[GitHub Copilot](#github-copilot)** — agent `.md`, dùng thẳng từ kho
- **[Antigravity](#antigravity)** — mỗi agent một `SKILL.md` trong `antigravity/`
- **[Gemini CLI](#gemini-cli)** — tệp agent `.md` trong `gemini-cli/agents/`
- **[OpenCode](#opencode)** — tệp agent `.md` trong `opencode/`
- **[OpenClaw](#openclaw)** — workspace `SOUL.md` + `AGENTS.md` + `IDENTITY.md`
- **[Cursor](#cursor)** — tệp quy tắc `.mdc` trong `cursor/`
- **[Aider](#aider)** — mục lục đội hình `CONVENTIONS.md` trong `aider/`
- **[Windsurf](#windsurf)** — `.windsurfrules` trong `windsurf/`
- **[Kimi Code](#kimi-code)** — đặc tả agent YAML trong `kimi/`
- **[Qwen Code](#qwen-code)** — SubAgent `.md` theo phạm vi dự án trong `.qwen/agents/`
- **[Codex](#codex)** — agent tùy chỉnh `.toml` trong `codex/`
- **[Mistral Vibe](vibe/README.md)** — agent `.toml` + tệp prompt được tạo trong `vibe/`
- **Osaurus** -- skill `SKILL.md` được tạo trong `osaurus/`
- **[Hermes](hermes/README.md)** -- plugin định tuyến tải lười được tạo trong `hermes/`
- **[DeepSeek Harness](#deepseek-harness)** — skill `SKILL.md` trong `dsh/`, cài vào `~/.dsh/skills/`
- **[Trae](#trae)** — skill `SKILL.md` trong `trae/`, cài vào `~/.trae/skills/`
- **[MiniMax Code](#minimax-code)** — skill `SKILL.md` trong `mcode/`, cài vào `~/.minimax/skills/`

## Cài đặt nhanh

```bash
# Tự động cài cho mọi công cụ phát hiện được
./scripts/install.sh

# Cài cho một công cụ cụ thể dùng thư mục home
./scripts/install.sh --tool antigravity
./scripts/install.sh --tool copilot
./scripts/install.sh --tool openclaw
./scripts/install.sh --tool claude-code
./scripts/install.sh --tool codex
./scripts/install.sh --tool osaurus
./scripts/install.sh --tool hermes

# Gemini CLI cần tạo tệp tích hợp trước với bản clone mới
./scripts/convert.sh --tool gemini-cli
./scripts/install.sh --tool gemini-cli

# Qwen Code cũng cần tạo tệp SubAgent trước với bản clone mới
./scripts/convert.sh --tool qwen
./scripts/install.sh --tool qwen
```

Nếu bạn cài OpenClaw và gateway đang chạy, hãy khởi động lại nó sau khi cài:

```bash
openclaw gateway restart
```

Với các công cụ theo phạm vi dự án như OpenCode, Cursor, Aider, Windsurf và Qwen Code, hãy chạy trình cài đặt từ thư mục gốc dự án đích như trong các mục riêng bên dưới.

## Tạo lại tệp tích hợp

Nếu bạn thêm hoặc sửa agent, hãy tạo lại tất cả tệp tích hợp:

```bash
./scripts/convert.sh
```

---

## Claude Code

The Agency ban đầu được thiết kế cho Claude Code. Agent hoạt động trực tiếp mà không cần chuyển đổi.

```bash
cp -r <category>/*.md ~/.claude/agents/
# hoặc cài tất cả cùng lúc:
./scripts/install.sh --tool claude-code
```

Xem [claude-code/README.md](claude-code/README.md) để biết chi tiết.

---

## GitHub Copilot

The Agency cũng hoạt động trực tiếp với GitHub Copilot. Có thể sao chép thẳng agent vào `~/.github/agents/` và `~/.copilot/agents/` mà không cần chuyển đổi.

```bash
./scripts/install.sh --tool copilot
```

Xem [github-copilot/README.md](github-copilot/README.md) để biết chi tiết.

---

## Antigravity

Skill được cài vào `~/.gemini/config/skills/`. Mỗi agent trở thành một skill riêng có tiền tố `agency-` để tránh trùng tên.

```bash
./scripts/install.sh --tool antigravity
```

Xem [antigravity/README.md](antigravity/README.md) để biết chi tiết.

---

## Gemini CLI

Agent được đóng gói thành subagent của Gemini CLI và cài vào `~/.gemini/agents/`. Vì tệp agent là sản phẩm được tạo ra, hãy chạy `./scripts/convert.sh --tool gemini-cli` trước khi cài từ bản clone mới.

```bash
./scripts/convert.sh --tool gemini-cli
./scripts/install.sh --tool gemini-cli
```

Xem [gemini-cli/README.md](gemini-cli/README.md) để biết chi tiết.

---

## OpenCode

Mỗi agent trở thành một tệp `.md` theo phạm vi dự án trong `.opencode/agents/`.

```bash
cd /your/project && /path/to/Agency-Agents/scripts/install.sh --tool opencode
```

Xem [opencode/README.md](opencode/README.md) để biết chi tiết.

---

## OpenClaw

Mỗi agent trở thành một workspace OpenClaw chứa `SOUL.md`, `AGENTS.md` và `IDENTITY.md`.

Trước khi cài, hãy tạo các workspace OpenClaw:

```bash
./scripts/convert.sh --tool openclaw
```

Sau đó cài chúng:

```bash
./scripts/install.sh --tool openclaw
```

Xem [openclaw/README.md](openclaw/README.md) để biết chi tiết.

---

## Cursor

Mỗi agent trở thành một tệp quy tắc `.mdc`. Quy tắc có phạm vi dự án, hãy chạy trình cài đặt từ thư mục gốc dự án.

```bash
cd /your/project && /path/to/Agency-Agents/scripts/install.sh --tool cursor
```

Xem [cursor/README.md](cursor/README.md) để biết chi tiết.

---

## Aider

`CONVENTIONS.md` là mục lục đội hình: tên, mô tả và đường dẫn đến chỉ dẫn đầy đủ của từng agent. Aider giữ tệp quy ước trong ngữ cảnh suốt cả phiên, nên tệp chỉ liệt kê agent thay vì chèn cả triệu token nội dung.

```bash
cd /your/project && /path/to/Agency-Agents/scripts/install.sh --tool aider
```

Xem [aider/README.md](aider/README.md) để biết chi tiết.

---

## Windsurf

Tất cả agent được gộp thành một tệp `.windsurfrules` duy nhất cho thư mục gốc dự án.

```bash
cd /your/project && /path/to/Agency-Agents/scripts/install.sh --tool windsurf
```

Xem [windsurf/README.md](windsurf/README.md) để biết chi tiết.

---

## Kimi Code

Mỗi agent được chuyển thành đặc tả agent của Kimi Code CLI (định dạng YAML với tệp system prompt riêng). Agent được cài vào `~/.config/kimi/agents/`.

Vì tệp agent Kimi được tạo từ Markdown nguồn, hãy chạy `./scripts/convert.sh --tool kimi` trước khi cài từ bản clone mới.

```bash
./scripts/convert.sh --tool kimi
./scripts/install.sh --tool kimi
```

### Cách dùng

Sau khi cài, dùng agent với cờ `--agent-file`:

```bash
kimi --agent-file ~/.config/kimi/agents/frontend-developer/agent.yaml
```

Hoặc trong một dự án cụ thể:

```bash
cd /your/project
kimi --agent-file ~/.config/kimi/agents/frontend-developer/agent.yaml \
     --work-dir /your/project
```

Xem [kimi/README.md](kimi/README.md) để biết chi tiết.

---

## Qwen Code

Mỗi agent trở thành một tệp SubAgent `.md` theo phạm vi dự án trong `.qwen/agents/`.

Với bản clone mới, hãy tạo tệp Qwen trước:

```bash
./scripts/convert.sh --tool qwen
```

Sau đó cài chúng từ thư mục gốc dự án:

```bash
cd /your/project && /path/to/Agency-Agents/scripts/install.sh --tool qwen
```

Xem [qwen/README.md](qwen/README.md) để biết chi tiết.

---

## Codex

Mỗi agent được chuyển thành một tệp TOML agent tùy chỉnh độc lập của Codex và cài vào `~/.codex/agents/`.

Vì Codex dùng tệp TOML được tạo chứ không dùng thẳng Markdown nguồn, hãy chạy bộ chuyển đổi trước khi cài từ bản clone mới:

```bash
./scripts/convert.sh --tool codex
./scripts/install.sh --tool codex
```

Xem [codex/README.md](codex/README.md) để biết chi tiết.

---

## DeepSeek Harness

Mỗi agent trở thành một skill DeepSeek Harness (DSH), tức một `SKILL.md` có tiền tố `agency-`, được cài vào `~/.dsh/skills/` (đổi bằng `DSH_HOME`). Với skill theo phạm vi dự án, chạy trình cài đặt từ thư mục gốc dự án với `DSH_SKILLS_DIR=.dsh/skills`.

```bash
./scripts/convert.sh --tool dsh
./scripts/install.sh --tool dsh
```

Xem [dsh/README.md](dsh/README.md) để biết chi tiết.

---

## Trae

Mỗi agent trở thành một skill Trae, `agency-<slug>/SKILL.md`, được cài vào `~/.trae/skills/` (hoặc `~/.trae-cn/skills/` khi chỉ có `~/.trae-cn`). Với skill theo phạm vi dự án, chạy trình cài đặt bằng đường dẫn đầy đủ từ thư mục gốc dự án với `TRAE_SKILLS_DIR=.trae/skills`.

```bash
./scripts/convert.sh --tool trae
./scripts/install.sh --tool trae
```

Xem [trae/README.md](trae/README.md) để biết chi tiết.

---

## MiniMax Code

Mỗi agent trở thành một skill MiniMax Code, `agency-<slug>/SKILL.md`, được cài vào `${MINIMAX_DATA_DIR:-~/.minimax}/skills/`. Với skill theo phạm vi dự án, chạy trình cài đặt bằng đường dẫn đầy đủ từ thư mục gốc dự án với `--path .minimax/skills`.

```bash
./scripts/convert.sh --tool mcode
./scripts/install.sh --tool mcode
```

Xem [mcode/README.md](mcode/README.md) để biết chi tiết.
