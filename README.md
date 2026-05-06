# ⚡ Klaude

> Like Claude, but cheaper, better, and cooler.

Klaude is an enhanced AI assistant interface inspired by Anthropic's Claude — rebuilt from the ground up to be faster, more cost-efficient, and genuinely fun to use.

---

## 🤔 Why Klaude?

Claude is great. But Klaude is:

| | Claude | Klaude |
|---|---|---|
| Cost | Paid API | Optimized / cheaper routing |
| Customization | Limited | Fully open |
| Personality | Professional | Yours to define |
| Speed | Standard | Tuned for low latency |

## ✨ Features

- 🧠 **Claude-compatible** — same conversational quality, better control
- 💸 **Cost-optimized** — smarter token usage and provider routing
- 🎨 **Customizable UI** — make it look and feel exactly how you want
- 🔌 **Extensible** — plug in your own tools, prompts, and personas
- 🚀 **Lightweight** — no bloat, no unnecessary dependencies

## 🚀 Getting Started

```bash
git clone https://github.com/Octobuddy3827/Klaude.git
cd Klaude
# Add your API key and open index.html
```

## ⚙️ Configuration

Set your preferred provider and API key in `config.js`:

```js
const config = {
  provider: "anthropic", // or "openai", "local"
  apiKey: "YOUR_KEY_HERE",
  model: "claude-3-haiku-20240307" // cheaper, faster
};
```

## 🛠️ Built With

- HTML / CSS / JavaScript
- Anthropic Claude API (or compatible providers)

## 🗺️ Roadmap

- [ ] Multi-provider switching
- [ ] Conversation history export
- [ ] Custom system prompt editor
- [ ] Token usage tracker

## 📄 License

MIT

